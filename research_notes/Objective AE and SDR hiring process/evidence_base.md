# Evidence base: what predicts sales performance, and how to make AE/SDR selection objective (less biased, less noisy)

> Compiled 2 Dec 2026 for a VP of Sales at a growth-stage B2B SaaS company hiring Account Executives (AEs) and Sales Development Reps (SDRs) in India and/or the US/UK.
> **Labels:** **[PR]** = peer-reviewed research; **[IND]** = independent industry data; **[VP]** = vendor or practitioner data/opinion. **[VP-academic]** marks non-peer-reviewed articles by academics (HBR, MIT Sloan Management Review, SIOP's TIP newsletter, trade magazines).
> **Conventions:** "Validity" means the correlation with overall job performance unless stated. "Operational validity (ρ)" is corrected for criterion unreliability and, where justified, for range restriction. "B–W d" is the standardized Black–White mean difference in US data.
> **Access note:** the session's network policy blocked direct page fetches. Pages were therefore read through a remote scraping connector. Where publisher pages were paywalled, abstracts were read from the OpenAlex index (api.openalex.org) or the Semantic Scholar API, and the DOI is given as the canonical URL. "Abstract-level" means only the abstract was read.

---

## Q1. How well do selection methods predict job performance in general? (Schmidt & Hunter 1998, the Sackett et al. 2022/2023 revision, and the 2023–2026 debate)

### Takeaway
In 2022, Sackett, Zhang, Berry & Lievens re-analysed the classic meta-analyses. They concluded that range-restriction corrections had been applied too generously, which cut most validities by about .10–.20 and reordered the ranking:
- **Top tier:** structured interviews (ρ = .42), job knowledge tests (.40), empirically keyed biodata (.38) and work samples (.33).
- **GMA (cognitive) tests:** .31 in the older data and only .23 in 21st-century data.
- **Weak:** unstructured interviews (.19), years of experience (.07) and education (.10; Schmidt & Hunter's figure, never re-estimated).

Every estimate varies widely across settings. Oh, Le & Roth (2023) dispute how much range restriction should be corrected, which mainly affects GMA's rank. Neither side disputes the core message that **job-specific, structured methods outperform general traits and unstructured judgement.**

### Cited Findings

**Validity table: Schmidt & Hunter (S&H, 1998) vs Sackett et al. (2022, as updated in 2023)** [PR]
Source: Sackett, Zhang, Berry & Lievens (2023), Table 1, in [Industrial and Organizational Psychology 16:283–300 (open-access PDF)](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf) (doi:10.1017/iop.2023.24). The table reproduces Table 3 of [Sackett et al. 2022, JAP 107:2040–2068](https://doi.org/10.1037/apl0000994). The B–W d values come from Dahlke & Sackett (2017), except GMA (Roth et al. 2011) and job knowledge (Roth et al. 2003). Some d values come from non-applicant samples.

| Method | S&H 1998 | Sackett ρ | SD of ρ | Lower 80% credibility value | B–W d |
|---|---|---|---|---|---|
| Structured interview | .51 | **.42** | .19 | .18 | .23 |
| Job knowledge test | .48 | **.40** | .13 | .23 | .54 |
| Empirically keyed biodata | .35 | **.38** | .09 | .26 | .33 |
| Work sample test | .54 | **.33** | .09 | .21 | .67 |
| GMA / cognitive ability test | .51 | **.31** (21st-century data: **.23**) | .14 | .13 | .79 |
| Integrity test | .41 | **.31** | .20 | .05 | .10 |
| Personality-based ("mixed") EI | — | .30 | .17 | .08 | .22 |
| Assessment center | .37 | .29 (updated to **.33**) | .09 | .17 | .52 |
| SJT (knowledge instructions) | — | .26 | .10 | .13 | .39 |
| SJT (behavioral-tendency instructions) | — | .26 | .12 | .11 | .34 |
| Conscientiousness, contextualized ("at work" items) | — | .25 | .00 | .25 | −.07 |
| Interests (person–job fit) | .10 | .24 | .25 | −.08 | .33 |
| Emotional stability, contextualized | — | .23 | .10 | .10 | .09 |
| Ability-based EI | — | .22 | .05 | .16 | n/a |
| Rationally keyed biodata | — | .22 | .06 | .14 | .33 |
| Extraversion, contextualized | — | .21 | .08 | .11 | .16 |
| Conscientiousness, overall (general items) | .31 | .21 | .15 | .02 | −.07 |
| **Unstructured interview** | .38 | **.19** | .16 | −.01 | .32 |
| Agreeableness, contextualized | — | .19 | .13 | .02 | .03 |
| Openness, contextualized | — | .12 | .00 | .12 | .01 |
| Extraversion, overall | — | .11 | .13 | −.06 | .16 |
| Agreeableness, overall | — | .10 | .14 | −.08 | .03 |
| Emotional stability, overall | — | .09 | .08 | −.01 | .09 |
| **Job experience (years)** | .18 | **.07** | .11 | −.07 | .49 |
| Openness, overall | — | .06 | .07 | −.03 | .10 |
| Reference checks | .26 | not re-estimated | | | |
| Years of education | .10 | not re-estimated | | | |

**Size and cause of the revision**
- Revised validities are lower across the board: .21 lower for work samples, .20 lower for cognitive ability and .19 lower for unstructured interviews. "Cognitive ability is no longer the stand-out predictor"; "structured interviews emerged as the predictor with the highest mean validity" [PR]. — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- The cause: range-restriction corrections derived from predictive studies of applicants were applied to concurrent studies of incumbents. About 80% of studies are concurrent, and range restriction in them is usually small, so the uniform correction overcorrected. The authors adopt a "principle of conservative estimation": do not correct without a sound basis. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**Updates since 2022**
- **GMA:** Griebe et al. (2022) analysed 113 validity studies from the 21st century and found a mean observed r of .16, or .23 corrected. That drops GMA from 5th to 12th place. Their hypothesised cause is the shift away from manufacturing jobs toward teamwork and broader definitions of performance. This is a SIOP conference paper reported in a PR article, not itself a journal article. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- **Assessment centers:** validity was revised from .29 to .33 using managerial criterion reliability of .46 (Zhou et al. 2022), which ties ACs with work samples for 4th place. [PR] — [same](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**Variability across settings**
- The SD of ρ is large for interests (.25), integrity (.20), structured interviews (.19), personality-based EI (.17), unstructured interviews (.16) and decontextualized conscientiousness (.15). The structured interview's 80% credibility interval is .18–.66, i.e. ".42, plus or minus .24". [PR] — [same](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- The authors suggest a risk-averse employer can compare lower credibility bounds: empirically keyed biodata (.26) beats structured interviews (.18) on downside risk. They also recommend checking the moderator analyses in the original meta-analyses and seeking local validity evidence, citing a Bayesian approach (Newman et al. 2007) for combining the two. [PR] — [same](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**Job-specific methods beat general ones, with practical limits** [PR] — [same](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- The top predictors are "specific to individual jobs": structured interviews, job knowledge tests, work samples and empirically keyed biodata. This supports "sampling" job behaviour over measuring "signs" (general constructs), and favours custom-designed tools, with development cost and time as the trade-off.
- Work samples and job knowledge tests only suit applicants who already have job experience or training.
- Structured interviews are "not readily amenable" to high-volume screening.
- Empirically keyed biodata needs substantial development time and large validation samples.
- For quick, off-the-shelf use, the authors say cognitive ability, personality, integrity and EI measures "merit consideration".
- Cognitive ability remains "the best available predictor" for jobs with lengthy, expensive training, and is a strong predictor of learning. The ability–training relationship has not yet been re-estimated with the new correction method. The authors also note the distinction between typical and maximum performance.

**Personality wording and interest measures**
- SIOP's newsletter summary [VP-academic summarizing PR]: contextualized ("at work") personality items are so much more valid that they are "essentially a different type of assessment". Interests rose from .10 to .24 when defined as person–job fit. The summary suggests structured interviews could become the "focal predictor". — [SIOP TIP (HumRRO authors)](https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance)

**Schmidt & Hunter values that Sackett did not re-estimate** [PR] (pre-2022 correction method) — [S&H 1998, copy of article](https://raw-files.adaface.com/adaface-lp/The_Validity_and_Utility_of_Selection_Methods_in_P.pdf) (doi:[10.1037/0033-2909.124.2.262](https://doi.org/10.1037/0033-2909.124.2.262))
- Reference checks .26; years of education .10; job tryout .44; peer ratings .49; training-and-experience (T&E) behavioral consistency method .45; T&E point method .11; interests .10; graphology .02; age −.01.
- GMA validity by job complexity: .58 professional-managerial, .56 high-complexity technical, .51 medium complexity (62% of jobs), .40 semi-skilled, .23 unskilled.
- On cost, S&H describe GMA as having "the highest validity and lowest application cost" among procedures usable for all jobs. Work samples are "slightly more valid but are much more costly" and only suit trained applicants. Structured interviews are "more costly". Assessment centers and job tryouts are "much more expensive and have less validity". Only 89 structured-interview validity studies existed then, against thousands for GMA.

**Other revisions of the classic figures**
- **Work samples:** Roth, Bobko & McFarland (2005) found a mean observed r of .26, or .33 corrected, about one-third below the earlier .54. Work samples correlated .32 with GMA. [PR] — [doi:10.1111/j.1744-6570.2005.00714.x](https://doi.org/10.1111/j.1744-6570.2005.00714.x)
- **Prehire experience:** Van Iddekinge et al. (2019) found corrected r = .06 for job performance (k = 44, n = 11,785), .11 for training and .00 for turnover. Task- or job-relevant experience was also weak (.07), with somewhat higher prediction early in tenure. The authors "caution organizations from selecting employees based on such measures". [PR] — [doi:10.1111/peps.12335](https://doi.org/10.1111/peps.12335)
- **GMA re-analysis:** Salgado & Moscoso (2019) analysed 467 GATB reports (630 samples). GMA predicted consistently, at "slightly smaller" validities than Hunter & Hunter (1984), with job complexity as a moderator. [PR] — [doi:10.3389/fpsyg.2019.02227](https://doi.org/10.3389/fpsyg.2019.02227)

**The 2023 debate**
- **Critique:** Oh, Le & Roth (2023, JAP) argue that a correlation of .90 between the predictor and the original selection basis is plausible, that selection ratios ≤ .30 are not extreme, and that Sackett et al. "substantially underestimate the severity of RR" in concurrent studies. They conclude the recommendation "should be reconsidered". [PR] — [doi:10.1037/apl0001078](https://doi.org/10.1037/apl0001078)
- **Response:** Sackett et al. accept that restriction can matter in concurrent studies. In their own framing, it matters mainly when the predictor correlates above .70 with the original selection composite and the selection ratio was ≤ .10, which they think implausible as the typical case in existing meta-analyses. They write: "We have yet to hear a serious challenge to the central message." [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- **Formal reply:** a reply to Oh et al. ("Correcting for range restriction in meta-analysis: A reply to Oh et al.") was listed as in press at JAP. [PR] — [reference list of Sackett et al.'s IOP reply to commentaries](https://cambridge.org/core/services/aop-cambridge-core/content/view/10F2E5C741C6A5D6004D320FBA3410F1/S1754942623000470a.pdf/a-reply-to-commentaries-on-revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- **IOP 16(3) commentaries (2023):** Cucina & Hayes, "Rumors of general mental ability's demise are the next red herring"; Kulikowski, "It takes more than meta-analysis to kill cognitive ability"; Ones & Viswesvaran, "A response to speculations about concurrent validities in selection: Implications for cognitive ability"; Oh, Mendoza & Le, "To correct or not to correct for range restriction"; Murphy, "It is time to end the horse race"; Highhouse & Brooks, on "more sensible benchmarks"; Huffcutt & Murphy, "Structured interviews: moving beyond mean validity". [PR] — [same reference list](https://cambridge.org/core/services/aop-cambridge-core/content/view/10F2E5C741C6A5D6004D320FBA3410F1/S1754942623000470a.pdf/a-reply-to-commentaries-on-revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- **Practitioner reaction:** per Sackett et al., practitioners felt relief because the revised values "correspond more closely to what they see" in local validation. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**What drives structured-interview variability**
- Huffcutt & Murphy (2023) note there are up to 18 structuring elements, of which interviews use six on average. Differences in which elements are used are likely sources of validity variance: behaviorally anchored scales vs generic Likert scales, rating each answer vs rating at the end, and probing rules. They add: "In jobs where oral communication ability is a core competency (e.g., professional sales …) oratory ability becomes a legitimate aspect of the selection process." [PR commentary] — [IOP open-access PDF](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/7CB1F7C86CB0D15328B3F07AD5F964E2/S1754942623000421a.pdf/structured-interviews-moving-beyond-mean-validity.pdf)

**Newer methods**
- Gamified assessments, asynchronous video interviews (AVI) and NLP scoring still lack an accumulated body of validity evidence. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- Hickman et al. (2022): AVI personality scores trained on interviewer reports showed "mixed" reliability. Those trained on self-reports showed "little evidence of reliability or validity". [PR] — [doi:10.1037/apl0000695](https://doi.org/10.1037/apl0000695)

### Inferences
- A sales leader should quote Sackett ρ values together with their lower credibility bounds. S&H's .51 for GMA and .54 for work samples are no longer current. Even good single tools correlate only about .2–.4 with performance, i.e. roughly 4–18% of variance. This argues for combining several methods and expecting misses.
- Replacing unstructured with structured interviews (.19 → .42) is the largest single gain within a hiring manager's control. Structured interviews beat unstructured ones under both the old and the new correction methods.
- The GMA dispute changes GMA's rank, not the top-tier status of job-specific methods.
- Reference checks (.26) and education (.10) still carry pre-2022 corrections. Under Sackett's method they would probably come out lower; this is an inference, not an estimate.
- Implementation quality matters a lot: the SD for structured interviews is .19. A sloppy "structured" interview will not deliver .42.

### Gaps
- My searches found no 2025–2026 meta-analysis that revises the Sackett table. Wingate & Bourdage (2024, IJSA) on interview constructs turned up but was not read.
- I could not open the full Sackett et al. (2022) JAP text, the published version of Sackett et al.'s JAP reply to Oh et al., or the individual IOP commentaries, apart from Huffcutt & Murphy. The arguments in those commentaries are known only by title.
- Sackett's table gives no sales-specific validities or job-type moderator results.

---

## Q2. What predicts salesperson performance? (Relevance to B2B AEs and SDRs)

### Takeaway
Across the three broad sales meta-analyses, the strongest predictors are learnable, job-specific factors: **selling-related knowledge (~.28), adaptive selling (~.27) and role clarity (role ambiguity ~−.25)**, plus **achievement striving (r = .41 with objective sales)** and potency/assertiveness (~.26). Broad personality traits and general sociability predict little, and gregariousness can even hurt. **Cognitive ability predicts manager ratings (.40) far better than objective sales (.04)**, so the criterion an organisation uses changes the answer. Peer-reviewed support exists for coachability (in a B2B sample), learning orientation and EI (in B2C samples). Grit adds little beyond conscientiousness.

### Cited Findings

**Broad sales meta-analyses**
- **Churchill, Ford, Hartley & Walker (1985), JMR** [PR]. Covers 116 articles and 1,653 associations from 1918–1982 (criteria and settings mixed).
  - Ranked by average association size: (1) role variables, (2) skill, (3) motivation, (4) personal factors, (5) aptitude, (6) organizational/environmental.
  - Ranked by "real variation" across studies: personal factors, skill, role variables, aptitude, motivation, org/environmental.
  - Results were broken out by customer type, product type and dependent measure. Product type moderated the relationships. — [Scilit abstract](https://scilit.com/publications/6f24c274afe9a38fd1dd39a58f7ed977) (doi:10.1177/002224378502200201)
  - **Conflict:** Verbeke et al. restate Churchill's order as role perceptions, skill, aptitude, motivation, personal, org, which differs from Churchill's own abstract. Verbeke et al. also say Churchill's categories "explain marginal variance" and that enduring personal characteristics "were not the most important predictors." — [Verbeke et al. 2011 PDF](https://core.ac.uk/download/18520956.pdf)
- **Vinchur, Schippmann, Switzer & Roth (1998), JAP** [PR], abstract-level. Settings mixed; B2B/B2C not specified in the abstract. — [doi:10.1037/0021-9010.83.4.586](https://doi.org/10.1037/0021-9010.83.4.586)

| Predictor | Manager ratings | Objective sales |
|---|---|---|
| Biodata | .52 | not in abstract |
| Sales-ability inventories | .45 | not in abstract |
| Potency (extraversion facet) | .28 | .26 |
| Achievement (conscientiousness facet) | .25 | **.41** |
| General cognitive ability | **.40** | **.04** |
| Age | .26 | −.06 |
| Interests | "promising" (few studies) | |

- **Verbeke, Dietz & Verwaal (2011), JAMS** [PR]. Covers the 1982–2008 literature. Figures are reliability-adjusted, sample-weighted r. — [open-access PDF](https://core.ac.uk/download/18520956.pdf) (doi:[10.1007/s11747-010-0211-8](https://doi.org/10.1007/s11747-010-0211-8))
  - Significant: selling-related knowledge **.28** (k = 122, N = 29,910); adaptiveness **.27** (k = 71, N = 14,547); role ambiguity **−.25** (k = 113, N = 27,832); cognitive aptitude **.23** (only k = 12, N = 1,928); work engagement .23 (k = 110, N = 25,238; the bivariate CI includes 0, but it was significant in the multivariate model).
  - Not significant: dispositional (broad) traits .06 (k = 125); goal orientation .21; interpersonal skills .24; biographical factors .12.
  - The multivariate model explains R² = .32.
  - The authors speculate that salespeople now act as "knowledge brokers"; this is their interpretation.

**Moderators: B2B vs B2C, and output-based measures** [PR] — [Verbeke et al. 2011](https://core.ac.uk/download/18520956.pdf)
- When selling to consumers, cognitive choice (β = .31) and the internal environment (β = .28) matter more.
- When selling to business customers, role ambiguity is a stronger (negative) predictor (β = −.27), because "role sets are often larger, sales cycles are longer … decision-making processes are not always transparent".
- Output-based performance measures strengthen the associations for role ambiguity (β = .24), dispositional traits (.20), adaptiveness (.23) and cognitive choice (.21).
- For relationship-quality outcomes, interpersonal skills (.15) and goal orientation (.23) matter more. Dispositional traits matter more for transactional outcomes (β = −.37 for relationship vs traditional outcomes).

**The criterion matters: objective sales vs manager ratings**
- In Verbeke et al. [PR] — [PDF](https://core.ac.uk/download/18520956.pdf):
  - Self-reported performance inflates dispositional-trait effects (β = .21).
  - Objective data strengthens goal orientation's effect (β = .47) and weakens that of the external environment (β = −.61) and supervisory leadership (β = −.19), relative to managerial reports.
  - The authors cite Rich et al. (1999): "a vast majority of the variants in managerial reports on sales performance are explained by factors other than objective sales productivity". They also note that objective and subjective measures are "non-exchangeable" (Bommer et al. 1995; Ng et al. 2005).
- A 2022 JPSSM study finds that sales research usually uses *either* objective or subjective measures, while practice uses diverse measures. It proposes adding a "competency" dimension (survey of 207 salespeople plus 39 sales-leader interviews). [PR] — [doi:10.1080/08853134.2022.2044344](https://doi.org/10.1080/08853134.2022.2044344)

**Personality facets** (each with criterion and setting)
- **Warr, Bartram & Martin (2005):** three samples of "proactive, commission-earning" salespeople. Objective sales were a function of achievement orientation, potency and low agreeableness. *Criterion: objective sales. Setting: not stated in abstract.* [PR] — [doi:10.1111/j.0965-075x.2005.00302.x](https://doi.org/10.1111/j.0965-075x.2005.00302.x)
- **Barrick, Stewart & Piotrowski (2002):** N = 164 sales reps. Status striving and accomplishment striving mediate the effects of extraversion and conscientiousness on performance; agreeableness was unrelated. *Criterion: ratings. Setting: not stated.* [PR] — [doi:10.1037/0021-9010.87.1.43](https://doi.org/10.1037/0021-9010.87.1.43)
- **Thoresen et al. (2004):** pharmaceutical sales reps. In the maintenance-stage sample, conscientiousness and extraversion predicted total sales, and conscientiousness predicted sales growth. In the transitional (new-job) sample, agreeableness and openness predicted. *Criterion: objective sales. Setting: pharma reps selling to physicians.* [PR] — [doi:10.1037/0021-9010.89.5.835](https://doi.org/10.1037/0021-9010.89.5.835)
- **Stewart (1996):** N = 152 reps. Extraversion predicted only the performance dimension that was explicitly rewarded (new sales vs customer retention). Conscientiousness predicted new sales. *Criterion: new sales and retention. Setting: not stated.* [PR] — [doi:10.1037/0021-9010.81.6.619](https://doi.org/10.1037/0021-9010.81.6.619)
- **Sitser, van der Linden & Born (2013):** N = 405 sales employees, international, six criteria. Narrow traits added prediction beyond the Big Five. Social boldness was *negatively* related to rated performance and to sales results. *Criteria: rated and objective. Setting: mixed.* [PR] — [doi:10.1080/08959285.2013.765877](https://doi.org/10.1080/08959285.2013.765877)
- **Grant (2013):** 340 outbound call-center reps. Extraversion had an inverted-U relationship with revenue ("ambivert advantage"). *Criterion: objective revenue. Setting: outbound phone sales (SDR-like).* [PR] — [doi:10.1177/0956797612463706](https://doi.org/10.1177/0956797612463706)
- **South African telemarketing census (2015):** conscientiousness was the only Big Five trait related to sales performance. *Criterion: sales performance. Setting: telesales.* [PR] — [doi:10.4102/sajbm.v46i1.81](https://doi.org/10.4102/sajbm.v46i1.81)
- **Cross-job meta-analysis:** extraversion overall .11, contextualized .21; conscientiousness overall .21, contextualized .25. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**Cognitive ability in sales**
- Vinchur: .40 with ratings but .04 with objective sales [PR]. — [doi](https://doi.org/10.1037/0021-9010.83.4.586)
- Verbeke: cognitive aptitude .23, but based on only 12 effects [PR]. — [PDF](https://core.ac.uk/download/18520956.pdf)
- Kidwell et al.: EI helps performance more at higher cognitive ability [PR]. — [doi](https://doi.org/10.1509/jm.75.1.78)

**Emotional intelligence**
- **Kidwell et al. (2011, Journal of Marketing):** three field studies. EI predicted the performance of real-estate and insurance agents beyond domain-general EI, self-report EI and cognitive ability. High-EI agents generated more revenue and retained more customers. *Criterion: objective revenue and retention. Setting: **B2C**.* [PR] — [doi:10.1509/jm.75.1.78](https://doi.org/10.1509/jm.75.1.78)
- **Joseph & Newman (2010):** ability-EI relationships with performance are "inconsistent": positive in high emotional-labor jobs, negative in low ones. [PR] — [doi:10.1037/a0017286](https://doi.org/10.1037/a0017286)
- **Cross-job values:** personality-based EI .30 (SD .17); ability-based EI .22. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**Grit**
- **Credé, Tynan & Harms (2017):** 584 effect sizes, 88 samples, 66,807 people. Grit is "only moderately correlated with performance and retention" and "very strongly correlated with conscientiousness". Its higher-order structure is not confirmed. The perseverance facet is the more useful part. [PR] — [doi:10.1037/pspp0000102](https://doi.org/10.1037/pspp0000102)
- **Eskreis-Winkler et al. (2014):** grittier "workplace sales" employees were more likely to keep their jobs. *Criterion: retention, not sales.* [PR] — [doi:10.3389/fpsyg.2014.00036](https://doi.org/10.3389/fpsyg.2014.00036)

**Learning / goal orientation**
- **VandeWalle et al. (1999):** longitudinal field study of salespeople. Learning goal orientation was positively related to sales performance, fully mediated by goal setting, effort and planning. Performance goal orientation was unrelated. The authors advise selecting for learning orientation. [PR] — [doi:10.1037/0021-9010.84.2.249](https://doi.org/10.1037/0021-9010.84.2.249)
- **Sujan, Weitz & Kumar (1994):** learning orientation drives "working smart" and hard, while performance orientation drives only hard work. Orientations are alterable through supervisory feedback. [PR] — [doi:10.1177/002224299405800303](https://doi.org/10.1177/002224299405800303)
- **Payne et al. (2007):** trait goal orientation predicted job performance beyond cognitive ability and personality (cross-job meta-analysis). [PR] — [doi:10.1037/0021-9010.92.1.128](https://doi.org/10.1037/0021-9010.92.1.128)

**Curiosity**
- **Mussel (2013):** N = 320, concurrent design. Curiosity r = .34 with job performance, with incremental validity over 12 cognitive and non-cognitive predictors. *Not a sales sample.* [PR] — [doi:10.1002/job.1809](https://doi.org/10.1002/job.1809)

**Coachability**
- **Shannahan, Bush & Shannahan (2013, JAMS):** adapted an athletic coachability measure for **B2B** salespeople. Performance was highest when reps were "highly coachable, highly competitive, and under transformational leadership". Coachability fully mediated the leadership→performance link and partially mediated the competitiveness→performance link. *Criterion: not specified in the abstract.* [PR] — [Springer abstract](https://link.springer.com/article/10.1007/s11747-012-0302-9)

**Adaptive selling, customer orientation, knowledge**
- **Franke & Park (2006):** 155 samples, more than 31,000 salespeople. Adaptive selling behavior raised self-rated, manager-rated **and objective** performance. Customer orientation raised only self-rated performance. Selling experience increased performance. [PR] — [doi:10.1509/jmkr.43.4.693](https://doi.org/10.1509/jmkr.43.4.693)
- **Zablah et al. (2012):** customer orientation works through stress and engagement, and its influence weakens as the need for persuasion increases. [PR] — [doi:10.1509/jm.10.0231](https://doi.org/10.1509/jm.10.0231)

**Prior performance and portability**
- **Sturman, Cheramie & Cashen (2005):** test–retest reliability of performance ranged from .83 (subjective measures, low-complexity jobs) to .50 (objective measures, high-complexity jobs). One-year stability ranged from .85 to .67, and correlations fall as the time gap grows. [PR] — [doi:10.1037/0021-9010.90.2.269](https://doi.org/10.1037/0021-9010.90.2.269)
- **Groysberg, Lee & Nanda (2008):** star securities analysts who switched firms saw performance decline for at least five years. The decline was worst when moving to weaker firms or moving solo, and absent when moving to better firms or with their team. These are equity analysts, a knowledge-worker analog for star AEs. [PR] — [doi:10.1287/mnsc.1070.0809](https://doi.org/10.1287/mnsc.1070.0809)

### Inferences
- **The success metric decides which predictors matter.** For objective outcomes such as quota attainment, pipeline sourced or revenue, the best-supported traits are achievement striving, potency/assertive persistence and conscientiousness. Cognitive ability tracks manager impressions more than bookings. Decide the success criterion (e.g., ramp-adjusted attainment at 6–12 months) before choosing tools.
- **AEs:** B2B complexity (buying committees, long cycles) makes role-ambiguity tolerance, adaptive selling and selling knowledge more important. These are best measured with realistic work samples (discovery call, deal strategy) and past-behavior interview questions about real deals, rather than with trait inventories.
- **SDRs:** outbound phone and telesales studies point to conscientiousness, a moderate rather than very high extraversion (ambiverts), and the specific dimension that is rewarded (new-meeting generation). SDRs are often inexperienced, so learning orientation and coachability are relevant, and both have peer-reviewed support.
- **Treat "prior President's Club" as moderate evidence.** Objective performance in complex jobs is only moderately stable (≈.50 test–retest), and performance is partly firm-specific (Groysberg). Verify the context of a candidate's past numbers (territory, deal size, segment, inbound vs outbound, team support) before giving them weight.
- **Hiring for the "outgoing extravert" stereotype is popular but unsupported.** Overall extraversion is .11, social boldness is negative and ambiverts outperform. Assess drive and assertiveness instead.
- **Grit adds little over conscientiousness.** "Grit" scales are popular but largely redundant, and should not be a separate gate.

### Gaps
- I found no meta-analysis or large peer-reviewed study specific to B2B SaaS AEs or SDRs, or to "inside sales" selection.
- I could not retrieve Churchill et al.'s (1985) effect sizes, Vinchur's full table (e.g., biodata against objective sales, overall conscientiousness), Rich et al.'s (1999) correlation, or the criterion type in Shannahan et al.'s (2013) study.
- I found no peer-reviewed validity study of prior quota attainment as a selection predictor, and no Indian-sample sales selection validity study.
- The replication status of Grant's (2013) ambivert finding was not checked.

---

## Q3. Practitioner data: what exists, and how credible is it compared with peer-reviewed work?

### Takeaway
Practitioner sources can generate hypotheses but cannot justify a selection method on their own:
- Roberge's HubSpot regression: single company, unpublished, no coefficients.
- OMG's "92% in the top half": self-reported by the vendor, on hired candidates only, against a 50% base rate.
- Steve Martin's survey of top salespeople: descriptive percentages with no validity coefficients.
- Gong's call analytics: on-the-job correlations from a vendor, not hiring predictors.

Several practitioner claims do line up with peer-reviewed findings: coachability, curiosity, achievement striving, low gregariousness and the value of listening. Use the peer-reviewed versions to justify methods.

### Cited Findings

**Mark Roberge / HubSpot** [VP]. Source: a case study summarizing Roberge's book *The Sales Acceleration Formula* — [Commoncog case](https://commoncog.com/c/cases/how-mark-roberge-built-hubspots-sales-engine/)
- **The regression:** early hires were scored on 12 criteria. After enough hires, a regression narrowed these to five: **coachability, curiosity, prior success, intelligence, work ethic**.
- **Coachability** was tested through a role-play, then a self-assessment, then one piece of coaching, then an immediate redo. Per the case, "in over a thousand interviews, maybe five people crushed the second attempt".
- **Intelligence** was tested by sending training materials after the first screen and checking how well the candidate applied them in the next role-play.
- **Prior success** meant top-10% rankings or, for non-sellers, outstanding achievement elsewhere.
- **Work ethic** was judged from responsiveness, plus references asked to rank the candidate's traits.
- **Credentials as proxies:** school and major were used as proxies for intelligence and prior success.
- No sample size, coefficients or criterion definition are published in this source.

**Objective Management Group (OMG)** [VP, vendor claim]
- A 2007 post by OMG's founder says: "a year after salespeople have been assessed, 92% of those we recommended who were also hired were performing in the top half of their sales organizations." — [Kurlan & Associates blog (© OMG)](https://www.kurlanassociates.com/understanding-the-sales-force/2007/Can-Sales-Assessments-Actually-Predict-On-the-Job-Success/)
- OMG's current page describes "21 sales-specific competencies" grouped as "Will to Sell, Sales DNA, and Tactical Selling", Recommended/Not Recommended outputs, and "30+ years of sales performance data". It publishes no validity coefficients. — [OMG page](https://www.objectivemanagement.com/predictive-validity/)

**Steve W. Martin, HBR blog (2011)** [VP]. Personality tests given to 1,000 top B2B salespeople. — [Management (NZ) summary of HBR blog](https://management.co.nz/archive/seven-personality-traits-top-salespeople)
- 91% of top sellers scored medium to high on modesty.
- 85% were high in conscientiousness.
- 84% were very high in achievement orientation.
- 82% had extremely high curiosity.
- Top performers averaged 30% *lower* gregariousness than below-average performers.
- Fewer than 10% showed high discouragement, and fewer than 5% high self-consciousness.

**Gong Labs (updated 2025)** [VP, vendor data] — [Gong blog](https://www.gong.io/blog/talk-to-listen-conversion-ratio/)
- 326K sales calls of at least 10 minutes. The average rep talks 60% of the time.
- Reps talked 57% of the time on closed-won deals vs 62% on lost deals.
- High performers keep a consistent talk ratio. Low performers swing from 54% (won) to 64% (lost).
- Won deals averaged 15–16 questions per call vs about 20 on lost deals.
- Won deals showed more back-and-forth and shorter seller monologues.
- The original 2016 "golden ratio" was 43% talking to 57% listening.

**Google (Laszlo Bock, *Work Rules!*)** [VP, internal company data] — [WEF / Knowledge@Wharton](https://www.weforum.org/stories/2016/03/googles-sharing-its-hr-secrets-can-you-make-them-work-in-your-organization/)
- A Google analyst found that "four interviews were sufficient to predict with 86% confidence whether or not the company should hire someone".
- After the "Rule of Four", time-to-hire fell from "something like six months to 45 days".
- Grades were "a little predictive for your first couple of years" and then did not matter.

**Peer-reviewed analogs for the practitioner traits**
- Coachability: [Shannahan et al. 2013](https://link.springer.com/article/10.1007/s11747-012-0302-9) [PR].
- Curiosity: [Mussel 2013](https://doi.org/10.1002/job.1809) [PR].
- Achievement striving: [Vinchur et al. 1998](https://doi.org/10.1037/0021-9010.83.4.586) [PR].
- Low social boldness / gregariousness: [Sitser et al. 2013](https://doi.org/10.1080/08959285.2013.765877) [PR].
- Listening: the salesperson active-empathetic-listening scale distinguishes effective from ineffective listeners as customers see them — [Drollinger et al. 2006](https://doi.org/10.1002/mar.20105) [PR].
- Intelligence and education: education ~.10 ([S&H 1998](https://raw-files.adaface.com/adaface-lp/The_Validity_and_Utility_of_Selection_Methods_in_P.pdf) [PR]); GMA vs objective sales .04 ([Vinchur](https://doi.org/10.1037/0021-9010.83.4.586) [PR]).

### Inferences
- **Roberge's regression** is the most useful practitioner source because the method is transparent and its traits match PR findings. Its limits are serious, though: one company, an unknown n, a criterion and model that are not published, likely overfitting from starting with 12 criteria, and restriction to people who were hired. His *measurement methods* are better supported than the regression itself. The role-play, coach, redo exercise is a work sample of coachability, and testing whether candidates absorbed pre-sent material is a learning-ability work sample. **Using school prestige as an intelligence proxy conflicts with the evidence** (education ~.10) and risks adverse impact.
- **OMG's 92% claim is not a validity coefficient.** It covers only candidates who were both recommended and hired. It reports no false negatives, no comparison with candidates who were not recommended (that figure was not verified from a primary source), and "top half" has a 50% base rate by definition. No independent peer-reviewed validation was found. A vendor-specific review belongs to the assessment-vendor researcher.
- **Gong's data** describe on-the-job behaviours that correlate with deal outcomes. They are not pre-hire predictors and may be confounded (e.g., deal stage). They are still useful for *designing rubrics* for discovery-call role-plays: listening, interactivity, consistency, focused questions. This is an inference.
- **Google's 86% figure** most plausibly measures agreement with the final hire/no-hire decision, not job performance. That is an inference: Bock's book is not peer-reviewed and the criterion is not documented here. It is consistent with PR findings that a few aggregated independent judgments capture most of the reliability gain (see Q4).

### Gaps
- The book chapters themselves (Roberge's *Sales Acceleration Formula*, Kahneman et al.'s *Noise*, Bohnet's *What Works*) were not read. Roberge's account came via a case summary. The original HBR text of Martin's 2011 blog was not reachable at its old URL.
- I found no independent industry dataset (non-vendor, non-peer-reviewed) on predictors of AE or SDR performance.
- I found no published validation of OMG's claims.

---

## Q4. Bias and noise in interviews, and how to reduce them (including adverse impact)

### Takeaway
Unstructured interviews are both **biased** (similarity, first impressions, confirmation, halo) and **noisy** (low inter-rater reliability). They can make predictions *worse* than using the available data alone, while raising the interviewer's confidence. The fix is well established:
- job-analysis-based questions, asked the same way to every candidate;
- fully anchored rating scales, applied to each answer straight after it is given;
- several independent raters who do not talk until scores are in;
- mechanical (formula-based) combination of scores;
- delaying the overall judgment until all the separate assessments are complete (Kahneman's mediating assessments protocol, MAP).

Highly structured interviews show near-zero demographic similarity effects and much smaller subgroup differences (d ≈ .23) than cognitive tests (d ≈ .79) or work samples (≈ .67).

### Cited Findings

**Unstructured-interview pitfalls**
- **Dilution and sensemaking** (Dana, Dawes & Peterson 2013). With an interview, GPA predictions correlated r = .31 with outcomes. Prior GPA alone correlated .65. Interviewers formed confident impressions even when the candidate's answers were secretly *random*. 57% of participants preferred a random interview to none. Their recommendation: do not use unstructured interviews. *Setting: student GPA prediction.* [PR] — [JDM full text](http://journal.sjdm.org/12/121130a/jdm121130a.pdf)
- **Confirmation bias.** Without structure, interviewers "may not ask questions intended to disconfirm these impressions". [PR] — [Dana et al. 2013](http://journal.sjdm.org/12/121130a/jdm121130a.pdf)
- **Overconfidence** (Kausel, Culbertson & Madrid 2016). Hiring decision-makers given unstructured-interview information were more overconfident than those given test scores only, and overconfidence cost money in a betting study. Unstructured interviews "can actually hurt" decisions. [PR] — [Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.obhdp.2016.07.005?fields=title,year,venue,abstract) (doi:10.1016/j.obhdp.2016.07.005)
- **Holistic vs mechanical combination** (Kuncel et al. 2013, meta-analysis). Validity was consistently lost when data were combined holistically, "even by experts". For job performance, mechanical combination improved prediction by "more than 50%". [PR] — [doi:10.1037/a0034156](https://doi.org/10.1037/a0034156)
- **Overriding test recommendations** (Hoffman, Kahn & Li, QJE). Across 15 firms hiring low-skill service workers, managers who hired against test recommendations got worse average hires. They overrule because they are "biased or mistaken", not mainly because they have better private information. [PR] — [doi:10.1093/qje/qjx042](https://doi.org/10.1093/qje/qjx042)
- **Why managers persist** (Highhouse 2008). Two implicit beliefs: that near-perfect prediction is possible, and that experience improves intuition. Together they produce "stubborn reliance" on intuition. [PR] — [doi:10.1111/j.1754-9434.2008.00058.x](https://doi.org/10.1111/j.1754-9434.2008.00058.x)
- **First impressions** (Barrick, Swider & Stewart 2010). Impressions formed during rapport-building predicted internship offers (r = .22) and end-of-interview ratings (r = .42). They also carried some valid competence information (ΔR² = .05, including for a separate interviewer). [PR] — [doi:10.1037/a0019918](https://doi.org/10.1037/a0019918)
- **Decision speed** (Frieder et al., 166 interviewers, 691 applicants):
  - Rapport-building and interviewer experience led to *quicker* decisions.
  - Consistent questioning slowed decisions.
  - Decision time fell after about four applicants in a row (cognitive load).
  [PR] — [doi:10.1111/joop.12118](https://doi.org/10.1111/joop.12118)
- **Similarity / affinity** (Rivera 2012; 120 employer interviews plus observation at elite professional-service firms). Employers sought candidates "culturally similar to themselves" (leisure, experiences, self-presentation), and this "often outweighed concerns about absolute productivity". [PR] — [doi:10.1177/0003122412463213](https://doi.org/10.1177/0003122412463213)
- **Mental-model failures** described by Kahneman, Lovallo & Sibony: "excessive coherence", "quick and sticky" impressions and biased weighting. Halo, e.g. an impressive demo inflating ratings of the team, is minimized by independent assessments. Noise audits show evaluations "often differ by 50% or more" between supposedly interchangeable professionals. [VP-academic] — [MIT Sloan Management Review 2019](https://sloanreview.mit.edu/article/a-structured-approach-to-strategic-decisions/)
- **Manager perception vs evidence** (Bohnet 2016). Unstructured interviews "consistently receive the highest ratings for perceived effectiveness from hiring managers" but are among the "worst predictors" of performance. [VP-academic] — [HBR 2016](https://hbr.org/2016/04/how-to-take-the-bias-out-of-interviews)

**Noise: reliability evidence**
- **Conway, Jako & Goodman (1995):** 111 inter-rater reliability coefficients. Reliability rises with standardized questions, standardized evaluation and interviewer training. Multiple ratings helped only when "combined mechanically". The upper limit of validity is .67 for highly structured interviews vs .34 for unstructured. [PR] — [doi:10.1037/0021-9010.80.5.565](https://doi.org/10.1037/0021-9010.80.5.565)
- **Huffcutt, Culbertson & Weyhrauch (2013):** 125 coefficients, N = 32,428. Inter-rater reliability is .74 for panel interviews vs .44 for separate interviews by different interviewers once all error sources are counted. Reliability was "lower than expected" for highly structured interviews conducted separately. [PR] — [doi:10.1111/ijsa.12036](https://doi.org/10.1111/ijsa.12036)
- **Schmidt & Zimmerman (2004):** "averaging across 3 to 4 independent unstructured interviews provides the same level of validity … as a structured interview administered by a single interviewer." [PR] — [doi:10.1037/0021-9010.89.3.553](https://doi.org/10.1037/0021-9010.89.3.553)
- **Google's "Rule of Four":** four interviews predicted the hire decision with 86% confidence. [VP] — [WEF](https://www.weforum.org/stories/2016/03/googles-sharing-its-hr-secrets-can-you-make-them-work-in-your-organization/)

**Components of structure (Campion, Palmer & Campion 1997; Levashina, Hartwell, Morgeson & Campion 2014)**
- **The 15 components** [PR] — [Levashina et al. 2014 full text (Purdue copy)](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download) (doi:[10.1111/peps.12052](https://doi.org/10.1111/peps.12052)); [Campion et al. 1997 abstract](https://doi.org/10.1111/j.1744-6570.1997.tb00709.x)
  - *Content:* (1) questions based on job analysis; (2) the same questions for every applicant; (3) limited prompting and follow-up; (4) better question types; (5) a longer interview or more questions; (6) control of ancillary information; (7) no applicant questions until after the interview.
  - *Evaluation:* (8) rate each answer or use multiple scales; (9) anchored rating scales; (10) detailed notes; (11) multiple interviewers; (12) the same interviewer(s) for all applicants; (13) no discussion of applicants between interviews; (14) interviewer training; (15) statistical rather than clinical prediction.
- **Expert validation and usage:**
  - 30 subject-matter experts confirmed the content/evaluation split; "control ancillary information" was marginal.
  - Recent research interviews used about 6 components on average (M = 5.74).
  - The *least* used were no discussion between interviews (4%), no applicant questions (6%), statistical prediction (11%) and same interviewers (13%).
  - Face-to-face interviews used more components (6.50) than phone (5.50) or video (4.28). Levashina et al. propose that phone and video interviews benefit *more* from structure.
  - Newer candidate components: limiting rapport-building, interview transparency and recording interviews.
  [PR] — [Levashina et al. 2014](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download)
- **Interviewer adherence:** interviewers deviate from structure when they feel a loss of control or find it monotonous. They follow it when they see it reducing their cognitive load or when they are monitored (e.g., recorded). [PR, via third-party slide summary of Levashina et al.] — [SlideShare summary](https://fr.slideshare.net/brijenk/the-structured-employment-interviewnarrative-and-quantitative-review-of-the-research-literature)

**Anchored rating scales, question types and probing**
- **Anchored scales** (Taylor & Small 2002, 19 past-behavior interview studies): with anchored scales, observed validity was .35 and inter-rater reliability .77; without them, .26 and .73. [PR] — [Levashina et al. 2014](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download)
- **Question type** (Taylor & Small 2002 abstract): with descriptively anchored scales, past-behavior questions gave a mean validity estimate of **.63** vs **.47** for situational questions. These appear to be corrected estimates: Levashina et al. report Taylor & Small's *uncorrected* means as .31 vs .25. Reliabilities were .79/.77 with anchored scales and .73 without. [PR] — [doi:10.1348/096317902320369712](https://doi.org/10.1348/096317902320369712)
- **Who rates and how anchors are built** [PR] — [Levashina et al. 2014](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download):
  - With behaviorally anchored scales, job experts rated no better than naive raters, and the scales improved agreement and accuracy (Maurer 2002).
  - Anchored scales reduced disability bias. A five-point scale with every point anchored resisted bias better than one with only two anchors (Reilly et al. 2006).
  - Propositions 10–11 (untested): anchoring every point, and using extensive rather than brief anchors, should raise reliability and validity.
- **Situational vs past-behavior questions** [PR] — [same](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download):
  - Uncorrected validity is .25 (situational) vs .31 (past-behavior) in Taylor & Small, and .26 vs .31 in Huffcutt et al. (2004).
  - The two types tend to measure different constructs: situational questions tap job knowledge and ability; past-behavior questions tap experience and some personality.
  - Recommendation: use both (Proposition 6).
- **Probing:** use only planned, neutral probes; probe equally across applicants, with the same time limits, and only when an answer is deficient or off track. [PR] — [same](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download)

**Independent judgments and the mediating assessments protocol (MAP)** [VP-academic] — [Kahneman, Lovallo & Sibony, MIT SMR 2019](https://sloanreview.mit.edu/article/a-structured-approach-to-strategic-decisions/)
- MAP has three elements:
  - define a handful of mediating assessments in advance;
  - make "fact-based, independently made assessments" that are scored on predefined scales;
  - make the final evaluation only once all the assessments are complete, by reviewing everyone's ratings on each requirement before deciding.
- **Kahneman's 1956 Israeli Army interview:** separate scores on six attributes, simply averaged, outperformed intuitive holistic ratings. An intuitive judgment made *after* the separate ratings also added value, and the combination predicted best.
- The authors recommend percentile or relative ("slate") scales that compare a candidate against known benchmarks, and banning summary narratives until every assessment has been reviewed.
- (In *strategic* decisions they advise against fixed weights; for hiring, the PR evidence above favours mechanical combination.)

**Comparative evaluation and blind review (Bohnet)**
- **Joint vs separate evaluation** (Bohnet, van Geen & Bazerman 2016). Evaluators judging candidates jointly relied more on individual performance and less on gender stereotypes than when judging them one at a time. [PR] — [doi:10.1287/mnsc.2015.2186](https://doi.org/10.1287/mnsc.2015.2186)
- **Bohnet's HBR advice** (interview with Gardiner Morse) [VP-academic] — [HBR 2016 interview (UNC copy)](https://www.sog.unc.edu/sites/www.sog.unc.edu/files/course_materials/2.%20Reading%20for%20folder%2C%20Morse%2C%202016%2C%20Designing%20a%20Bias-Free%20Organization.pdf):
  - "Use structured interviews where every candidate gets the same questions in the same order, and score their answers in order in real time."
  - Use software that strips age, gender, education and socioeconomic background from résumés.
  - Don't show self-evaluations to managers before they decide (anchoring).
  - Avoid job-ad words such as "competitive" and "assertive", which research finds can discourage female applicants.
- **Blind auditions** (Goldin & Rouse 2000). A screen increased the probability that women advanced and were hired. However, "some of our estimates have large standard errors and there is one persistent effect in the opposite direction". [PR] — [doi:10.1257/aer.90.4.715](https://doi.org/10.1257/aer.90.4.715)
- **Anonymous résumés can backfire** (Behaghel, Crépon & Le Barbanchon 2015, France). In a randomized trial, participating firms became *less* likely to interview and hire minority candidates when résumés were anonymized. [PR] — [doi:10.1257/app.20140185](https://doi.org/10.1257/app.20140185)

**Panel diversity and demographic similarity effects**
- **Sacco et al. (2003):** 708 interviewers, 12,203 applicants, highly structured one-to-one interviews. "No evidence for similarity effects" of race or sex. [PR] — [doi:10.1037/0021-9010.88.5.852](https://doi.org/10.1037/0021-9010.88.5.852)
- **McCarthy, Van Iddekinge & Campion (2010):** nearly 20,000 applicants for a managerial job, highly structured interviews. Neither applicant gender or race nor applicant–interviewer similarity affected ratings ("findings were unequivocal"). [PR] — [doi:10.1111/j.1744-6570.2010.01172.x](https://doi.org/10.1111/j.1744-6570.2010.01172.x)
- **Panels of different sizes:** small or no race and gender similarity effects in one-to-one, two-, three- and four-person structured panels. [PR] — [Levashina et al. 2014](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download)

**Adverse impact: structured interviews vs cognitive tests and other methods**
- **Standardized Black–White differences (d)** [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf):

| Method | B–W d |
|---|---|
| Structured interview | **.23** |
| Unstructured interview | .32 |
| GMA test | **.79** |
| Work sample | .67 |
| Job knowledge test | .54 |
| Assessment center | .52 |
| Job experience | .49 |
| SJTs | .34–.39 |
| Biodata | .33 |
| Integrity test | .10 |
| Conscientiousness | −.07 |

- **Huffcutt & Roth (1998):** across 31 studies, Black and Hispanic applicants were rated about one-quarter SD lower (d ≈ .25 and .26). Group differences were smaller for high-structure interviews (.23) than low-structure (.32), and for past-behavior questions (.10) than situational ones (.20). [PR] — [doi:10.1037/0021-9010.83.2.179](https://doi.org/10.1037/0021-9010.83.2.179); figures via [Levashina et al.](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download)
- **Levashina et al. (2014) meta-analysis of structured interviews** [PR] — [Levashina et al.](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download):
  - Pre-1996 studies: d = .20 (field interviews .28).
  - Post-1996 studies: **d = −.02** (k = 10, N = 121,571); race −.01, gender −.03, disability −.14. All confidence intervals include zero.
  - A post-hoc analysis suggests the older studies more often rated candidates at the end of the interview rather than after each question.
- **Spanish structured behavioral interview studies (2016)** found no gender adverse impact. [PR] — [meta-analysis](https://doi.org/10.1016/j.ejpal.2016.03.002); [public-sector field study](https://doi.org/10.1016/j.rpto.2016.04.003)
- **Bobko & Roth (2013):** some methods' d values are larger than commonly believed; biodata and assessment centers can be much larger, and work samples can approach the d of cognitive tests. [PR] — [doi:10.1111/peps.12007](https://doi.org/10.1111/peps.12007)

**Applicant reactions**
- **Reactions to structure** [PR] — [Levashina et al. 2014](https://apps.it.purdue.edu/sites/Home/DirectoryApi/Files/42d5154c-ccc5-403e-b3ed-edd69e3f6896/Download):
  - Applicants report less positive feelings about structured interviews.
  - In one study, more structure lowered intentions to accept an offer (Chapman & Zweig 2005).
  - Giving applicants the questions in advance raised perceived fairness (Day & Carroll 2003).
  - Information about the job and organization reduced the negative effect (Kohn & Dipboye 1998).
- **Reactions across countries** (Anderson, Salgado & Hülsheger 2010). Across 38 samples from 17 countries, favorability ranked in three tiers:

| Tier | Methods |
|---|---|
| Most preferred | Work samples, interviews |
| Favorable | Résumés, cognitive tests, references, biodata, personality inventories |
| Least preferred | Honesty tests, personal contacts, graphology |

  Reactions generalized across countries. [PR] — [doi:10.1111/j.1468-2389.2010.00512.x](https://doi.org/10.1111/j.1468-2389.2010.00512.x)

### Inferences
- **An objectivity protocol supported by the evidence** (inference, assembled from the findings above):
  1. Run a job analysis and pick 4–6 competencies.
  2. Write a fixed question set mixing past-behavior and situational questions.
  3. Build 5-point scales with every point anchored.
  4. Have interviewers rate each answer immediately and take notes.
  5. Have each interviewer submit scores independently before any debrief, with no sharing of impressions or of candidates' self-ratings.
  6. Combine scores mechanically using pre-set weights, and discuss only large discrepancies or deal-breaker facts.
  7. Use 3–4 independent assessors in total.
  8. Compare finalists side by side, question by question.
  9. Keep the same trained interviewers for a role, record interviews or calls for calibration, and run periodic "noise audits" by having several raters score the same recording.
- **Limit rapport-driven first impressions.** Keep rapport-building short and unscored, and schedule fewer back-to-back interviews per interviewer per day.
- **Panel demographic diversity** is popular, but I found no evidence that it improves validity or reduces bias beyond what high structure already achieves. Similarity effects are near zero in highly structured interviews. Multiple raters do clearly improve reliability. Diversity's main documented benefit may be elsewhere, e.g. applicant attraction, but that was not researched here.
- **Blind résumé review** has mixed evidence (orchestras positive with caveats; French résumé trial negative). For sales roles, structured scoring of job-relevant work output is a more reliable debiasing lever than anonymizing CVs. This is an inference.
- **For sales, a structured interview is partly a work sample.** Oral persuasion and composure are job content (Huffcutt & Murphy), so impression management is partly job-relevant. That raises the value of anchoring scales to *specific* behaviours, so that polish does not substitute for substance.

### Gaps
- Google's current re:Work structured-interviewing guide was not reachable (both URLs tried returned 404). Google content here comes from Bock's book via the WEF article.
- The Bohnet HBR article (2016) beyond its opening paragraph was paywalled or password-protected. Her recommendations come from the HBR interview.
- The "Structuring hiring" chapter of *Noise* was not read directly. MAP is described from the 2019 MIT SMR article by two of its three authors.
- I found no Indian-context evidence on interviewer similarity effects (e.g., region, caste, language, college tier).

---

## Q5. Which combination of methods gives a startup the most incremental validity per unit of cost and time? (Including geography)

### Takeaway
Under the revised validities, the best value comes from a **job-specific core**:
- a well-built **structured interview** (ρ ≈ .42; low adverse impact);
- a realistic **work sample or role-play** (≈ .33). Separately, structured past-behavior interviews with anchored scales reached a mean validity estimate of .63 in Taylor & Small (2002);
- for AEs, a **selling-knowledge or case component** (job knowledge ≈ .40).

These should be combined **mechanically** across 3–4 independent assessors. Inexpensive add-ons:
- a contextualized conscientiousness/achievement inventory (≈ .25, d ≈ 0);
- a structured reference check (.26 in S&H's older estimate).

Cognitive testing is now optional. Under the new validities, dropping GMA from a six-predictor composite costs only about .05 of validity (.61 → .56) and substantially reduces adverse impact. It remains most useful for learning-heavy roles such as SDRs. Drop or demote years of experience, education/school prestige, unstructured "culture-fit" chats and grit scales.

### Cited Findings

**Incremental validity over GMA under the old (S&H 1998) estimates** [PR]
GMA alone = .51 (medium-complexity jobs). Source: [S&H 1998 Table 1](https://raw-files.adaface.com/adaface-lp/The_Validity_and_Utility_of_Selection_Methods_in_P.pdf) and [abstract](https://doi.org/10.1037/0033-2909.124.2.262). The gains are R − .51. Some table cells were garbled in the PDF extraction; the abstract confirms .63, .65 and .63.

| Added to GMA | Validity alone | Multiple R | Gain |
|---|---|---|---|
| Integrity test | .41 | .65 | +.14 (27%) |
| Work sample | .54 | .63 | +.12 (24%) |
| Structured interview | .51 | .63 | +.12 (24%) |
| Conscientiousness | .31 | .60 | +.09 (18%) |
| Job knowledge | .48 | .58 | +.07 (14%) |
| Reference checks | .26 | .57 | +.06 (12%) |
| Unstructured interview | .38 | .55 | +.04 (8%) |
| Job experience | .18 | .54 | +.03 (6%) |
| Assessment center | .37 | .53 | +.02 (4%) |
| Biodata | .35 | .52 | +.01 (2%) |
| Years of education | .10 | .52 | +.01 (2%) |
| Interests | .10 | .52 | +.01 (2%) |

**Composites under the new (Sackett) validities** [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- **Six-predictor composite** (GMA, biodata, conscientiousness, structured interview, integrity, SJT): validity .61 with the new values (.66 with the old).
  - Removing GMA costs .05 with the new values (.61 → .56) but .20 with the old (.66 → .46).
  - Holding the number of predictors constant, composites without GMA are "virtually identical" in mean validity to those with it.
- **Mean validity across all 1–5-predictor combinations:** .47 (new) vs .51 (old). Composites recover most of the validity lost when single-predictor estimates were revised.
- **New standardized regression weights:**

| Predictor | New weight | Old weight |
|---|---|---|
| Structured interview | .39 | .38 |
| Integrity | .28 | .16 |
| Biodata | .26 | .06 |
| GMA | .23 | .40 |
| Conscientiousness | −.04 | .09 |
| SJT | −.13 | −.09 |

**Diversity trade-off and the interview's added value**
- **Berry, Lievens, Zhang & Sackett (2024):** "excluding GMA tests generally has little to no effect on validity, but substantially decreases adverse impact". Some validity must still be given up to reach an adverse impact ratio of .80. The authors argue the trade-off debate should shift to other methods. [PR] — [doi:10.1037/apl0001203](https://doi.org/10.1037/apl0001203)
- **Cortina et al. (2000):** interviews add prediction over cognitive ability and conscientiousness "to the extent that they are structured", with highly structured interviews "contributing substantially". [PR] — [doi:10.1111/j.1744-6570.2000.tb00204.x](https://doi.org/10.1111/j.1744-6570.2000.tb00204.x)

**Combining and aggregating judgments**
- Mechanical combination improves prediction by more than 50% over holistic judgment. [PR] — [Kuncel et al. 2013](https://doi.org/10.1037/a0034156)
- Three to four independent unstructured interviews average out to the validity of one structured interview. [PR] — [Schmidt & Zimmerman 2004](https://doi.org/10.1037/0021-9010.89.3.553)
- Multiple ratings help only when combined mechanically. [PR] — [Conway et al. 1995](https://doi.org/10.1037/0021-9010.80.5.565)

**Cost, time and applicability**
- Cognitive tests are cheapest. Work samples and structured interviews are costlier, and assessment centers and job tryouts are much costlier. [PR] — [S&H 1998](https://raw-files.adaface.com/adaface-lp/The_Validity_and_Utility_of_Selection_Methods_in_P.pdf)
- Custom, job-specific tools need development investment. Empirically keyed biodata needs large validation samples. Structured interviews are hard to scale to high volume. Work samples and knowledge tests need experienced applicants. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)
- Google reports cutting time-to-hire from about 6 months to 45 days by capping interviews at four. [VP] — [WEF](https://www.weforum.org/stories/2016/03/googles-sharing-its-hr-secrets-can-you-make-them-work-in-your-organization/)
- Selection systems can be designed for maximum performance (what candidates *can* do under observation, e.g. role-plays) or typical performance (sustained effort). Organisations with strong training and coaching structures might reasonably select for maximum performance. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf)

**Geography**
- **National differences in practice:** a survey of 959 organizations in 20 countries found that uncertainty avoidance and power distance partly explain national differences in how extensively selection methods are used. [PR] — [Ryan et al. 1999](https://doi.org/10.1111/j.1744-6570.1999.tb00165.x)
- **Applicant reactions generalize** across 17 countries; work samples and interviews are most preferred. [PR] — [Anderson et al. 2010](https://doi.org/10.1111/j.1468-2389.2010.00512.x)
- **Subgroup data are US-specific.** The d values above are US Black–White differences. Berry et al.'s .80 benchmark refers to the US "adverse impact ratio" convention. [PR] — [Sackett et al. 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/A20984B138319E3D432E643978BF026D/S175494262300024Xa.pdf/revisiting-the-design-of-selection-systems-in-light-of-new-findings-regarding-the-validity-of-widely-used-predictors.pdf); [Berry et al. 2024](https://doi.org/10.1037/apl0001203)
- **Accent bias** affects Indian-accented English in US customer-facing hiring (Timming 2017; see Q6). [PR] — [doi:10.1177/0950017016630260](https://doi.org/10.1177/0950017016630260)

### Inferences
All batteries below are evidence-informed designs, not validated batteries.

**AE battery (experienced hires)**
1. **Structured screen (30 min).** Knock-out criteria only if they are job-necessary. Do not screen on years of experience or school.
2. **Structured behavioral interview** (≈ 45–60 min, 2 trained raters or 2 separate interviews). Past-behavior questions about real deals: multi-threading a buying committee, handling ambiguity and stalled deals, adapting the pitch, learning from losses. Situational questions on the startup's own buyer scenarios. Every scale point anchored.
3. **Work sample.** A discovery-call role-play with a trained "buyer" following a script, scored on an anchored rubric (listening and interactivity, need diagnosis, adaptiveness, next-step control). Include Roberge-style *coach-and-redo* to score coachability. Optionally add a short deal-strategy or mutual-action-plan presentation; this is maximum performance.
4. **Selling-knowledge or case component.** Domain and pricing questions, qualification frameworks, written forecast reasoning.
5. **Cheap add-ons.** A contextualized conscientiousness/achievement inventory, and a structured reference check that asks for a ranking against peers and verifies the context of past quota numbers.
6. **Decision.** Pre-set weights, with the largest on the interview and work sample. Independent scores are submitted before the debrief, and the debrief starts from the score profile (MAP).

**SDR battery (often entry-level, higher volume)**
1. **Short structured phone screen.**
2. **Learning work sample.** Send product and persona material, then test how well the candidate absorbed it in a cold-call role-play with coach-and-redo, plus a timed cold-email writing task scored on a rubric.
3. **Structured interview.** Past-behavior questions drawing on school, work or sports for achievement striving, persistence after rejection, coachability and curiosity.
4. **Optional brief cognitive test with low weight.** Useful because SDRs must learn fast and the role feeds AE promotion. GMA predicts learning best, but has weak links to objective sales and the highest d.
5. **Conscientiousness inventory.**

**Drop or demote:** unstructured "culture-fit" or "beer test" interviews (.19, and they can harm decisions); years of experience (.07); education or school prestige (.10); graphology and other low-validity tools; grit scales (redundant with conscientiousness); stand-alone extraversion screens; holistic "gut" overrides of scores.

**Cost/time logic.** Structured interviews and role-plays carry a one-time development cost (a job analysis, question bank and rubrics) but little marginal cost per candidate. At startup hiring volumes, that one-time cost buys the highest-validity, lowest-adverse-impact tools. Biodata keying and full assessment centers are not cost-effective at startup scale.

**Build local evidence.** Record every candidate's component scores and later relate them to ramp time and 6- and 12-month attainment. This follows Sackett et al.'s recommendation to combine meta-analytic and local evidence. Small samples make local validation noisy, so treat it as Bayesian updating rather than proof.

**Geography (inference).** The methods generalize, but subgroup-impact data do not:
- In India, monitor pass rates by gender and by language background, plus any locally relevant groups the legal researcher identifies.
- Avoid proxies such as college tier, which import socioeconomic bias.
- Make English communication an explicitly scored, job-relevant competency rather than letting it leak into every rating (see Q6).

### Gaps
- I found no quantitative cost-per-candidate or utility analyses for these methods in sales hiring.
- No study validates a specific AE or SDR battery.
- I found no Indian-context validity or adverse-impact data.
- Legal rules (US Title VII and the four-fifths convention, the UK Equality Act, Indian law) and specific vendor tools are covered by other researchers and were not researched here.

---

## Q6. Is typing speed (WPM) a valid barometer of English proficiency?

### Takeaway
**No.** No peer-reviewed study validates copy-typing WPM as a measure of second-language (English) proficiency, and the evidence points the other way:
- **Typing speed is a separate motor skill.** Writing researchers measure it with a copy task specifically to *control for* it, because it varies with age, practice, device and the letter patterns typed.
- **It barely affects L2 writing scores.** In TOEFL-iBT writing, keyboarding skill had only a "significant, but weak" effect on scores, while English proficiency "contributed substantially".
- **Composing speed is different.** Words per minute *while composing* in an L2 does rise with proficiency. But it is confounded with typing skill and says nothing about the quality or persuasiveness of the writing.

WPM misses **speaking, listening, comprehension, pragmatic/persuasive writing and telephone interaction**, which are the parts of English that drive AE and SDR work. It is also confounded with keyboard practice, device, age and disability (e.g., dyslexia, motor impairments). I found no evidence that typing tests predict sales or customer-facing performance. Job-relevant **listening/reading tests** and **performance-based spoken-communication assessments** do predict job outcomes, so use those, plus a scored writing work sample. Keep typing speed, if anyone wants it, as a separate low-weight skill check for roles that really involve high-volume typing.

### Cited Findings

**(a) Typing speed vs L2 proficiency (keystroke-logging, L2 writing and transcription-fluency research)**
- **Barkaoui (2014), Language Testing.** 97 test-takers were crossed on English proficiency (low/high) and keyboarding skill (low/high) across two TOEFL-iBT writing tasks.
  - "Overall English language proficiency and writing ability in English contributed substantially to variance in task scores, while keyboarding skill had a significant, but weak, effect", and the keyboarding effect depended on task type.
  - The design treats keyboarding and proficiency as *separate* factors.
  [PR] — [doi:10.1177/0265532213509810](https://doi.org/10.1177/0265532213509810)
- **Barkaoui (2016), Modern Language Journal.** 54 L2 writers, keystroke logging. Revision behaviour was shaped by "L2 proficiency and, to a lesser extent, task type, but not keyboarding skills". [PR] — [doi:10.1111/modl.12316](https://doi.org/10.1111/modl.12316)
- **Révész et al. (2022), Journal of Second Language Writing.** 60 Chinese users of English at CEFR B1–C1, two TOEFL independent writing tasks, keystrokes plus eye-tracking. Proficiency "was the strongest predictor of speed fluency" *while composing*. [PR] — [doi:10.1016/j.jslw.2022.100927](https://doi.org/10.1016/j.jslw.2022.100927)
- **Chenoweth & Hayes (2001), Written Communication.** English speakers learning French or German. As language experience increased, composing fluency (words written per minute) and burst length rose, and revisions fell. [PR] — [doi:10.1177/0741088301018001004](https://doi.org/10.1177/0741088301018001004)
- **Van Waes et al. (2021), Journal of Writing Research.** A standardized *copy-typing* task (N = 1,682 Dutch writers; built for 11 languages and their keyboard layouts).
  - Copying speed "non-linearly varies with age".
  - Speed differs between lexical and non-lexical material and between high- and low-frequency letter pairs (bigrams).
  - The authors "strongly recommend" including copy-task measures in keystroke studies, to separate typing fluency from writing processes.
  [PR] — [doi:10.17239/jowr-2021.13.01.04](https://doi.org/10.17239/jowr-2021.13.01.04)
- **Van Waes et al. (2019), multilingual copy task.** The task was built to measure typing *motor* skill and the effect of lexicality, and "research shows that typing fluency has an impact in the quality of text production". [PR, software paper] — [doi:10.5334/jors.234](https://doi.org/10.5334/jors.234)
- **Transcription fluency in children** (Connelly, Gee & Walsh 2007; 300 UK primary pupils). Keyboarding was slower than handwriting, and keyboarded compositions were "up to 2 years behind" handwritten ones. The study links slow transcription to weaker composition. [PR] — [doi:10.1348/000709906x116768](https://doi.org/10.1348/000709906x116768)
- **Time-aligned keystroke logging and eye-tracking** (Chukharev-Hudilainen et al. 2019). Pausing and eye-fixation behaviour differs between L1 and L2 writing. Fluency is treated as a sub-construct of proficiency, measured through pausing and reading, not raw typing speed. [PR] — [doi:10.1017/s027226311900007x](https://doi.org/10.1017/s027226311900007x)

**(b) What WPM is confounded with**
- **Keyboard practice and training** (Dhakal et al. 2018; 168,960 volunteers, 15 English sentences; 68% US, 85% native English speakers, 98.1% QWERTY).
  - Mean 51.56 WPM (SD 20.20). The top 10% exceed ~78 WPM; the bottom 10% fall below ~26.
  - Typists who took a course averaged 54.35 vs 49.00 for untrained typists (d = 0.27).
  - Speed is driven by keystroke patterns such as "rollover".
  [PR, CHI conference] — [paper PDF](https://userinterfaces.aalto.fi/136Mkeystrokes/resources/chi-18-analysis.pdf) (doi:[10.1145/3173574.3174220](https://doi.org/10.1145/3173574.3174220))
- **Typing strategy** (Feit, Weir & Oulasvirta 2016). Self-taught typists can match touch typists even using fewer fingers. Performance depends on movement strategy (consistent finger–key mapping, preparing the next keystroke, minimal hand motion). [PR, CHI] — [doi:10.1145/2858036.2858233](https://doi.org/10.1145/2858036.2858233)
- **Device** (Palin et al. 2019; 37,370 volunteers on mobile). Average 36.2 WPM with 2.3% uncorrected errors. Age and finger usage affect performance. Auto-correct use correlates *positively*, and word prediction *negatively*, with entry rate. [PR, MobileHCI] — [doi:10.1145/3338286.3340120](https://doi.org/10.1145/3338286.3340120)
- **Age** (Salthouse 1984; typists aged 19–72, 17–104 net WPM). Older typists were slower at tapping and choice reaction but *not* slower at typing, because they looked further ahead in the text. In contrast, copy speed in a general population varies non-linearly with age ([Van Waes et al. 2021](https://doi.org/10.17239/jowr-2021.13.01.04)). [PR] — [doi:10.1037/0096-3445.113.3.345](https://doi.org/10.1037/0096-3445.113.3.345)
- **Keyboard layout.** The standardized copy task had to be built separately for each language and its keyboard layout. [PR] — [Van Waes et al. 2021](https://doi.org/10.17239/jowr-2021.13.01.04)
- **Disability: dyslexia** (2025 study; 17 adults with dyslexia, 16 controls). Adults with dyslexia showed "lower fluency and higher error rates than controls, with difficulties more pronounced in typing", suggesting "reduced automatization and difficulties managing keystroke transitions". [PR] — [doi:10.1007/s11145-025-10709-w](https://doi.org/10.1007/s11145-025-10709-w)
- **Disability: motor impairments.** A study titled "Keyboard and mouse errors due to motor disabilities" (title-level only; abstract unavailable). [PR] — [doi:10.1006/ijhc.1998.0238](https://doi.org/10.1006/ijhc.1998.0238)

**(c) Do typing tests or language tests predict job performance?**
- **Clerical selection research.** Pearlman, Schmidt & Hunter (1980) concluded that 10 types of tests (e.g., perceptual speed, clerical aptitude, verbal ability) predicted job and training performance across 5 clerical job families. Whetzel et al. (2011) found post-1980 estimates "consistent with, or higher than" those values, supporting "the robustness of g as a predictor, even as jobs changed" with office computerization. Neither abstract reports a typing-test coefficient. [PR] — [Whetzel et al. 2011, IJSA](https://doi.org/10.1111/j.1468-2389.2010.00533.x)
- **Job-relevant English tests** (Chan, Schmitt, Jennings & Sheppard 1999; Journal of Business & Psychology). An audio (listening) test and a reading test built from job-relevant material, used for an entry-level manual job with mostly non-native English speakers.
  - Both "demonstrated high predictive validity" for supervisors' ratings of on-the-job English proficiency, overall job performance and promotability.
  - Each test added validity over the other.
  - *Not a sales sample.*
  [PR] — [SMU repository abstract](https://ink.library.smu.edu.sg/soss_research/217) (doi:10.1023/A:1022199310071)
- **Contact-centre agents in Manila** (Lockwood 2016; n = 31; she co-founded the assessment consultancy). Agents who scored higher on *performance* domains at recruitment (call control, explaining clearly, building rapport by listening and empathizing) performed significantly better on real service calls. A "proficiency-only assessment" (grammar and pronunciation) "had no statistically significant predictive value". She argues "a written grammar test … will not demonstrate whether they can communicate well on the phone". [VP-academic; small sample, consultant-affiliated] — [Training Industry](https://trainingindustry.com/magazine/nov-dec-2016/how-to-assess-for-success-in-offshore-english-skills/)
- **Four-skill tests** (Powers & Powers 2015; ~2,300 TOEIC takers). Domain-specific scores predicted self-assessed ability on real-life English tasks, and adding scores from *other* skills (e.g., listening added to speaking) improved prediction. *Criterion: self-assessment, not job performance; authors from the test publisher.* [PR] — [doi:10.1177/0265532214551855](https://doi.org/10.1177/0265532214551855)
- **Automated speaking tests** (Bernstein, Van Moere & Cheng 2010). Correlated r = 0.77–0.92 with live oral proficiency interviews across four languages, about as well as the interviews predict themselves on retest. [PR] — [doi:10.1177/0265532210364404](https://doi.org/10.1177/0265532210364404)
- **Speaking and listening are core sales skills.** Oral communication is "a core competency" in professional sales ([Huffcutt & Murphy 2023](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/7CB1F7C86CB0D15328B3F07AD5F964E2/S1754942623000421a.pdf/structured-interviews-moving-beyond-mean-validity.pdf) [PR commentary]). Customers can tell effective from ineffective salesperson listeners ([Drollinger et al. 2006](https://doi.org/10.1002/mar.20105) [PR]). In vendor call data, listening and interactivity separate won from lost deals ([Gong](https://www.gong.io/blog/talk-to-listen-conversion-ratio/) [VP]).
- **Accent bias risk in spoken screens:**
  - **Timming (2017):** in a US simulated telephone interview, managers "actively discriminate" against Chinese-, Mexican- and Indian-accented English, rating these applicants higher for non-customer-facing than customer-facing jobs. British-accented applicants did as well as or better than American ones. [PR] — [doi:10.1177/0950017016630260](https://doi.org/10.1177/0950017016630260)
  - **Huang, Frideger & Pearce (2013):** non-native speakers giving identical scripted answers were less likely to be recommended for middle management and less likely to win venture funding, mediated by perceived "political skill". [PR] — [doi:10.1037/a0034125](https://doi.org/10.1037/a0034125)
  - **Lockwood (2016)** reports that businesses wrongly believe "grammar accuracy and accent neutralization" produce good customer communication. [VP-academic] — [Training Industry](https://trainingindustry.com/magazine/nov-dec-2016/how-to-assess-for-success-in-offshore-english-skills/)

### Inferences
- **Verdict: WPM is not a valid proxy for English proficiency.** Copy-typing WPM mostly measures motor keyboarding skill. Familiarity with English letter patterns plausibly gives it a small language component, but no study validates it for that purpose.
- **What WPM misses entirely:** speaking (intelligibility, fluency, prosody), listening comprehension (accents, fast speech, phone audio), reading comprehension of buyer documents, pragmatic and persuasive writing (tone, structure, argument), and real-time interaction (turn-taking, handling objections). These are the parts that matter for SDR calls and AE discovery and negotiation.
- **What it adds instead:**
  - Noise from keyboard practice and typing courses, device (phone vs laptop/desktop: ~36 WPM on mobile in Palin et al. vs ~52 WPM in Dhakal et al.'s mostly laptop/desktop sample; different samples and tasks), layout and age.
  - Potential disparate impact on candidates with dyslexia or motor impairments, who may have strong spoken English and selling ability. Accommodation obligations should be checked with the legal researcher.
- **Measures that work better** (inference from the evidence above):
  1. **Spoken English:** score it inside the structured role-play or cold-call simulation using an anchored rubric for intelligibility/comprehensibility, clarity of explanation, listening/comprehension and call control. Score *comprehensibility, not nativeness or accent* (guards against the bias in Timming and Huang).
  2. **Listening comprehension:** have candidates summarize a recorded customer call or answer questions on it (job-relevant audio test, cf. Chan et al.).
  3. **Writing:** a timed, job-realistic writing sample (cold email, follow-up recap, objection reply) scored on an anchored rubric for clarity, accuracy, tone and persuasiveness. Composing fluency in such a task tracks proficiency better than copy-typing does, and the rubric captures quality.
  4. **Standardized test where needed:** a validated, CEFR-aligned four-skill or automated speaking test (cf. Bernstein et al.; Powers & Powers) as a screen or tie-breaker. Weight speaking and listening most heavily.
  5. **If typing speed genuinely matters** (e.g., high-volume chat or email SDR work): measure it separately as a job skill on the candidate's usual device, with low weight and a lenient cut-off, and offer accommodations. Never use it as a stand-in for English.

### Gaps
- I found no peer-reviewed study reporting a correlation coefficient between copy-typing WPM and a standardized L2 English proficiency score. Barkaoui (2014) crossed the two factors but the abstract gives no coefficient.
- Feng et al.'s (2019) meta-analysis of handwriting/keyboarding and writing quality ([doi:10.1007/s11145-017-9749-x](https://doi.org/10.1007/s11145-017-9749-x)) and Van Waes & Leijten (2015) on L1/L2 fluency had no accessible abstract, so their findings are unverified.
- Typing-test validity coefficients from the clerical literature were not retrieved. A thesis that may contain them timed out, and the Pearlman 1980 full text is paywalled.
- I found no peer-reviewed study of English-proficiency tests predicting *sales* performance. The closest evidence comes from manual-labour (Chan et al.) and contact-centre (Lockwood, practitioner) settings.
- I found no direct evidence on how keyboard layout affects English typing speed for Indian candidates. Most Indian English typing uses QWERTY, so this is likely a minor confound compared with device and practice (inference).
