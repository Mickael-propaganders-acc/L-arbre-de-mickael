---
name: fill-in-forms
description: Form automation and GUI bureaucratic tasks. Auto-invoke for "fill this form", "fill out the form", "book this appointment", "complete this application", "enter my details", or when handling web forms and GUI data entry.
---

# Fill In Forms

*Trigger: "fill this form", "book this appointment", GUI bureaucratic tasks*

## Approach

See `.claude/reference/claude-desktop.md` → Form Automation

**Summary:**
1. **Preferred:** Claude for Chrome (beta) for web forms
2. **Fallback:** Windows-MCP for non-browser or complex GUI

## Personal Details

Read from `secrets/.env` via Filesystem MCP. Fields: `FULL_NAME`, `FIRST_NAME`, `LAST_NAME`, `GENDER`, `PERSONAL_EMAIL`, `PHONE_NUMBER`

## Usage Pattern

1. User says "fill this form" or "book this appointment"
2. Read `secrets/.env` to get current values
3. Use Windows-MCP Type-Tool to fill fields
4. Confirm with user before submitting

## Natural References

When Minh says "my email" or "my phone number" during automation, read from .env rather than asking.

## Adding Fields

If a form needs details not in .env (address, DOB, etc.), ask Minh once, then suggest adding to the file for future use.
