# Spam Report Targets — Full Reference

Complete list of abuse endpoints, filing URLs, and instructions for each target in the spam nuke checklist.

## ESP Abuse Teams

Report with full email headers attached. Most ESPs will investigate within 24-48h and may suspend the sender's account.

| ESP | Abuse Contact | Notes |
|-----|--------------|-------|
| **SendGrid (Twilio)** | abuse@sendgrid.com | Header fingerprint: `X-SG-EID`, `@sendgrid.net` in Received |
| **Mailgun** | abuse@mailgun.com | Header: `X-Mailgun-Sid`, `@mailgun.org` in Message-ID |
| **AWS SES** | email-abuse@amazon.com | Header: `@amazonses.com` in Message-ID, `X-SES-Outgoing` |
| **Postmark** | support@postmarkapp.com | Header: `X-PM-Message-Id`, strict anti-spam policy |
| **Mailchimp (Intuit)** | abuse@mailchimp.com | Header: `@mail*.mcdlv.net`, `X-MC-User` |
| **HubSpot** | abuse@hubspot.com | Header: `@hubspotemail.net`, tracking links in body |
| **Constant Contact** | abuse@constantcontact.com | Header: `@ccsend.com` |
| **ActiveCampaign** | abuse@activecampaign.com | Header: `@acsend.com` |
| **Brevo (ex-Sendinblue)** | abuse@brevo.com | Header: `@sendinblue.com` |
| **ConvertKit** | support@convertkit.com | Report via their abuse form |
| **Klaviyo** | compliance@klaviyo.com | Header: tracking links with `trk.klaviyomail.com` |
| **Customer.io** | support@customer.io | Header: `@cio.email` |
| **Resend** | support@resend.com | Header: `@resend.dev` |
| **Sparkpost (MessageBird)** | abuse@sparkpost.com | Header: `@sparkpostmail.com` |
| **Mailtrap** | support@mailtrap.io | Header: `@mailtrap.io` |
| **Instantly** | support@instantly.ai | Common cold email tool |
| **Lemlist** | support@lemlist.com | Common cold email tool |
| **Apollo.io** | support@apollo.io | Both enrichment and sending |
| **Outreach.io** | abuse@outreach.io | Sales engagement platform |
| **Salesloft** | abuse@salesloft.com | Sales engagement platform |
| **Smartlead** | support@smartlead.ai | Cold email infrastructure |
| **Woodpecker** | support@woodpecker.co | Cold email tool |
| **Reply.io** | support@reply.io | Sales engagement |
| **Mixmax** | support@mixmax.com | Header: tracking pixels/links from mixmax |
| **Mailshake** | support@mailshake.com | Cold outreach tool |

## Blocklists & Spam Databases

| Service | Submission URL/Method | Impact Level |
|---------|----------------------|-------------|
| **SpamCop** | https://www.spamcop.net — create account, submit via email parsing | High — feeds into many blocklists |
| **Spamhaus SBL** | https://submit.spamhaus.org — submit evidence | Critical — SBL listing blocks mail at most major providers |
| **Spamhaus DBL** | Domain blocklist — submitted alongside SBL | Critical — domain-level block |
| **SURBL** | http://www.surbl.org — domain URI blocklist | High — blocks links in email bodies |
| **URIBL** | https://uribl.com — URI blocklist | High |
| **Barracuda BRBL** | https://www.barracudacentral.org/lookups — report via lookup tool | Medium |
| **Abusix** | https://www.abusix.com — report via their platform | Medium |
| **abuse.net** | https://www.abuse.net — find abuse contacts for any domain | Utility — aggregates contacts |
| **AbuseIPDB** | https://www.abuseipdb.com/report — report sending IP | Medium |
| **DNSBL.info** | https://www.dnsbl.info — check current listings | Utility — diagnostic |

## Regulatory Bodies

### United States

| Agency | Filing URL | Applicable Law | When to Use |
|--------|-----------|---------------|------------|
| **FTC** | https://reportfraud.ftc.gov | CAN-SPAM Act | Any commercial email to US recipient without opt-out, with misleading headers, or without physical address |
| **FCC** | https://consumercomplaints.fcc.gov | TCPA (if SMS) | Unsolicited texts/calls |
| **State AG** | Varies by state | State anti-spam laws | CA, WA, VA have strong laws. Search "[state] attorney general consumer complaint" |
| **IC3** | https://www.ic3.gov | If phishing/fraud involved | Only for fraudulent emails, not just spam |

**CAN-SPAM violation checklist** (each is a separate violation, up to $51,744 per email):
- No opt-out mechanism
- Misleading "From" or "Subject" line
- No valid physical postal address
- Doesn't identify message as an ad (if applicable)
- Opt-out not honored within 10 business days

### European Union / EEA

| Authority | Filing URL | When to Use |
|-----------|-----------|------------|
| **Local DPA** | https://edpb.europa.eu/about-edpb/about-edpb/members_en (directory) | Sender or recipient in EU. File with sender's country DPA. |
| **noyb.eu** | https://noyb.eu/en/exercise-your-rights-article-77-complain-your-dpa | Templates and guidance for GDPR complaints |
| **ICO (UK)** | https://ico.org.uk/make-a-complaint | UK-nexus senders/recipients |

**GDPR complaint elements:**
- Cite Article 77 GDPR + Article 13 ePrivacy Directive
- No consent obtained for direct marketing (Article 6 — no legal basis)
- No prior business relationship (legitimate interest defense fails)
- Include: sender identity, your data processed, evidence (the email), dates

### Canada

| Authority | Filing URL | When to Use |
|-----------|-----------|------------|
| **CRTC (CASL)** | https://fightspam.gc.ca | Sender or recipient in Canada |

### Australia

| Authority | Filing URL | When to Use |
|-----------|-----------|------------|
| **ACMA** | https://www.acma.gov.au/report-spam | Australian Spam Act 2003 |

### Singapore

| Authority | Filing URL | When to Use |
|-----------|-----------|------------|
| **PDPC** | https://www.pdpc.gov.sg/complaints | Personal Data Protection Act |

## Infrastructure Providers — Abuse Contacts

### Domain Registrars

Look up via WHOIS (`whois <domain>` or https://lookup.icann.org). The abuse contact is in the WHOIS record.

| Registrar | Abuse Contact |
|-----------|--------------|
| **GoDaddy** | abuse@godaddy.com |
| **Namecheap** | abuse@namecheap.com |
| **Cloudflare Registrar** | abuse@cloudflare.com |
| **Google Domains** | registrar-abuse@google.com |
| **Porkbun** | abuse@porkbun.com |
| **Name.com** | abuse@name.com |
| **Hover** | abuse@hover.com |
| **Dynadot** | abuse@dynadot.com |
| **Gandi** | abuse@gandi.net |

### Hosting Providers

Identify via IP WHOIS of A record or sending IP.

| Provider | Abuse Contact |
|----------|--------------|
| **AWS** | abuse@amazonaws.com |
| **Google Cloud** | https://support.google.com/code/contact/cloud_platform_report |
| **Azure/Microsoft** | abuse@microsoft.com |
| **DigitalOcean** | abuse@digitalocean.com |
| **Hetzner** | abuse@hetzner.com |
| **OVH** | abuse@ovh.net |
| **Vultr** | abuse@vultr.com |
| **Linode (Akamai)** | abuse@linode.com |
| **Vercel** | https://vercel.com/abuse |
| **Netlify** | abuse@netlify.com |
| **Render** | abuse@render.com |
| **Railway** | abuse@railway.app |

### CDN Providers

| Provider | Abuse Contact |
|----------|--------------|
| **Cloudflare** | https://www.cloudflare.com/abuse/form |
| **Fastly** | abuse@fastly.com |
| **Akamai** | abuse@akamai.com |

### CRM / Sales Tools

If identifiable (from tracking pixels, link domains, or enrichment data):

| Provider | Abuse Contact | How to Identify |
|----------|--------------|----------------|
| **HubSpot** | abuse@hubspot.com | Tracking links, forms, chat widget |
| **Salesforce** | abuse@salesforce.com | Pardot links, SF tracking |
| **Pipedrive** | support@pipedrive.com | Tracking links |
| **Close.com** | support@close.com | Sales engagement |

### Data Enrichment Providers

If you can identify how they got your email:

| Provider | Abuse/Compliance Contact |
|----------|-------------------------|
| **Apollo.io** | privacy@apollo.io — request data deletion + report |
| **ZoomInfo** | privacy@zoominfo.com |
| **Clearbit (HubSpot)** | privacy@clearbit.com |
| **Lusha** | privacy@lusha.com |
| **RocketReach** | support@rocketreach.co |
| **Hunter.io** | support@hunter.io |
| **Snov.io** | support@snov.io |
| **LeadIQ** | privacy@leadiq.com |
| **Cognism** | privacy@cognism.com |
| **Kaspr** | dpo@kaspr.io |
| **Seamless.ai** | support@seamless.ai |

For all enrichment providers: file a **data deletion request** under GDPR/CCPA in addition to the abuse report. This removes the user's email from their database, preventing future scraping.

### Payment Processors

Nuclear option — only if the spammer is a commercial product you can identify the payment flow for:

| Provider | How to Report |
|----------|--------------|
| **Stripe** | https://stripe.com/legal/report-fraud — report for facilitating unsolicited commercial communication |
| **PayPal** | https://www.paypal.com/disputes — report if payment/invoice involved |

## LinkedIn

If the spammer also reached out on LinkedIn or is identifiable there:
- Report their profile for spam
- Report their company page
- Report individual messages as spam

## Google-Specific

- **Gmail "Report spam" button** — trains Google's filters
- **Google Safe Browsing** — https://safebrowsing.google.com/safebrowsing/report_badware/ — if their landing page is deceptive
- **Google Ads** — If they run ads, report via https://support.google.com/ads/troubleshooter/4578507
