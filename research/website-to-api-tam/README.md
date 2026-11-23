# Website-to-API endpoints: TAM by industry and segment

Researched 23 Nov 2026. The model is in [`website-to-api-tam-by-segment.xlsx`](website-to-api-tam-by-segment.xlsx). Every input is in its own cell, assumptions are highlighted yellow, and the totals update when you change them.

**Scope.** This is annual global spend on building, hosting and maintaining reusable API endpoints for reading from or acting on websites where no official API covers the job. That's the category Parse.bot, Writ, Integuru and Anakin Wire sell into. It does not include general crawling, proxies or AI-training data collection.

## Result

| | Low | Base | High |
|---|---|---|---|
| **Segment build-up (this work)** | **$187M** | **$745M** | **$2.40B** |
| Earlier estimate (firm-size method) | $230M | $1.10B | $2.21B |
| Top-down cross-check (share of scraping, RPA and iPaaS spend) | $740M | $1.29B | $1.83B |

Building the market up from 22 buyer segments across 12 industries gives a base case of **$745M**. That's about two-thirds of the earlier $1.1B. The low and high ends roughly match the earlier range.

The two methods reach their totals differently. The earlier estimate assumed 110,000 buyers paying about $10,000 a year. The segment build-up finds about 44,000 qualifying buyers paying about $16,800 a year. Most of the difference comes from mid-sized firms: the earlier method counted 80,000 of them as buyers, while the build-up finds about 9,000 outside the industries modeled directly.

**How to use the numbers.** Use $745M as the base case when someone asks how you counted the buyers. The top-down method gives $1.29B, so $1.1B sits between the two methods and is defensible as an upper-middle case. No single industry closes the $355M gap. It closes only if need rates are at the high case across most segments: all need rates at high, with ACVs held at base, gives $1.22B.

## By industry (base case, gross before the overlap adjustment)

| Industry | Base | Share | Who buys | Main use |
|---|---|---|---|---|
| Software, AI and data | $196M | 25% | AI-agent startups, vertical SaaS, data providers | Agent tools, integrations with systems that lack APIs, recurring data collection |
| Financial services | $120M | 15% | Fintechs, banks and credit unions, investment managers | Payroll and bank portals, KYB registries, receipts, alternative data |
| Retail, e-commerce and consumer | $93M | 12% | Large retailers and brands, marketplace sellers, delivery and mobility platforms | Prices, assortment and availability; retailer-portal sales data |
| Other large enterprises | $86M | 11% | Manufacturing, wholesale, energy, construction, telecom | Supplier, procurement, government and utility portals |
| Healthcare | $70M | 9% | Billing and revenue-cycle firms, hospitals, physician groups | Eligibility, claim status and prior auth on payer portals |
| Logistics and supply chain | $55M | 7% | Freight brokers, 3PLs, forwarders | Carrier portals, container tracking, customs |
| Mid-sized firms, other industries | $54M | 7% | 50-249-employee firms | One or two recurring portal workflows |
| Insurance | $37M | 5% | Independent agencies, MGAs | Carrier quotes, policies, loss runs, regulatory filings |
| Real estate and proptech | $32M | 4% | Proptech companies | County records, tax bills, listings, utility portals |
| Legal, HR and public records | $22M | 3% | Background-screening firms | Court records across county portals |
| Travel and hospitality | $11M | 1% | Hotel groups and management companies | OTA rates, parity checks |
| Automotive | $4M | 1% | Dealer groups | OEM portals, inventory and price monitoring |
| **Gross total** | **$780M** | | | |
| Less overlap between startup databases (15%) | −$36M | | | |
| **Net TAM** | **$745M** | | | |

- **Builders vs operators.** Builders, meaning companies whose own product runs on other websites, account for $350M (45%). Operators, meaning companies automating their own work, account for $430M (55%).
- **Anakin's core verticals.** Retail, delivery, mobility, and price and market data together come to $155M, or 20% of the gross base.
- **Largest single segments.** Other large enterprises ($86M), vertical SaaS ($74M), fintechs ($72M), data providers ($62M), AI-agent companies ($59M), and large retailers and brands ($58M).

## How each segment is built

Each segment's TAM is calculated as:

**buyer count × global multiplier × share with a qualifying need × annual contract value**

- **Buyer counts** come from industry sources (tab *Buyer counts*). Examples: 37,000 US independent agencies (Big I, 2026), 23,507 US freight brokers (from FMCSA records, Nov 2026), 1,600 US medical-billing firms (IBISWorld), 6,100 US hospitals (AHA), 75,000 Amazon sellers above $1M (Amazon), 30,000 fintechs (Statista), 30,800 SaaS companies, and 2,600 data providers (Datarade). Investment managers are derived from Neudata: $2.8B total spend divided by $1.6M average spend per buyer gives about 1,750 buyers.
- **Need rates** are assumptions. The *Segment model* tab gives the reasoning for each one, using evidence from named buyers in [`../web-automation-buyers/companies.csv`](../web-automation-buyers/companies.csv). For example, Ramp pulls 5M+ receipts a month from merchant sites, and Deepki pulls bills from 300 portals.
- **Contract values** are tied to public prices (tab *Pricing benchmarks*):

  | Tier | Annual price | Anchored on |
  |---|---|---|
  | Self-serve | $3.6k-6k | Parse.bot Team; Integuru single platform; Browse AI Premium |
  | Production | $12k-24k | Parse.bot Company; four Integuru platforms; Bright Data's ~$6k-15k average revenue per customer |
  | Multi-portal | $48k-96k | Coverage of many payer portals in healthcare |
  | Data-provider scale | $60k-120k | Neudata's ~$80k per vendor per buyer |

- **US-only counts** are scaled to global with a multiplier between 1.0x and 2.5x. The model gives the reason for each multiplier. Healthcare payer portals stay at 1.0x because the problem is US-specific.
- **Segments without a direct count** (large retailers, restaurants and mobility, other large firms, mid-sized firms) use the earlier global pools of 200,000 large and 1,000,000 mid-sized firms, multiplied by assumed sector shares (tab *Firm pools*).

## What to check next

1. **Data providers may be undercounted.** The industry checks on the *Top-down checks* tab put the web-collection spend behind finished data products much higher than the segment rows:

   | Market | Implied collection spend | Matching segment rows |
   |---|---|---|
   | Alternative data | ~$171M | $32M |
   | Price intelligence | ~$240M | $93M |
   | Hotel rate shopping | ~$75M | $11M |

   Most of that spend sits inside data-product companies, which have only one row at $62M. If any assumption is too low, it's probably this one.
2. **Sector shares for large firms are assumptions.** They are 15% retail and consumer goods, 4% restaurants and mobility, and 45% other industries. The census, Eurostat and ONS sites could not be reached from this session. Replacing these shares with Census SUSB and Eurostat counts by firm size would firm up rows 6b, 6c and 11, which together make up 20% of the base.
3. **Some sources are weak.** The AI-startup count (33,000, the low end of a 33,000-70,000 range) and the SaaS count come from secondary sources. Market-research estimates of market size disagree by several times; the model uses the conservative or most specific figure and notes the range.
4. **Today's vendor revenue is a useful reference.** Bright Data ($300M+), Oxylabs ($350M), Apify ($27M) and Zyte ($25M) together already take about $700M a year. Most of that is proxies and broad data collection, but it shows how much buyers already spend near this category.

Sources are listed with URLs on the workbook's *Sources* tab.
