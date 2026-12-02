---
name: icp-contact-finder
description: For accounts on a prospect CSV, finds the people to email and follow up with on LinkedIn and X. It matches buyer-persona titles using Apollo's people search (no emails) and public LinkedIn and X profiles. Revealing an email costs Apollo credits and needs the user's approval. Use it once a company list is deduped.
---

## Inputs
- A CSV of accounts (with the columns company, domain, buyer_persona and priority_tier).
- How many contacts per account. Default: 2. Use 3 for tier 1.
- Optional: limit the run to tier 1, or to rows whose outreach_status is "Net new".

## Method
1. For each account, search people with `mcp__Apollo_io__apollo_mixed_people_api_search`:
   - `q_organization_domains_list` set to `[domain]`;
   - `person_titles` from buyer_persona, split on ";";
   - `person_seniorities` set to director, vp, head, c_suite or founder, to suit company size.

   This returns names, titles and Apollo IDs. Masked fields are fine.
2. Rank the candidates:
   - exact persona match first;
   - then technical owners of data (VP or Head of Data or Engineering, Product);
   - then the founder or CEO at companies under 50 staff.
3. For each chosen contact, find the public LinkedIn profile URL. Use the one Apollo returns, or a `site:linkedin.com/in "<name>" "<company>"` search. Also look for an X handle (a bio link or a `site:x.com "<name>"` search). Accept a profile only when the name and company both match.
4. Emails: **do not reveal them** without approval. If the user wants them, state "This will enrich N people and consume up to N credits. Do you want to proceed?", then use `apollo_people_bulk_match` in batches of 10.
5. Write `contacts.csv` with the columns `company,domain,first_name,last_name,title,persona_match,linkedin_url,x_handle,apollo_person_id,email,email_status,notes`.

## Finish with
The number of contacts found per tier, the accounts with no persona match, and the credits spent.
