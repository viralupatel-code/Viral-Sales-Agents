# AE account segregation: Shubham's workbook vs the Dec new list

Checked 2 Dec 2026. Read-only: nothing was changed in either Google Sheet.

- **Original (accounts in use):** "AEO / GEO Final", Shubham's workbook. Universe, SDR tabs (Akshay, Nishith, Sreeya, Sreeya + Nishith), Instantly, Net new_To redistribute, Old_Distributed, OLD_Off Segment, Exclusion List.
- **New (accounts for the two AEs):** "AEO GEO Universe Market Definition and Coverage Gaps". Companies (master) and New list (Dec), 3,781 accounts: Gautam 1,891, Harneet 1,890.

## Result

The split is clean on the main test: **no AE account shares a domain with an SDR-assigned, already-mailed, Prospects Tracker or do-not-contact account.** The AE list is also internally sound: both AEs match the master tags row for row, tier and segment mix are balanced, and none of the 30 holding groups is split between the two AEs.

It is not yet segregated on the original side, and there are 31 accounts to review.

| # | Finding | Count |
|---|---|---|
| 1 | AE accounts still listed in the original's `Net new_To redistribute` tab with a blank Owner, so nothing there says they are reserved | 1,980 (plus 20 in the Instantly NOT REACHED section) |
| 2 | Confirmed overlap: AE account is already owned or mailed (Cockpyt AI, Prox Digital Agency; both have no domain, so the domain match could not catch them) | 2 |
| 3 | Same name as an SDR or mailed account on a different domain, likely the same company | 13 |
| 4 | Same name as an SDR or mailed account on a different domain, probably a different company | 10 |
| 5 | Listed as OFF SEGMENT in the original's Instantly tab but reclassified to SEO and GEO for the AEs (Acquia, Sitecore, Bazaarvoice, Skai, Isentia, Pulsar) | 6 |

The 2,000 released accounts split exactly 1,000 each. The 1,980 Universe accounts sit in both Universe and the redistribution tab, and the other 20 come from the Instantly NOT REACHED section.

## Other points

- **What is left for the SDR team is almost all agencies.** After the AE list, 3,179 relevant net-new accounts remain unassigned, of which 3,148 are Agencies, 17 Pure GEO and 14 SEO and GEO. The AEs took essentially the whole undistributed Pure GEO and SEO and GEO pool.
- **601 AE accounts have no domain** (mostly Clutch-directory agencies). They can only be matched by company name, which is how items 2 to 4 above were found. Names in Japanese were not name-matched.
- **Rank & Scale (Gautam)** looks like a different company from Rankscale, which is in the Prospects Tracker and the Exclusion List. Worth a quick look given that account is do-not-cold-mail.
- No AE account is in the Exclusion List or in OLD_Off Segment.

## Files

- `reserve-in-original-sheet.csv`: the 2,000 accounts to mark as AE-reserved in the original, with their row numbers in Universe, `Net new_To redistribute` (or the Instantly tab), and the AE name.
- `accounts-to-review.csv`: the 31 flagged accounts with what each conflicts with and a suggested action. The "likely same" and "probably different" calls are my read of the names and domains, not checked on the sites.

Matching: domains lower-cased with `http`, `www` and path removed. Rows with no domain are matched by company name with legal suffixes (Ltd, GmbH, Inc and so on) removed.
