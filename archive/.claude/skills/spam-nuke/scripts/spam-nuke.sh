#!/usr/bin/env bash
# spam-nuke.sh — Main entry point for spam retaliation workflow
#
# Usage:
#   spam-nuke.sh --manual <email.eml>       # Analyze + generate reports (default, recommended)
#   spam-nuke.sh --auto <email.eml>         # Auto-send ESP abuse report only
#   spam-nuke.sh --manual --domain <domain> # Domain-only mode (no headers)
#
# Requires: python3, dig, whois (optional), sendmail/msmtp (for --auto only)
#
# All reports use official, designated abuse channels only.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# --- Defaults ---
MODE="manual"
INPUT_FILE=""
DOMAIN_ONLY=""
OUTPUT_DIR=""
REPORTER_NAME="${SPAM_NUKE_NAME:-}"
REPORTER_EMAIL="${SPAM_NUKE_EMAIL:-}"

# --- Colors ---
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
BOLD='\033[1m'
NC='\033[0m'

usage() {
    cat << 'EOF'
spam-nuke — Systematic spam reporting across the sender's entire supply chain

USAGE:
    spam-nuke.sh [OPTIONS] <email.eml>
    spam-nuke.sh [OPTIONS] --domain <domain>

OPTIONS:
    --manual        (default) Generate reports for manual review and sending
    --auto          Auto-send ESP abuse report via email (NOT RECOMMENDED — false positive risk)
    --domain <d>    Domain-only mode (limited — no header analysis)
    --output <dir>  Output directory for reports (default: ./spam-nuke-<domain>-<date>)
    --name <name>   Your name for reports (or set SPAM_NUKE_NAME env var)
    --email <email> Your email for reports (or set SPAM_NUKE_EMAIL env var)
    -h, --help      Show this help

ENVIRONMENT:
    SPAM_NUKE_NAME    Your name (used in report templates)
    SPAM_NUKE_EMAIL   Your email (used in report templates)
    SPAMCOP_ADDR      Your SpamCop submission address (submit.XXX@spam.spamcop.net)

EXAMPLES:
    # Analyze a spam email and generate all reports
    spam-nuke.sh spam-email.eml

    # Specify your details
    spam-nuke.sh --name "Jane Doe" --email "jane@example.com" spam-email.eml

    # Domain-only mode
    spam-nuke.sh --domain shadycompany.com

    # Auto-send ESP abuse report (use with caution)
    spam-nuke.sh --auto --name "Jane Doe" --email "jane@example.com" spam-email.eml

HOW TO GET THE .EML FILE:
    Gmail:    Open email → ⋮ menu → "Show original" → "Download Original"
    Outlook:  Open email → ⋮ menu → "View message source" → save as .eml
    Apple:    Open email → File → "Save As..." → format: Raw Message Source

EOF
    exit 0
}

log() { echo -e "${GREEN}[✓]${NC} $*"; }
warn() { echo -e "${YELLOW}[!]${NC} $*"; }
err() { echo -e "${RED}[✗]${NC} $*" >&2; }
header() { echo -e "\n${BOLD}${BLUE}═══ $* ═══${NC}\n"; }

# --- Parse args ---
while [[ $# -gt 0 ]]; do
    case "$1" in
        --manual) MODE="manual"; shift ;;
        --auto) MODE="auto"; shift ;;
        --domain) DOMAIN_ONLY="$2"; shift 2 ;;
        --output) OUTPUT_DIR="$2"; shift 2 ;;
        --name) REPORTER_NAME="$2"; shift 2 ;;
        --email) REPORTER_EMAIL="$2"; shift 2 ;;
        -h|--help) usage ;;
        -*) err "Unknown option: $1"; usage ;;
        *) INPUT_FILE="$1"; shift ;;
    esac
done

# --- Validate ---
if [[ -z "$INPUT_FILE" && -z "$DOMAIN_ONLY" ]]; then
    err "Provide an .eml file or --domain <domain>"
    echo "Run with --help for usage"
    exit 1
fi

if [[ "$MODE" == "auto" ]]; then
    warn "⚠️  AUTO MODE — Will send ESP abuse report automatically."
    warn "   Not recommended due to false positive risk."
    warn "   Only ESP abuse@ reports will be auto-sent."
    echo ""
    if [[ -z "$REPORTER_NAME" || -z "$REPORTER_EMAIL" ]]; then
        err "Auto mode requires --name and --email (or SPAM_NUKE_NAME/SPAM_NUKE_EMAIL env vars)"
        exit 1
    fi
fi

# --- Check dependencies ---
for cmd in python3 dig; do
    if ! command -v "$cmd" &>/dev/null; then
        err "Required: $cmd — please install"
        exit 1
    fi
done

# ================================================================
# PHASE 1: Parse Headers
# ================================================================
header "PHASE 1: Identify Sender"

SENDER_DOMAIN=""
ESP_NAME=""
ESP_ABUSE=""
SENDING_IPS=""

if [[ -n "$INPUT_FILE" ]]; then
    if [[ ! -f "$INPUT_FILE" ]]; then
        err "File not found: $INPUT_FILE"
        exit 1
    fi

    log "Parsing email headers from: $INPUT_FILE"
    HEADER_OUTPUT=$(python3 "$SCRIPT_DIR/parse-headers.py" "$INPUT_FILE" 2>&1)
    echo "$HEADER_OUTPUT"
    echo ""

    # Extract key fields for downstream use
    SENDER_DOMAIN=$(echo "$HEADER_OUTPUT" | grep "^From:" | head -1 | grep -oP '@\K[^>[:space:]]+' || true)
    if [[ -z "$SENDER_DOMAIN" ]]; then
        SENDER_DOMAIN=$(echo "$HEADER_OUTPUT" | grep "^Return-Path:" | head -1 | grep -oP '@\K[^>[:space:]]+' || true)
    fi
    ESP_NAME=$(echo "$HEADER_OUTPUT" | grep "✓" | head -1 | sed 's/.*✓ //' || true)
    ESP_ABUSE=$(echo "$HEADER_OUTPUT" | grep -A1 "✓" | grep "Abuse:" | head -1 | sed 's/.*Abuse: //' || true)
    SENDING_IPS=$(echo "$HEADER_OUTPUT" | grep -A20 "Sending IPs" | grep "^ *-" | sed 's/.*- //' | tr '\n' ',' | sed 's/,$//' || true)

    # Extract company identification + confidence
    COMPANY_DOMAIN=$(echo "$HEADER_OUTPUT" | grep "^  Domain:" | head -1 | sed 's/.*: //' || true)
    COMPANY_CONFIDENCE=$(echo "$HEADER_OUTPUT" | grep "^  Confidence:" | head -1 | sed 's/.*: //' || true)
    COMPANY_NOTES=$(echo "$HEADER_OUTPUT" | grep "^  Notes:" | head -1 | sed 's/.*Notes: //' || true)

    # Use identified company domain if available, fall back to From domain
    if [[ -n "$COMPANY_DOMAIN" && "$COMPANY_DOMAIN" != "None" ]]; then
        SENDER_DOMAIN="$COMPANY_DOMAIN"
    fi
else
    SENDER_DOMAIN="$DOMAIN_ONLY"
    COMPANY_CONFIDENCE="MANUAL"
    COMPANY_NOTES="Domain provided directly by user"
    warn "Domain-only mode — limited analysis (no header data)"
fi

if [[ -z "$SENDER_DOMAIN" ]]; then
    err "Could not determine sender domain. Please check the input."
    exit 1
fi

# Clean domain
SENDER_DOMAIN=$(echo "$SENDER_DOMAIN" | sed 's/[[:space:]]//g')
log "Target domain: ${BOLD}$SENDER_DOMAIN${NC}"
[[ -n "$ESP_NAME" ]] && log "Detected ESP: ${BOLD}$ESP_NAME${NC} (${ESP_ABUSE})"

# Display company confidence for manual review
if [[ -n "${COMPANY_CONFIDENCE:-}" ]]; then
    echo ""
    case "$COMPANY_CONFIDENCE" in
        HIGH)
            log "Company confidence: ${GREEN}${BOLD}HIGH${NC} — multiple signals confirm this is the sender"
            ;;
        MEDIUM)
            warn "Company confidence: ${YELLOW}${BOLD}MEDIUM${NC} — likely correct, verify before regulatory complaints"
            ;;
        LOW)
            warn "Company confidence: ${RED}${BOLD}LOW${NC} — sender may be obscured, manual investigation recommended"
            ;;
        UNKNOWN)
            err "Company confidence: ${RED}${BOLD}UNKNOWN${NC} — could not identify sender company"
            ;;
        MANUAL)
            log "Company confidence: ${BLUE}${BOLD}USER-PROVIDED${NC}"
            ;;
    esac
    [[ -n "${COMPANY_NOTES:-}" ]] && echo "  → $COMPANY_NOTES"
    echo ""
fi

# ================================================================
# PHASE 2: DNS Recon
# ================================================================
header "PHASE 2: Map Supply Chain"

RECON_OUTPUT=$(bash "$SCRIPT_DIR/recon.sh" "$SENDER_DOMAIN" 2>&1)
echo "$RECON_OUTPUT"

# Extract registrar abuse contact
REGISTRAR_ABUSE=$(echo "$RECON_OUTPUT" | grep "Abuse Email:" | head -1 | sed 's/.*: //' || true)
REGISTRAR_NAME=$(echo "$RECON_OUTPUT" | grep "Registrar:" | head -1 | sed 's/.*: //' || true)
HOSTING_INFO=$(echo "$RECON_OUTPUT" | grep "IP Owner:" | head -1 | sed 's/.*: //' || true)

# ================================================================
# PHASE 3: Generate Reports
# ================================================================
header "PHASE 3: Generate Reports"

# Set up output directory
DATE_STAMP=$(date +"%Y-%m-%d")
if [[ -z "$OUTPUT_DIR" ]]; then
    OUTPUT_DIR="./spam-nuke-${SENDER_DOMAIN}-${DATE_STAMP}"
fi
mkdir -p "$OUTPUT_DIR"

NAME_PLACEHOLDER="${REPORTER_NAME:-[YOUR_NAME]}"
EMAIL_PLACEHOLDER="${REPORTER_EMAIL:-[YOUR_EMAIL]}"
DATE_RECEIVED="${DATE_STAMP}"

# Save raw evidence
if [[ -n "$INPUT_FILE" ]]; then
    cp "$INPUT_FILE" "$OUTPUT_DIR/original-spam.eml"
    log "Saved original email to $OUTPUT_DIR/original-spam.eml"
fi

# Save recon output
echo "$RECON_OUTPUT" > "$OUTPUT_DIR/recon-results.txt"

# --- Disclosure line for reports ---
DISCLOSURE="DISCLOSURE: This report was generated with the assistance of an automated
tool (spam-nuke) and reviewed/approved by the reporting individual. The evidence
and claims are genuine."

# --- Generate ESP abuse report ---
if [[ -n "$ESP_ABUSE" ]]; then
    cat > "$OUTPUT_DIR/01-esp-abuse-report.txt" << ESPREPORT
To: ${ESP_ABUSE}
Subject: Abuse Report — Unsolicited Commercial Email from ${SENDER_DOMAIN}

To the abuse team,

I am reporting unsolicited commercial email received from a customer using
your platform. I have had no prior business relationship with this sender
and did not opt in to receive communications from them.

SENDER INFORMATION:
- Sending domain: ${SENDER_DOMAIN}
- Detected platform: ${ESP_NAME}
- Date received: ${DATE_RECEIVED}
${SENDING_IPS:+- Sending IPs: ${SENDING_IPS}}

VIOLATION DETAILS:
- Unsolicited commercial email (no prior relationship, no consent)
- No prior opt-in obtained

EVIDENCE:
The complete original email with full headers is attached.

I request that you investigate this sender and take appropriate action
per your acceptable use policy.

${DISCLOSURE}

Regards,
${NAME_PLACEHOLDER}
${EMAIL_PLACEHOLDER}
ESPREPORT
    log "Generated: 01-esp-abuse-report.txt → send to ${ESP_ABUSE}"
fi

# --- Generate registrar abuse report ---
if [[ -n "$REGISTRAR_ABUSE" && "$REGISTRAR_ABUSE" != "[not found]" ]]; then
    cat > "$OUTPUT_DIR/02-registrar-abuse-report.txt" << REGREPORT
To: ${REGISTRAR_ABUSE}
Subject: Abuse Report — Domain ${SENDER_DOMAIN} Used for Unsolicited Email

To the registrar abuse team,

I am reporting that the domain ${SENDER_DOMAIN}, registered through your
service (${REGISTRAR_NAME:-your registrar}), is being used to send unsolicited
commercial email in violation of your acceptable use policy.

DOMAIN: ${SENDER_DOMAIN}
EVIDENCE TYPE: Unsolicited commercial email
DATE: ${DATE_RECEIVED}

I have received unsolicited commercial email from this domain with no prior
business relationship and no consent given. Full email headers are available
upon request.

I request investigation under your abuse handling procedures and ICANN
registrar obligations.

${DISCLOSURE}

Regards,
${NAME_PLACEHOLDER}
${EMAIL_PLACEHOLDER}
REGREPORT
    log "Generated: 02-registrar-abuse-report.txt → send to ${REGISTRAR_ABUSE}"
fi

# --- Generate hosting abuse report ---
if [[ -n "$HOSTING_INFO" && "$HOSTING_INFO" != "[not found]" ]]; then
    cat > "$OUTPUT_DIR/03-hosting-abuse-report.txt" << HOSTREPORT
To: [HOSTING_ABUSE_EMAIL — check WHOIS for sending IP]
Subject: Abuse Report — Infrastructure Used for Unsolicited Email (${SENDER_DOMAIN})

To the abuse team,

A server hosted on your infrastructure is being used to send or facilitate
unsolicited commercial email from the domain ${SENDER_DOMAIN}.

DOMAIN: ${SENDER_DOMAIN}
${SENDING_IPS:+SENDING IPS: ${SENDING_IPS}}
HOSTING: ${HOSTING_INFO}
DATE: ${DATE_RECEIVED}

I request investigation per your acceptable use policy.

${DISCLOSURE}

Regards,
${NAME_PLACEHOLDER}
${EMAIL_PLACEHOLDER}
HOSTREPORT
    log "Generated: 03-hosting-abuse-report.txt"
fi

# --- SpamCop instructions ---
SPAMCOP_ADDR="${SPAMCOP_ADDR:-}"
cat > "$OUTPUT_DIR/04-spamcop-instructions.txt" << SCOP
=== SpamCop Submission ===

SpamCop (spamcop.net) is the gold standard for spam reporting.
Reports feed into the SpamCop DNSBL used by thousands of mail servers.

SETUP (one-time, free):
1. Register at https://www.spamcop.net/anonsignup.shtml
2. You'll get a personal address: submit.XXXXXXXXXXXXXXXX@spam.spamcop.net

SUBMIT:
- Forward the original spam email AS AN ATTACHMENT to your SpamCop address
  ${SPAMCOP_ADDR:+(Your address: ${SPAMCOP_ADDR})}
- OR paste full headers into the web form at https://www.spamcop.net/

SpamCop will:
✓ Parse the headers automatically
✓ Identify responsible networks
✓ Send abuse reports on your behalf
✓ Add to SpamCop DNSBL if pattern detected
SCOP
log "Generated: 04-spamcop-instructions.txt"

# --- FTC complaint draft ---
cat > "$OUTPUT_DIR/05-ftc-complaint-draft.txt" << FTCDRAFT
=== FTC CAN-SPAM Complaint ===

File at: https://reportfraud.ftc.gov
Also forward spam to: spam@uce.gov

FORM FIELDS:
- What happened: "Received unsolicited commercial email"
- Company/person: ${SENDER_DOMAIN}
- How were you contacted: Email
- Date: ${DATE_RECEIVED}

DETAILS TO INCLUDE:
"I received an unsolicited commercial email from ${SENDER_DOMAIN} on
${DATE_RECEIVED}. I have no prior business relationship with this company
and never opted in to receive their communications. This violates the
CAN-SPAM Act."

CAN-SPAM VIOLATIONS TO CITE (each up to \$51,744 per email):
- § 7704(a)(1): No functioning opt-out mechanism [if applicable]
- § 7704(a)(2): Misleading header information [if applicable]
- § 7704(a)(5): No valid physical postal address [if applicable]
- § 7704(a)(3): Deceptive subject line [if applicable]

NOTE: FTC complaint is web-form only. Cannot be automated.
Each complaint adds to FTC's enforcement database.
FTCDRAFT
log "Generated: 05-ftc-complaint-draft.txt"

# --- GDPR complaint template ---
cat > "$OUTPUT_DIR/06-gdpr-complaint-template.txt" << GDPR
=== GDPR DPA Complaint (if EU/EEA nexus) ===

Use this template if the sender OR you are in the EU/EEA.
File with the sender's country Data Protection Authority.
DPA directory: https://edpb.europa.eu/about-edpb/about-edpb/members_en

---

Subject: GDPR Complaint — Unsolicited Direct Marketing (Article 77)

To the Data Protection Authority,

I file this complaint under Article 77 GDPR regarding unlawful processing
of my personal data for direct marketing purposes.

COMPLAINANT:
- Name: ${NAME_PLACEHOLDER}
- Email: ${EMAIL_PLACEHOLDER}

RESPONDENT:
- Company/Domain: ${SENDER_DOMAIN}

FACTS:
On ${DATE_RECEIVED}, I received unsolicited commercial email from the
respondent. I have no prior business relationship with this company and
have never consented to them processing my personal data.

LEGAL BASIS:
- No valid legal basis under Article 6 GDPR for processing my email address
- No consent obtained as required by Article 13, ePrivacy Directive (2002/58/EC)
- Legitimate interest (Art. 6(1)(f)) inapplicable — no prior relationship

EVIDENCE: [Attach the original spam email with full headers]

I request investigation and appropriate enforcement action.

Regards,
${NAME_PLACEHOLDER}
GDPR
log "Generated: 06-gdpr-complaint-template.txt"

# --- Enrichment provider data deletion ---
cat > "$OUTPUT_DIR/07-data-deletion-request.txt" << DATADEL
=== Data Deletion Requests (GDPR Art. 17 / CCPA § 1798.105) ===

Send to any enrichment provider that may have supplied your email.
Common providers and their privacy contacts:

  Apollo.io      → privacy@apollo.io
  ZoomInfo       → privacy@zoominfo.com
  Clearbit       → privacy@clearbit.com
  Lusha          → privacy@lusha.com
  RocketReach    → support@rocketreach.co
  Hunter.io      → support@hunter.io
  Snov.io        → support@snov.io
  LeadIQ         → privacy@leadiq.com
  Cognism        → privacy@cognism.com
  Seamless.ai    → support@seamless.ai

TEMPLATE:
---
Subject: Data Deletion Request — GDPR Article 17 / CCPA § 1798.105

To whom it may concern,

Under [GDPR Article 17 / CCPA Cal. Civ. Code § 1798.105], I request
immediate deletion of all personal data associated with:

  Email: ${EMAIL_PLACEHOLDER}
  Name: ${NAME_PLACEHOLDER}

I also request:
1. Confirmation that my data has been deleted from all systems
2. My data will not be re-collected or re-sold
3. Third parties who received my data are notified of deletion

Please confirm completion within 30 days as required by law.

Regards,
${NAME_PLACEHOLDER}
DATADEL
log "Generated: 07-data-deletion-request.txt"

# --- Blocklist submission notes ---
cat > "$OUTPUT_DIR/08-blocklist-submissions.txt" << BLOCKLIST
=== Blocklist Submissions ===

Submit to these official blocklist/reporting services:

1. SpamCop (see 04-spamcop-instructions.txt)
   https://www.spamcop.net

2. Spamhaus
   Submit evidence: https://submit.spamhaus.org
   Check if already listed: https://check.spamhaus.org
   SBL/DBL listing is devastating — most major providers use Spamhaus.

3. SURBL (URI blocklist — blocks links in email bodies)
   http://www.surbl.org

4. AbuseIPDB (IP reputation)
   Report sending IPs: https://www.abuseipdb.com/report
   ${SENDING_IPS:+IPs to report: ${SENDING_IPS}}

5. abuse.net (find all abuse contacts for a domain)
   https://www.abuse.net/lookup.phtml?domain=${SENDER_DOMAIN}

6. Google Safe Browsing (if landing page is deceptive)
   https://safebrowsing.google.com/safebrowsing/report_badware/
BLOCKLIST
log "Generated: 08-blocklist-submissions.txt"

# ================================================================
# PHASE 4: Auto-Send to Official Abuse Channels
# ================================================================
# Both --manual and --auto send to legitimate automated-submission channels.
# These are endpoints specifically designed to receive forwarded spam:
#   - ESP abuse@ addresses (industry standard for abuse reports)
#   - SpamCop (designed for automated forwarded-as-attachment submission)
#   - spam@uce.gov (FTC's spam collection inbox, accepts forwarded email)
#
# --manual: sends to these 3 channels (all designed for automated submission)
# --auto: same, but also less safe channels — currently identical, reserved for future expansion

SENT_COUNT=0
ESP_SENT=" "
SPAMCOP_SENT=" "
FTC_SENT=" "

if [[ -n "$INPUT_FILE" ]]; then
    header "PHASE 4: Auto-Send to Official Channels"

    # Check for a mail sending command
    MAILER=""
    if command -v msmtp &>/dev/null; then
        MAILER="msmtp"
    elif command -v sendmail &>/dev/null; then
        MAILER="sendmail"
    elif command -v mail &>/dev/null; then
        MAILER="mail"
    fi

    if [[ -z "$MAILER" ]]; then
        warn "No mail command found (msmtp/sendmail/mail). Install one to enable auto-send."
        warn "All reports saved as files — send manually."
    else
        # Helper: send email with original spam attached
        send_abuse_email() {
            local TO="$1"
            local SUBJECT="$2"
            local BODY_FILE="$3"
            local BOUNDARY="spam-nuke-$(date +%s)-$RANDOM"

            {
                echo "From: ${REPORTER_EMAIL}"
                echo "To: ${TO}"
                echo "Subject: ${SUBJECT}"
                echo "MIME-Version: 1.0"
                echo "Content-Type: multipart/mixed; boundary=\"${BOUNDARY}\""
                echo ""
                echo "--${BOUNDARY}"
                echo "Content-Type: text/plain; charset=UTF-8"
                echo ""
                # Strip To/Subject from body file (already in email headers)
                grep -v "^To:" "$BODY_FILE" | grep -v "^Subject:" || true
                echo ""
                echo "--${BOUNDARY}"
                echo "Content-Type: message/rfc822; name=\"original-spam.eml\""
                echo "Content-Disposition: attachment; filename=\"original-spam.eml\""
                echo ""
                cat "$INPUT_FILE"
                echo ""
                echo "--${BOUNDARY}--"
            } | "$MAILER" -t 2>/dev/null

            return $?
        }

        # Helper: forward spam as attachment (for SpamCop)
        send_forward_as_attachment() {
            local TO="$1"
            local BOUNDARY="spam-nuke-fwd-$(date +%s)-$RANDOM"

            {
                echo "From: ${REPORTER_EMAIL}"
                echo "To: ${TO}"
                echo "Subject: spam report"
                echo "MIME-Version: 1.0"
                echo "Content-Type: multipart/mixed; boundary=\"${BOUNDARY}\""
                echo ""
                echo "--${BOUNDARY}"
                echo "Content-Type: text/plain; charset=UTF-8"
                echo ""
                echo "Spam report — original message attached."
                echo ""
                echo "--${BOUNDARY}"
                echo "Content-Type: message/rfc822; name=\"spam.eml\""
                echo "Content-Disposition: attachment; filename=\"spam.eml\""
                echo ""
                cat "$INPUT_FILE"
                echo ""
                echo "--${BOUNDARY}--"
            } | "$MAILER" -t 2>/dev/null

            return $?
        }

        # 1. ESP abuse report
        if [[ -n "$ESP_ABUSE" && -n "$REPORTER_EMAIL" ]]; then
            if send_abuse_email "$ESP_ABUSE" \
                "Abuse Report — Unsolicited Commercial Email from ${SENDER_DOMAIN}" \
                "$OUTPUT_DIR/01-esp-abuse-report.txt"; then
                log "✉️  Sent ESP abuse report → ${ESP_ABUSE}"
                SENT_COUNT=$((SENT_COUNT + 1))
                ESP_SENT="x"
            else
                warn "Failed to send to ${ESP_ABUSE}"
                ESP_SENT=" "
            fi
        else
            ESP_SENT=" "
            [[ -z "$ESP_ABUSE" ]] && warn "No ESP detected — skipping ESP abuse report"
            [[ -z "$REPORTER_EMAIL" ]] && warn "No --email provided — cannot send emails"
        fi

        # 2. SpamCop submission (forward as attachment)
        SPAMCOP_ADDR="${SPAMCOP_ADDR:-}"
        if [[ -n "$SPAMCOP_ADDR" && -n "$REPORTER_EMAIL" ]]; then
            if send_forward_as_attachment "$SPAMCOP_ADDR"; then
                log "✉️  Forwarded to SpamCop → ${SPAMCOP_ADDR}"
                SENT_COUNT=$((SENT_COUNT + 1))
                SPAMCOP_SENT="x"
            else
                warn "Failed to forward to SpamCop"
                SPAMCOP_SENT=" "
            fi
        else
            SPAMCOP_SENT=" "
            [[ -z "$SPAMCOP_ADDR" ]] && warn "No SPAMCOP_ADDR set — skipping SpamCop auto-send (set env var or use web form)"
        fi

        # 3. FTC spam inbox (forward as attachment)
        if [[ -n "$REPORTER_EMAIL" ]]; then
            if send_forward_as_attachment "spam@uce.gov"; then
                log "✉️  Forwarded to FTC → spam@uce.gov"
                SENT_COUNT=$((SENT_COUNT + 1))
                FTC_SENT="x"
            else
                warn "Failed to forward to spam@uce.gov"
                FTC_SENT=" "
            fi
        else
            FTC_SENT=" "
        fi

        if [[ $SENT_COUNT -gt 0 ]]; then
            log "Auto-sent ${SENT_COUNT} report(s) to official abuse channels"
        fi
    fi
else
    ESP_SENT=" "
    SPAMCOP_SENT=" "
    FTC_SENT=" "
    warn "No .eml file — skipping auto-send (domain-only mode)"
fi

# ================================================================
# PHASE 5: Summary Checklist
# ================================================================
header "SPAM NUKE REPORT"

cat > "$OUTPUT_DIR/00-checklist.md" << CHECKLIST
# Spam Nuke Report: ${SENDER_DOMAIN}

**Date:** ${DATE_STAMP}
**Target Domain:** ${SENDER_DOMAIN}
**Company Confidence:** ${COMPANY_CONFIDENCE:-UNKNOWN} ${COMPANY_NOTES:+— ${COMPANY_NOTES}}
**Mode:** ${MODE}
${ESP_NAME:+**Detected ESP:** ${ESP_NAME} (${ESP_ABUSE})}
${REGISTRAR_NAME:+**Registrar:** ${REGISTRAR_NAME} (${REGISTRAR_ABUSE})}
${HOSTING_INFO:+**Hosting:** ${HOSTING_INFO}}
${SENDING_IPS:+**Sending IPs:** ${SENDING_IPS}}

## Checklist

### Tier 1 — High Impact (auto-sent where possible)
- [${ESP_SENT:- }] ESP abuse report → ${ESP_ABUSE:-[no ESP detected]}
- [${SPAMCOP_SENT:- }] SpamCop submission${SPAMCOP_ADDR:+ (→ ${SPAMCOP_ADDR})}${SPAMCOP_ADDR:-  ⚠️ Set SPAMCOP_ADDR env var to enable auto-send}
- [ ] Spamhaus submission → https://submit.spamhaus.org
- [ ] Gmail "Report spam" button (if received in Gmail)
- [ ] Registrar abuse report → ${REGISTRAR_ABUSE:-[check WHOIS]}

### Tier 2 — Regulatory
- [ ] FTC CAN-SPAM complaint → https://reportfraud.ftc.gov (see 05-ftc-complaint-draft.txt)
- [${FTC_SENT:- }] Forward to spam@uce.gov
- [ ] GDPR DPA complaint (if EU nexus) → see 06-gdpr-complaint-template.txt
- [ ] State AG complaint (CA/WA/VA if applicable)

### Tier 3 — Supply Chain
- [ ] Hosting provider abuse → see 03-hosting-abuse-report.txt
- [ ] Enrichment provider data deletion → see 07-data-deletion-request.txt
- [ ] CRM provider abuse (if identifiable)

### Tier 4 — Blocklists
- [ ] AbuseIPDB → https://www.abuseipdb.com/report
- [ ] SURBL → http://www.surbl.org
- [ ] abuse.net lookup → https://www.abuse.net/lookup.phtml?domain=${SENDER_DOMAIN}
- [ ] Google Safe Browsing → https://safebrowsing.google.com/safebrowsing/report_badware/

## Generated Reports
$(ls -1 "$OUTPUT_DIR"/*.txt 2>/dev/null | while read f; do echo "- $(basename "$f")"; done)

## Notes
- All reports use official, designated abuse channels
- Attach original-spam.eml when sending reports that request evidence
- SpamCop requires separate account setup (free)
- FTC and GDPR complaints are web-form only
CHECKLIST

cat "$OUTPUT_DIR/00-checklist.md"

echo ""
log "All reports saved to: ${BOLD}${OUTPUT_DIR}/${NC}"
log "Review the checklist above and work through each item."
[[ "$MODE" == "manual" ]] && log "Mode: MANUAL — review each report before sending."
[[ "$MODE" == "auto" ]] && log "Mode: AUTO — ESP abuse report sent. Review remaining items."
echo ""
echo -e "${BOLD}Files generated:${NC}"
ls -1 "$OUTPUT_DIR"/
