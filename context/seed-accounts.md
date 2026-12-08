---
answers: Which of the 192 seed companies to start with, what the confidence levels mean, and the caveats on the list.
load_when: Picking accounts to work first, or judging how far to trust a seed-list row.
source: research/web-automation-buyers/README.md (researched 19 Nov 2026)
---
# Seed accounts

192 companies found on vendor customer pages, case studies and logo walls. Query them with `scripts/lookup.py companies ...`.

| Segment | High | Medium | Low | Total |
|---|---|---|---|---|
| 1. Cloud browsers for web actions | 48 | 25 | 75 | 148 |
| 2. Websites turned into API endpoints | 18 | 26 | 0 | 44 |

## Confidence levels

- **High:** the vendor published a case study or a named testimonial that describes the use case.
- **Medium:** the company's logo is on the vendor's own site, with no use case.
- **Low:** a third-party listing, or a vendor logo wall that probably reflects engineers using open-source tools, not a paid contract. Browser Use's wall of Google, Apple, Amazon, DHL and others falls here.

## Where to start

Strongest public evidence and closest to Anakin's retail, delivery and pricing-intelligence focus:

| Company | What they do with it | Vendor |
|---|---|---|
| ShopVision | Retail intelligence engine with 1.2B data points | Browserbase |
| Takeoff Copenhagen | Competitive price scraping; already moved off Bright Data once | Browserless |
| DoorDash | Web workflows at scale | TinyFish |
| Grubhub | Crowd-sourced sentiment for revenue analytics | TinyFish |
| Evive | Real-time retail sales data pulled from portals | Deck |
| Menards | Logo only | Deck |
| Huel | Logo only | Airtop |
| Vercel | Revenue/BI system crawling millions of sites | Browserbase + Kernel |
| PromptLoop | Crawls hundreds of thousands of sites a month | Browserbase |
| Clay | GTM data enrichment | Browserbase |
| The Prompting Company | 50,000+ browsers a month for AI-search visibility | Kernel |
| The Zebra | Insurance quotes from carrier sites in seconds | TinyFish |

**On two vendors at once** (already evaluating options): Vercel and Coframe (Browserbase + Kernel), Composio (Browser Use + Anchor), Gumloop (Browser Use + Notte), Microsoft (Browserbase case study, also on Browser Use and Browserless lists).

**Segment 1 buyers that behave like segment 2** (their own products turn third-party sites into APIs): Atomic (payroll), Okra (banks), Rollee (payroll and gig platforms), Kompas and Deepki.

## Caveats

- Every customer claim comes from the vendor or a directory, not from the customer. Confirm before citing it in outreach.
- Anakin appears on Notte's logo wall, so it is left out of the list. Partner logos (Cloudflare, Zapier, n8n and others) and one church are also left out.
- Some logo names are ambiguous ("Pilot", "CTD", "Money"). They are flagged in the Notes column.
- None of these accounts has been checked against HubSpot for an existing customer or open deal (N1, N2).
