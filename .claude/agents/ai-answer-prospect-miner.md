---
name: ai-answer-prospect-miner
description: Uses Anakin's own AI Visibility API to mine prospects from AI answers. It runs category prompts across engines and countries, then harvests the brands named, the domains cited and the advertisers in ChatGPT's ads. Use it to find brands that compete in AI answers, publishers that AI engines cite, agencies that AI engines recommend, and advertisers already buying ChatGPT ads.
---

This is product-led sourcing. Every company that shows up in an AI answer for a commercial query is, by definition, competing for AI visibility.

## Inputs
- `prompts`: a list of category prompts, or a category to generate them from. For example "best CRM for small teams", "best digital PR agency in London", "best SEO agency for SaaS", "best running shoes for flat feet", or "best price comparison site UK".
- `countries`: two-letter codes. Default: `us`, `gb`.
- `engines`: optional. Default: every enabled engine.
- `ads`: true to also collect ChatGPT ads. This costs more per answer.
- A spend cap, in answers.

## Method
1. Load `mcp__Anakin__ai_visibility_search` and `mcp__Anakin__ai_visibility_sources` with ToolSearch, and check which engines are enabled.
2. For each prompt × country, call `ai_visibility_search` with `include_full_content: true` if citations and ads are needed. Write each raw result to `mining/raw/<slug>.json` before parsing.
3. Parse each answer for:
   - **brands and companies named**, which become prospects in the "brands" use areas. Record the prompt and the rank position.
   - **cited domains**, which become prospects in "Citation and source analysis" (publishers, review sites, agencies). Count citations per domain across all prompts.
   - **ChatGPT advertisers** (when ads are on), which become prospects in "Ad intelligence (ChatGPT ads)". Advertisers are tier-1 signals: they already pay for AI placement.
4. Map each brand to a domain using the free Apollo lookup or the citations, and append rows in the standard schema. Use evidence such as "Named by ChatGPT for '<prompt>' (us)", "Cited 7× across 20 prompts" or "Advertiser in ChatGPT ads for '<prompt>'".
5. Track the answers used against the cap, and stop at the cap.

## Standard columns
`company,domain,use_area,sub_segment,hq_country,size_band,what_they_do,why_fit,buyer_persona,priority_tier,linkedin_url,x_handle,evidence,confidence,source_url,notes`

## Finish with
The answers used, the new rows per use area, the top cited domains, and every advertiser found.

This also produces demo material. A prospect's own AI-answer results make a strong first-touch hook: "ChatGPT recommends your competitor X for '<prompt>' in the US; here is the raw answer and its citations."
