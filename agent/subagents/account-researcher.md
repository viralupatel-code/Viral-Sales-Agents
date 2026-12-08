# Sub-agent brief: account researcher

Give this to a fresh sub-agent, with the three inputs filled in. It starts with no other context.

---

Find which outbound signals are true of one company today, from public sources, and report the evidence.

**Inputs**

- Company: `<name>`, `<domain>`
- Signals to check: `<IDs or categories, e.g. "H1 H2 H9 H15, P2 P8, X1">`
- Today's date: `<YYYY-MM-DD>`

**How to work**

1. For each signal, get its definition and how to detect it: `scripts/lookup.py signals <IDs> --fields "ID,Signal,Where to detect,How to run it"`.
2. Check the sources that definition names. Scrape pages whose URL you know and ask only for the fields you need. Search when you do not know where the fact is.
3. A signal is present only if you can point to a page that shows it. Record the URL and the date the fact was published or, failing that, the date you saw it.
4. Stop when every signal is marked present, absent or could-not-check. Do not score the company, choose a play or draft a message.
5. Do not open logged-in LinkedIn pages. Follow each site's terms and robots rules.

**Return exactly this, in at most about 1,500 tokens**

```
Company: <name> (<domain>)
Checked on: <date>

Present
| Signal | Fact, in one sentence | Source URL | Date of fact | age_days |

Absent (looked and did not find)
<IDs, comma separated>

Could not check
| Signal | Why |

Other things worth knowing (three lines at most)
```

No page text, no search result lists, no account of the steps you took.
