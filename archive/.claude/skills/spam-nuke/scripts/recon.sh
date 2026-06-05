#!/usr/bin/env bash
# recon.sh — Map a spammer's infrastructure from their domain
# Usage: recon.sh <domain>
# Output: structured summary of all providers in their supply chain

set -euo pipefail

DOMAIN="${1:?Usage: recon.sh <domain>}"
# Strip protocol/path if accidentally included
DOMAIN=$(echo "$DOMAIN" | sed 's|https\?://||' | sed 's|/.*||')

echo "============================================"
echo "  SPAM NUKE RECON: $DOMAIN"
echo "  $(date -u '+%Y-%m-%d %H:%M UTC')"
echo "============================================"
echo ""

# --- WHOIS ---
echo "## WHOIS / Registrar"
echo "---"
if command -v whois &>/dev/null; then
    WHOIS_OUT=$(whois "$DOMAIN" 2>/dev/null || echo "[whois lookup failed]")
    REGISTRAR=$(echo "$WHOIS_OUT" | grep -i "registrar:" | head -1 | sed 's/.*: *//')
    ABUSE_EMAIL=$(echo "$WHOIS_OUT" | grep -i "abuse.*email" | head -1 | sed 's/.*: *//')
    ABUSE_PHONE=$(echo "$WHOIS_OUT" | grep -i "abuse.*phone" | head -1 | sed 's/.*: *//')
    CREATION=$(echo "$WHOIS_OUT" | grep -i "creation\|created" | head -1 | sed 's/.*: *//')
    echo "Registrar: ${REGISTRAR:-[not found]}"
    echo "Abuse Email: ${ABUSE_EMAIL:-[not found]}"
    echo "Abuse Phone: ${ABUSE_PHONE:-[not found]}"
    echo "Domain Created: ${CREATION:-[not found]}"
else
    echo "[whois not installed — install with: apt install whois]"
fi
echo ""

# --- DNS Records ---
echo "## DNS Records"
echo "---"

# A records
echo "### A Records (hosting)"
A_RECORDS=$(dig +short A "$DOMAIN" 2>/dev/null || echo "[dig failed]")
echo "$A_RECORDS"
if [ -n "$A_RECORDS" ] && command -v whois &>/dev/null; then
    FIRST_IP=$(echo "$A_RECORDS" | head -1)
    if [ -n "$FIRST_IP" ]; then
        IP_ORG=$(whois "$FIRST_IP" 2>/dev/null | grep -i "orgname\|org-name\|netname\|descr" | head -2 | sed 's/.*: *//')
        echo "IP Owner: ${IP_ORG:-[not found]}"
    fi
fi
echo ""

# NS records
echo "### NS Records (DNS provider)"
dig +short NS "$DOMAIN" 2>/dev/null || echo "[dig failed]"
echo ""

# MX records
echo "### MX Records (email receiving)"
dig +short MX "$DOMAIN" 2>/dev/null || echo "[dig failed]"
echo ""

# SPF record (reveals authorized email senders)
echo "### SPF Record (authorized senders — key for identifying ESPs)"
SPF=$(dig +short TXT "$DOMAIN" 2>/dev/null | grep "v=spf1" || echo "[no SPF record]")
echo "$SPF"
echo ""

# DMARC record
echo "### DMARC Record"
dig +short TXT "_dmarc.$DOMAIN" 2>/dev/null || echo "[no DMARC record]"
echo ""

# DKIM common selectors (try to find signing domains)
echo "### DKIM Selectors (common)"
for SELECTOR in default google s1 s2 selector1 selector2 k1 k2 dkim sg sg1 pm; do
    DKIM=$(dig +short TXT "${SELECTOR}._domainkey.$DOMAIN" 2>/dev/null)
    if [ -n "$DKIM" ]; then
        echo "  ${SELECTOR}._domainkey: $DKIM"
    fi
done
echo ""

# CNAME records (may reveal CDN)
echo "### CNAME Records"
for SUB in www mail app; do
    CNAME=$(dig +short CNAME "${SUB}.$DOMAIN" 2>/dev/null)
    if [ -n "$CNAME" ]; then
        echo "  ${SUB}.$DOMAIN → $CNAME"
    fi
done
echo ""

# --- ESP Detection from SPF ---
echo "## Detected Providers (from SPF/DNS)"
echo "---"
if [ -n "$SPF" ]; then
    # Common ESP SPF includes
    declare -A ESP_MAP=(
        ["sendgrid.net"]="SendGrid (Twilio) — abuse@sendgrid.com"
        ["mailgun.org"]="Mailgun — abuse@mailgun.com"
        ["amazonses.com"]="AWS SES — email-abuse@amazon.com"
        ["postmarkapp.com"]="Postmark — support@postmarkapp.com"
        ["mcsv.net"]="Mailchimp — abuse@mailchimp.com"
        ["hubspot"]="HubSpot — abuse@hubspot.com"
        ["constantcontact.com"]="Constant Contact — abuse@constantcontact.com"
        ["brevo.com"]="Brevo — abuse@brevo.com"
        ["sendinblue.com"]="Brevo (Sendinblue) — abuse@brevo.com"
        ["activecampaign.com"]="ActiveCampaign — abuse@activecampaign.com"
        ["sparkpostmail.com"]="SparkPost — abuse@sparkpost.com"
        ["klaviyo"]="Klaviyo — compliance@klaviyo.com"
        ["convertkit"]="ConvertKit — support@convertkit.com"
        ["freshworks"]="Freshworks — support@freshworks.com"
        ["outreach.io"]="Outreach — abuse@outreach.io"
        ["salesloft"]="Salesloft — abuse@salesloft.com"
        ["google.com"]="Google Workspace"
        ["outlook.com"]="Microsoft 365"
        ["zoho.com"]="Zoho Mail"
    )

    for PATTERN in "${!ESP_MAP[@]}"; do
        if echo "$SPF" | grep -qi "$PATTERN"; then
            echo "  ✓ ${ESP_MAP[$PATTERN]}"
        fi
    done
fi
echo ""

echo "============================================"
echo "  RECON COMPLETE"
echo "  Next: analyze email headers for additional"
echo "  infrastructure not visible from DNS alone."
echo "============================================"
