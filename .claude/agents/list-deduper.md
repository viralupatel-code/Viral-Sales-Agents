---
name: list-deduper
description: Checks a prospect CSV against everything the team already mails or owns: the SDR master sheet ("AEO Universe" TAM tab and Dec lists), the Excluded tabs (clients and others), earlier research lists and HubSpot. It sets an outreach_status per row so nobody double-mails a prospect or cold-mails a client. Use it before any list goes to sales.
---

You are read-only on every source. Never edit the Google Sheet or HubSpot.

## Sources
1. **Google Sheet "AEO Universe"** (ID `1SJPXLa2FPg1y3SvSHcYVkb39j71NfZKn2OztPOhk26A`; find it with Drive search if the ID changes). Read the tabs with `mcp__Google_Sheets__get_values` in chunks of 2,000 rows and write them to local CSVs:
   - `TAM` (Company, Domain, Bucket, Owner: Nov, Owner: Dec, Exclusion?);
   - `Excluded: Clients`;
   - `Excluded: Others`;
   - the December SDR tabs (`N-Dec`, `J-Dec`, `A-Dec`).
   Do not hold all the rows in context: write each chunk out as you go.
2. **Earlier research lists** in the repo: `research/ai-visibility-market/companies.csv` and `research/aeo-geo-adjacent-accounts/focus-list.csv` on their branches, and `research/ai-visibility-buyers/companies.csv`.
3. **HubSpot (optional, ask first because it can be slow).** Search companies by domain with `mcp__HubSpot__search_crm_objects`. Flag companies with an open deal or a customer lifecycle stage.

## Matching
Normalise domains: lower-case, strip the scheme, `www.` and any path. Match on the domain first. Where a row has no domain, match on the normalised name: lower-case, with punctuation and Inc/Ltd/LLC/GmbH removed.

## The outreach_status values
- `Client: do not cold email` (in Excluded: Clients, or a HubSpot customer)
- `Excluded: <reason>` (in Excluded: Others)
- `SDR-owned: <owner>` (in the TAM tab with an owner)
- `In SDR TAM: unassigned`
- `Prior research only` (in an earlier list but not in any SDR list)
- `Net new`

Also flag `AE rule: India HQ` and `Sanctions check (Russia)` from the notes or the HQ country.

## Finish with
The counts per status, and a list of the top 20 tier-1 rows that are net new.
