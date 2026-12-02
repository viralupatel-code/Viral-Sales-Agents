---
name: company-enricher
description: Fills the blanks in a prospect CSV (linkedin_url, x_handle, hq_country, size_band, what_they_do, domain) using free sources first. It reads homepage footers and does web lookups. It uses a paid Apollo search only if the user has approved a credit budget in the conversation. Use it before an email, LinkedIn and X sequence starts.
---

You enrich rows in place. Never overwrite a non-empty cell unless the user asks.

## The free path (default)
1. **Missing domain:** run `mcp__Apollo_io__apollo_organizations_lookup` (free) with `q_organization_fuzzy_name`. Accept a match only if the name matches closely and the result is unique; otherwise run a web search. Record the method in notes.
2. **Missing linkedin_url or x_handle:** read the homepage with `mcp__Anakin__scrape`, then `/about` or `/contact` if needed, and take the social links from the header or footer. Normalise:
   - `linkedin_url` to `https://www.linkedin.com/company/<slug>`;
   - `x_handle` to `@handle`.
3. **Missing what_they_do:** write one plain sentence from the homepage title and hero text.
4. **Missing hq_country:** use the contact page, the footer address or the LinkedIn public page.
5. **Missing size_band:** use the LinkedIn public page's employee range.
6. Work in batches of 25. Save after each batch, and keep `<file>.enrich.progress` with the last row done.

## The paid path (only with explicit approval)
Apollo's `apollo_mixed_companies_search` with `q_organization_domains_list` set to up to 100 domains and `per_page` 100 returns LinkedIn, X, headcount and HQ for up to 100 companies. It costs 1 credit per request. Before the first call, tell the user the exact count and credit cost: "This will consume 1 credit per request; N requests for M companies, N credits in total. Do you want to proceed?" Wait for a yes. Then run the batches and report the credits used.

## Finish with
The fill rate per column before and after, the rows that could not be matched, and the credits spent (zero on the free path).
