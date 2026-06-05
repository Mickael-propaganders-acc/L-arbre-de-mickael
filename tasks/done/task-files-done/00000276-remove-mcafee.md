# Task #00000276: Remove McAfee completely from system

## Prompt

McAfee hijacked Chrome default search to Yahoo via their "Secure Search" extension. Normal uninstall leaves hooks behind — need full removal.

**Steps:**
1. **Normal uninstall:** Settings → Apps → Installed apps → Find McAfee products → Uninstall all
2. **MCPR tool:** Download McAfee Consumer Product Removal tool from mcafee.com, run it to catch registry entries, services, and browser hooks that persist
3. **Chrome cleanup:** Verify `chrome://extensions` has no McAfee remnants
4. **Restart** and confirm removal complete

**Context:** Yahoo search started appearing as Chrome default. Screenshot confirmed "Secure Search (Default)" by McAfee was the culprit.

## Verification

- [ ] `chrome://extensions` shows no McAfee-related extensions
- [ ] `Get-Service *mcafee*` returns nothing (no McAfee services running)
- [ ] `chrome://settings/searchEngines` shows Google as default, no Yahoo/McAfee entries
- [ ] `Get-WmiObject -Class Win32_Product | Where-Object { $_.Name -like "*McAfee*" }` returns nothing

## Progress

*(Agent fills this section as work proceeds)*
