---
name: spam-nuke
description: "Nuclear retaliation against spam/cold outreach using only legitimate, official reporting channels. Given a spam email (raw .eml or pasted headers), systematically reports the sender to every provider in their supply chain — ESP, registrar, hosting, blocklists, and regulators. Self-contained with bundled scripts. Use when: user receives unsolicited spam/cold email and wants to report it comprehensively. Triggers on: 'nuke this spammer', 'report spam', 'spam nuke', 'destroy their deliverability', 'retaliate against spam', or any request to punish a company that sent unsolicited email."
---

# Spam Nuke

Systematic, legitimate reporting of spam across the sender's entire supply chain. Every report goes through an official channel designed to receive abuse complaints. The goal: make spamming expensive by ensuring every provider in the spammer's stack is notified through proper channels.

## Philosophy

Inbox rotators and fresh domains are cheap. Target what's expensive to repair:
- **Domain reputation** via official blocklists (months to recover)
- **ESP account standing** via abuse@ reports in standard format (account termination)
- **Regulatory complaints** via official government portals (legal costs, fines)
- **Provider relationships** via official abuse channels across entire supply chain

**All reports use official, designated abuse channels.** No spam, no flooding, no gray areas. Every endpoint is specifically designed to receive these reports.

## Modes

- **`--manual` (default, recommended):** Analyze infrastructure, generate all report templates, and auto-send to channels that are specifically designed for automated spam submission:
  - ESP `abuse@` address (industry standard for abuse reports)
  - SpamCop (designed for automated forward-as-attachment, requires `SPAMCOP_ADDR` env var)
  - `spam@uce.gov` (FTC's spam collection inbox, accepts forwarded email)
  All other reports (registrar, hosting, regulatory web forms, blocklists) are generated as files for manual review and sending.
- **`--auto`:** Same auto-sends as manual, reserved for future expansion to less safe channels. **Not recommended** due to false positive risk.

## Workflow

### Phase 1: Ingest & Identify

Accept input in one of:
- Raw `.eml` file (best — contains full headers)
- Pasted full email headers ("Show Original" in Gmail)
- Sender domain + company name (minimum — limited analysis)

Run `scripts/parse-headers.py <input>` to extract infrastructure:
- Sending domain, Return-Path, DKIM signing domains
- Sending IPs
- ESP fingerprint (detects 30+ ESPs)
- Authentication results (SPF/DKIM/DMARC)

**Present findings and confirm with user before proceeding.**

### Phase 2: Recon — Map Supply Chain

Run `scripts/recon.sh <domain>` for DNS-based infrastructure mapping:
- Domain registrar + abuse contact (WHOIS)
- Hosting provider (A record → IP WHOIS)
- DNS provider (NS records)
- Additional ESPs (SPF record includes)
- DKIM selectors
- CDN (CNAME records)

### Phase 3: Generate Reports

Run `scripts/generate-reports.sh <domain> <esp> <evidence-file>` to produce ready-to-send abuse reports in standard formats.

**What gets generated:**

1. **ESP abuse report** (ARF-inspired format per RFC 5965) — to ESP's abuse@ address
2. **Registrar abuse report** — to registrar's abuse contact from WHOIS
3. **Hosting provider report** — to hosting abuse contact
4. **SpamCop submission instructions** — requires SpamCop account, forward-as-attachment
5. **FTC complaint draft** — pre-filled text for ReportFraud.ftc.gov web form
6. **GDPR complaint draft** — Article 77 template for relevant DPA (if EU-nexus)
7. **Blocklist submission notes** — instructions for Spamhaus, SURBL, etc.

### Phase 4: Execute

**In `--manual` mode:** Output all reports as files in a directory. User reviews and sends manually. Checklist tracks what's been filed.

**In `--auto` mode:** Send ESP abuse report only via email (using `sendmail`/`msmtp` or Python `smtplib`). Everything else still manual.

### Phase 5: Checklist Output

Generate `report.md` with full tracking. See `references/report-targets.md` for all endpoints.

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/spam-nuke.sh` | Main entry point. Orchestrates full workflow. |
| `scripts/parse-headers.py` | Parse raw email headers, detect ESP, extract IPs/domains |
| `scripts/recon.sh` | DNS-based infrastructure mapping from domain |
| `scripts/generate-reports.sh` | Generate properly-formatted abuse reports for each target |

## References

| File | Contents |
|------|----------|
| `references/report-targets.md` | Complete abuse endpoint directory (ESPs, registrars, hosting, regulators, blocklists) |
| `references/report-formats.md` | Standard report formats: ARF (RFC 5965), registrar abuse, FTC, GDPR templates |
