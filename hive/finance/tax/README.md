# CFP-4: Tax Planning

The CFP Board's fourth planning domain. Covers:
- Income tax filings (current jurisdiction = Singapore IRAS)
- Capital gains
- Tax-advantaged accounts (SRS — cross-ref `../retirement/`)
- Tax-relevant decisions (deductions, donations, employment structure)
- Future US IRS exposure (if/when becoming US tax-resident)

## Subfolders

| Folder | Purpose |
|---|---|
| `sg/` | Singapore — IRAS Notices of Assessment, YA filings, SRS strategy notes |
| `us/` | US — empty until US tax exposure arises (RSU plans, US-resident move, etc.) |

## File Naming Convention

- *YA-tagged docs* use the tax year (not assessment year): `2025-NOA.md` for the NOA covering income year 2025 (YA 2026). Frontmatter records both the income year and the NOA issue date.
- *Filing docs:* `tax-filing-YYYY.md` (where YYYY = income year)
- *SRS-relevant decisions:* `srs-decision.md` lives at `../retirement/srs-decision.md` since SRS is a retirement vehicle. Cross-ref from here.

## ISO 20022 / OFX Tax Mapping

Tax documents are not normally part of OFX/ISO 20022 exports (those are payment/securities messages). Singapore IRAS has its own portal (myTax) with its own download formats. When you scrape or upload IRAS-issued documents, the raw lives in `ehoy-data/raw/iras-tax-forms/` (create when needed) and the parsed/canonical summary lives here.
