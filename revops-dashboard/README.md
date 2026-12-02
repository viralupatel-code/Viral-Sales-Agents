# RevOps Dashboard · VP Sales

Live Google Sheet: https://docs.google.com/spreadsheets/d/1rMoivN-XBxUsgp4AUp6J_XDs_YkvVlIJxxYORwDNPwA/edit

A revenue operations view that answers four questions every day without anyone copying data:

1. **Are we on track this month?** Plan vs closed by segment and by person, with pace to date.
2. **Is the activity enough?** Meetings per person per day and per week, against the plan, and whether outreach volume can produce the meetings still needed.
3. **Are we working the right companies, regions and deal sizes?** Meetings vs new MRR by region, company type and deal-size band; top customers and concentration; Prospects Tracker pipeline by region; meeting quality by who booked it.
4. **What data is missing?** Untagged companies, payments with no owner, meetings with no person, people with no plan.

## How data flows

```
Product Revenue (Stripe)  ──IMPORTRANGE──►  Import · Activity   ('All activity'!A1:R)
  (Stripe every 5 min,                       Import · Goals      (Goals!A1:N)
   Instantly, calendars,                     Import · Tracker    ('Tracker import'!A2:W = Prospects Tracker)
   Slack, Prospects Tracker)                 Calc!BL2            ('Start here'!A2, last sync time)

AEO / GEO Final  ─────────IMPORTRANGE──►  Import · Universe   (Universe!A1:E: bucket, company, domain, country, region)

Team Update tab (team input)  ┐
Daily Log tab (optional)      ┴──►  Calc  ──►  Dashboard · Team Activity · Focus
```

`Calc` adds to every activity row: week, region, where the region came from, company type, deal-size band, and whether the row is in a sales segment. It also parses the "This month" section of Goals (target, closed, meetings done, expected by today, planned, status, why) and builds the team roster.

### Region resolution (first match wins)

1. Team Update tag (typed by the team)
2. Prospects Tracker `Location` (India / US / EU / RoW)
3. AEO / GEO list, matched on domain, then on company name (country mapped to region on Settings)

Company names are normalised the same way the Stripe sheet's `All activity` formula does it (lower case, strip protocol, `www.` and email local part, keep the first label of a domain, drop legal suffixes and punctuation), so keys line up across sources.

## What the team does (the "minimal update")

| Where | Who | How often | What |
|---|---|---|---|
| Team Update (this file) | Any rep | ~2 min a week | Companies the sheet can't place appear on the right; copy the name into column A and pick a region (company type optional). |
| Daily Log (this file) | Each rep, optional | 30 s a day | LinkedIn touches, calls, manual emails: the activity no system records. |
| Product Revenue (Stripe) | Unchanged | As today | Sales owner / business line on Transactions, Person / Segment on Meetings, the plan on Goals. |
| Prospects Tracker | Unchanged | As today | Status, Location, Q / DQ. |

## First-time setup

IMPORTRANGE needs one click per source file from an editor of this sheet: open **Import · Activity**, select A1, choose **Allow access**; then the same on **Import · Universe**. Goals and Tracker imports share the Stripe file's permission.

## Settings worth knowing

- Holidays (Settings A47:A58) are left out of working-day maths. Empty by default.
- Deal-size bands, region mappings, company-type list and look-back windows are yellow cells on Settings.
- Source spreadsheet IDs live on Settings B5:B6, so the imports can be repointed without editing formulas.

## Known limits

- Instantly sends monthly totals dated the 1st, so emails and replies can't be split by day or week; daily/weekly productivity uses meetings, deals and the Daily Log.
- The plan comes from Goals' "This month" block. If someone types a month in Goals' *Show month* cell, the dashboard follows it.
- Self-serve customers that only have a personal email (gmail etc.) can't be placed in a region and stay "Not tagged".
