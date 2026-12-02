# SDR/BDR Hiring in B2B SaaS: An Objective, Evidence-Backed Hiring Loop (research notes, compiled 2 Dec 2026)

Label key used on every claim: **[PR]** peer-reviewed research (read via the abstract or a professional-society summary; paywalled full texts were not read); **[IND]** independent industry data (benchmark surveys, crowdsourced pay data); **[VEN]** vendor research or data (the publisher sells a related product); **[PRAC]** practitioner opinion or experience; **[LAW]** primary legal or regulatory text. "(search summary)" means the claim comes from a search-engine summary of the page and I did not open the page itself, so it should be verified before it is quoted. Source access note: this session's network policy blocked direct fetches to most websites (for example link.springer.com and pubmed.ncbi.nlm.nih.gov), so primary pages were opened through a connected browser/scraping tool and peer-reviewed abstracts through the Europe PMC API.

## Q1. Which competencies and traits best predict SDR success, and what evidence backs each?

### Takeaway
The strongest evidence is about *methods*, not traits. After Sackett et al.'s 2022 correction, structured interviews (r ≈ .42) and work samples (r ≈ .33) are among the best predictors, cognitive ability drops to r ≈ .31, and years of prior experience barely predict performance (r ≈ .06) or retention (r ≈ .00). Among traits, the best-supported for SDR-type roles are achievement striving and conscientiousness (grit is largely the same thing), coachability (one peer-reviewed B2B field study plus HubSpot's internal regression), and moderate rather than high extraversion. Curiosity, resilience and organization are strongly endorsed by practitioners but have little SDR-specific validation. So any trait list should be treated as a hypothesis to validate locally, which is how HubSpot did it.

### Cited Findings

**Method-level evidence: how much any predictor can tell you**
- [PR] Sackett, Zhang, Berry & Lievens (2022), *Journal of Applied Psychology* 107(11):2040–2068, re-analysed decades of selection meta-analyses. They found that range-restriction corrections had inflated validities: most procedures keep their rank, but mean validity estimates fall by .10–.20, and "Structured interviews emerged as the top-ranked selection procedure." The paper also pairs each validity estimate with Black–White subgroup differences ("validity–diversity tradeoffs"). — [Europe PMC abstract](https://europepmc.org/article/MED/34968080)
- [PR, via SIOP summary] Revised mean operational validities from Sackett et al.:
  - structured interviews r = .42 (but with "a relatively high degree of spread")
  - job knowledge tests .40
  - empirically keyed biodata .38
  - work sample tests .33
  - cognitive ability .31
  - interests measured as fit to the job .24 (up from .10)
  - personality items contextualised to work ("at work") were much more valid than generic inventories.

  — [SIOP TIP article (HumRRO authors)](https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance)
- [PR] Van Iddekinge, Arnold, Frieder & Roth (2019), *Personnel Psychology* 72(4):571–598, meta-analysed pre-hire work experience. Corrected r = .06 with job performance (k = 44, n = 11,785), .11 with training performance, and .00 with turnover (k = 32) (search summary). — [UNF Digital Commons record](https://digitalcommons.unf.edu/unf_faculty_publications/785/)
  - The lead author: "We found literally zero correlation between people's pre-hire experience and whether they would stay with their future employer or leave." The study covered 80+ studies over 60 years, and the release calls downgrading job-hoppers "another common hiring mistake." — [FSU news release](https://wertheim.fsu.edu/node/3636)

**Trait-by-trait evidence**

*Coachability*
- [PR] Shannahan, Bush & Shannahan (2013), *Journal of the Academy of Marketing Science* 41:40–54, ran a two-part study that adapted an athletic coachability scale to B2B salespeople.
  - "Sales performance is highest when salespeople are highly coachable, highly competitive, and under transformational leadership."
  - Coachability fully mediated the leadership→performance link and partially mediated the trait competitiveness→performance link.
  - Only the abstract was readable, so sample sizes and effect sizes are not available here.

  — [Springer abstract page](https://link.springer.com/article/10.1007/s11747-012-0302-9)
- [PRAC, unpublished internal company data] Mark Roberge (former CRO of HubSpot) scored every candidate 1–10 on defined traits. He then ran "regression analyses" of those interview scores against "revenue booked by rep" and quota attainment.
  - HubSpot's best reps shared five characteristics: coachability, curiosity, prior success, intelligence and work ethic.
  - Coachability "was the most significant influencer of my hiring decision." He defines it as "the ability to absorb and apply coaching."

  — [Roberge, "Sales Hiring," ch. 10 of Clearbit's *Data-Driven Sales*](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [VEN/PRAC] HubSpot's blog defines coachability as "a person's willingness to receive and implement feedback at work." — [HubSpot Sales Blog (2023)](https://blog.hubspot.com/sales/how-to-interview-a-sales-rep-job-candidate-for-coachability)

*Work ethic, grit, conscientiousness and achievement*
- [PR] Credé, Tynan & Harms (2017), *Journal of Personality and Social Psychology* 113(3):492–511, a meta-analysis of 584 effect sizes from 88 samples (N = 66,807).
  - Grit's higher-order structure "is not confirmed."
  - Grit is "only moderately correlated with performance and retention" and "very strongly correlated with conscientiousness."
  - The perseverance-of-effort facet predicts better than the consistency-of-interest facet.

  — [Europe PMC abstract](https://europepmc.org/article/MED/27845531)
- [PR] Vinchur et al. (1998), *Journal of Applied Psychology* 83(4):586–597, meta-analysed predictors for salespeople. These figures come from a search summary of an abstract mirror and were not checked against the full text.
  - Achievement (a facet of conscientiousness) predicted supervisor ratings at r = .25 and objective sales at r = .41.
  - Potency (a facet of extraversion) predicted them at r = .28 and r = .26.

  — [abstract mirror](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/57961185)
- [PRAC] Roberge defines work ethic as "proactively pursuing the company mission with a high degree of energy and daily activity" and calls it "one of the most difficult characteristics to evaluate." In "a commoditized buyer context, I would bet that work ethic, rather than intelligence, is the superior predictor of success." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)

*Resilience*
- [VEN/PRAC] Skipcall's SDR interview scorecard makes "resilience to rejection" and coachability the two must-have, triple-weighted SDR competencies: "a new SDR learns the job within weeks if they can absorb the volume and apply feedback." — [Skipcall SDR interview scorecard](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [VEN/PRAC] SV Academy, which has evaluated about 25,000 SDR applicants, says the biggest lesson is "someone's ability to manage the cognitive dissonance between how difficult these jobs can be and the potential outcome of where it can take you." Trainees who drop out of its 12-week program do so "most often because they give up." — [GTMnow / Sales Hacker podcast #72 (2019)](https://gtmnow.com/breaking-down-sales-stereotypes-to-hire-better-sdrs/)

*Curiosity*
- [PRAC] Roberge defines curiosity as "the ability to understand a potential customer's context through effective questioning and listening." He tests it in the lobby greeting (does the candidate ask questions or reference research?) and in the role-play (does the candidate lead with questions or "show up and throw up"?). — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [PRAC] Trish Bertuzzi (The Bridge Group) adds "curiosity" to the list of SDR traits (search summary). — [GTMnow](https://gtmnow.com/what-qualities-make-for-a-good-sdr/)

*Communication and listening*
- [PR] Grant (2013), *Psychological Science* 24(6):1024–1030, studied 340 outbound call-centre representatives.
  - Prior research showed "weak and conflicting relationships between extraversion and sales performance."
  - Revenue followed an inverted U: ambiverts outsold both extraverts and introverts. Ambiverts flexibly mix talking and listening and are "less vulnerable to appearing too excited or overconfident."

  — [Europe PMC abstract](https://europepmc.org/article/MED/23567176)
- [PRAC] Bertuzzi: "When it comes to hiring SDRs, phone interviews are as (if not more) important than in-person. Your reps will be making their living on the phones. They need to be articulate and able to make a connection without being face to face." — [*The Sales Development Playbook*, via Goodreads](https://www.goodreads.com/quotes/9708212-3-phone-interview-the-third-step-is-a-more-traditional)

*Learning agility and intelligence*
- [PR, via SIOP] Cognitive ability's validity was revised to .31, so it is no longer the top predictor. — [SIOP](https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance)
- [PRAC] Roberge defines intelligence as "the ability to learn complex concepts quickly and communicate those concepts in an easy-to-understand manner." He tests it by sending training materials after the phone screen and probing in a later role-play "until I eventually stumped the candidate." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [VEN/PRAC, citing US OPM] Cognitive tests "typically produce racial and ethnic differences larger than other valid predictors," so they should be combined with other tools. — [CourseCareers (Nov 2026)](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)

*Competitiveness and prior success*
- [PR] In Shannahan et al. (2013), trait competitiveness relates to performance partly *through* coachability (see above). — [Springer](https://link.springer.com/article/10.1007/s11747-012-0302-9)
- [PRAC] Roberge calls prior success ("a history of top performance or remarkable achievement") "the most objectively measurable" trait.
  - He looks for a top-10% rank, verified by references.
  - For candidates from outside sales he looks at academics and test scores, varsity sport or captaincy, and leadership of organisations. His hires included an Olympic gold medallist, a symphony cellist and a comedian.

  — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [PRAC] Jason Dorfman (CEO of Orum; first sales hire at Rubrik) asks every candidate for "a time where you did something that was really hard or challenging, where you came out on top as #1" and says every great SDR he hired had a fantastic answer. — [Unusual Ventures field guide](https://unusual.vc/articles/recruiting-your-sdr-team)

*Organization and time management*
- [VEN/PRAC] Skipcall anchors this competency on concrete routines ("time blocks, lists, reminders, tools"), tracking one's own activity numbers, and being able to "drop a task to protect the priority." Its red flags are "'I'm very organized,' with no example" and working "by mood or by fire drill." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)

*Counter-intuitive or negative evidence*
- [PRAC, internal data] At HubSpot, "the characteristics that are traditionally associated with salespeople, such as aggression and strong objection-handling ability, had the worst correlation with success." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [PRAC] Roberge warns that his five traits worked "because they fit our sales context, not because we identified some law of sales hiring that applies to everyone." He describes a SaaS company that hired only top-5-MBA plus top-consulting-firm profiles: early results were promising, but those reps "eventually struggled." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)

### Inferences
- **The evidence points to a hiring loop built on structured interviews plus job simulations, not trait testing.** Use anchored structured interviews and short SDR work samples (role-play, writing, research) as the backbone. Treat optional cognitive or personality tools as secondary inputs because of their lower revised validity and larger subgroup differences.
- **Proposed SDR competency model.** It is synthesized from the sources above and kept to 8 or fewer competencies, because Skipcall warns that ratings drift to the middle past "eight or nine" (see Q6). Weights are starting hypotheses and should be re-weighted after 2–3 hiring cohorts using Roberge's method of regressing interview scores against ramp-adjusted output (meetings held, opportunities accepted, pipeline).

| # | Competency | Working definition (adapted from cited sources) | Primary evidence source in the loop | Suggested weight |
|---|---|---|---|---|
| 1 | Coachability | Absorbs and applies feedback; diagnoses own performance accurately (Roberge; Shannahan) | Role-play round-2 delta + self-diagnosis | 20% |
| 2 | Drive and perseverance | Sustained effort toward goals despite setbacks; tracks own activity (conscientiousness and achievement; grit's perseverance facet) | Behavioral questions + process behaviour + references | 15% |
| 3 | Resilience to rejection | Keeps volume and quality up after repeated "no" | Behavioral questions + role-play objection moments | 10% |
| 4 | Curiosity and research | Understands the buyer's context through research, questioning and listening (Roberge) | Research exercise + discovery in role-play + interview prep | 15% |
| 5 | Spoken communication and listening | Clear, structured, comprehensible message; accurate listening (see Q8) | Phone screen + role-play | 15% |
| 6 | Written communication | Short, relevant, correct prospect writing | Email and LinkedIn exercise (blind-scored) | 10% |
| 7 | Learning agility | Learns a complex concept fast and explains it simply (Roberge's definition of intelligence) | Pre-read + explain-back | 10% |
| 8 | Organization and prioritization | Plans and protects high-value activity | Triage exercise + behavioral question | 5% |

- **Weight motivation as a gate, not a score.** Treat motivation and realistic understanding of the role as a pass/fail check, together with shift availability for US/UK/AU hours where relevant. Competitiveness should be observed through evidence of achievement rather than scored directly, because it overlaps with drive and with pedigree signals (see Q5).
- **Give objection-handling polish a small weight.** It is trainable, and HubSpot found it correlated worst with success. Score *how* the candidate handles resistance (listening, then a question, then a next step), not scripted rebuttals.

### Gaps
- No peer-reviewed study specific to SDRs was found for resilience, curiosity, organization or learning agility. The evidence is practitioner opinion or comes from general sales and call-centre samples (Grant; Vinchur).
- Roberge's HubSpot regression has never been published: no sample size, coefficients or validation holdout are available. It is also from 2007–2014, so it is dated.
- Shannahan et al. (2013) and Vinchur et al. (1998) effect sizes and samples could not be verified beyond the abstracts. Vinchur's numbers come from a search summary only.
- No independent, peer-reviewed validity evidence was found for commercial sales-trait tools (e.g., Criteria SalesAP, Objective Management Group). Only the vendors' own descriptions, via CourseCareers, were seen.
- Pavilion and Gartner research on SDR success traits was not accessible in this session.

## Q2. Which hiring stages do strong B2B SaaS companies use for SDRs, in what order, and how quickly?

### Takeaway
Practitioner loops converge on the same sequence: a short phone-based screen focused on preparation, then a short written or research exercise, then a final round that combines a structured interview with a live role-play and coachability loop, followed by independently scored debriefs and reference checks. The process should be fast. Practitioners report about 3–5 weeks as typical and warn that cumbersome processes lose strong candidates who hold multiple offers. Async video adds legal and candidate-experience risk and has thin validity evidence.

### Cited Findings
- **[PRAC] Bertuzzi's phone interview (from her book):**
  - "The third step is a more traditional interview, but briefer and still phone based. It should take no longer than twenty minutes and, hopefully, end by scheduling an in-person interview."
  - Her first two questions are "What do you know about our company?" and "What do you know about me personally?" "If the candidate doesn't do an outstanding job in responding, you should proceed no further… Not being prepared is a big red flag."
  - The quote implies two earlier steps, but the excerpt does not describe them.

  — [Goodreads quote from *The Sales Development Playbook*](https://www.goodreads.com/quotes/9708212-3-phone-interview-the-third-step-is-a-more-traditional)
- [PRAC] At INBOUND 2018, Bertuzzi argued that traditional SDR hiring processes tend to be too cumbersome when teams need seats filled quickly, and suggested checking Glassdoor reviews to improve the process. This is from a search summary; the page did not load. — [Brainshark/Bigtincan blog](https://wwwqaz2.brainshark.com/ideas-blog/3-sdr-hiring-tips-out-recruit-competition-inbound18/)
- **[PRAC] Roberge's HubSpot sequence:**
  - Phone screen.
  - Send training materials ("inbound marketing, SEO, blogging, and social media") for the candidate to learn before the next interview.
  - Interview with a role-play, a coachability loop and probing of the pre-read material.
  - Reference checks using a ranking question.
  - Throughout, he observes responsiveness ("Did she push the pace of the interview process or were we pushing her?").

  — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- **[VEN/PRAC] CourseCareers (Nov 2026):**
  - Suggested order: "a short phone screen, then the cold-email exercise, then a final round with the structured interview and the mock call."
  - Add a questionnaire or aptitude test "only if it answers a question the exercises don't."
  - Score every exercise "on a written 1 to 5 rubric, set before you see any candidate."
  - Example candidate time: structured interview 30–45 min; mock call 15–20 min with prep; cold-email exercise 20–30 min.

  — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- **[VEN/PRAC] Skipcall's process rules:**
  - Set competency weights before the first interview.
  - Tell the candidate in the invite that there will be a role-play.
  - Ask the same questions in the same order.
  - Rate immediately, on evidence.
  - Run the call twice.
  - "Score alone, then compare."

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- **[PRAC] Dorfman (Orum/Rubrik):**
  - Early on, run "at least 10 to 15 phone screens a week" and contract with at least two recruiting firms.
  - Make the interview panel diverse.
  - Whiteboard pros and cons "to make sure your decisions are objectively defined."
  - Strong candidates will "likely… end up with multiple job offers," so sell the vision but restate that it is "an extremely challenging job."

  — [Unusual Ventures](https://unusual.vc/articles/recruiting-your-sdr-team)
- [PRAC] One community example loop is a manager interview, a VP interview and an email exercise, with a suggestion to combine the email exercise and role-play into one day (search summary). — [Bravado War Room](https://bravado.co/war-room/posts/looking-for-advice-on-our-interview-process-for-sdrs)
- [PRAC, India] eChai's GTM library for Indian founders advises: "Screen with a live mock call and a written cold email, not the resume." — [eChai Ventures](https://echai.ventures/gtm/gtm-hiring-ramping/how-do-i-hire-sdrs-in-india-and-keep-them-past-four-months)
- [PRAC] Candidate reports describe role-plays followed by feedback at Anaplan, Outreach and MemoryBlue (search summary of Glassdoor reviews). — [Glassdoor (Outreach)](https://www.glassdoor.ie/Interview/Outreach-Interview-E1276320-RVW44708837.htm)

**Async video interviews**
- [PR] Brenner, Ortner & Fay (2016), *Frontiers in Psychology* (N = 106 volunteers): perceived usefulness and ease of use predicted applicants' attitudes toward asynchronous video interviewing, and openness moderated that link. Extraversion, neuroticism, conscientiousness and interview self-efficacy had no significant effect. — [Europe PMC](https://europepmc.org/article/MED/27378969)
- [PR] Applicant perceptions of asynchronous interviews are "relatively negative" (search summary). — [VU Amsterdam paper](https://research.vu.nl/ws/files/104903588/Applicant_Perceptions_of_Initial_Job_Candidate_Screening_With_Asynchronous_Job_Interviews.pdf)
- [PR] A systematic review in a dissertation reports first evidence on AVI predictive validity and flags rating inflation when applicants are given preparation time (search summary). — [Brenner dissertation, FU Berlin](https://refubium.fu-berlin.de/bitstream/handle/fub188/27246/Falko_Brenner_Monographie_Asynchronous_Video_Interviews_online.pdf?sequence=1)
- **[LAW] Illinois Artificial Intelligence Video Interview Act (820 ILCS 42; effective 2020, amended 2022).** It applies to an employer that "asks applicants to record video interviews and uses an artificial intelligence analysis" for Illinois-based positions. The employer must, before the interview:
  - notify applicants that AI may be used;
  - explain "how the artificial intelligence works and what general types of characteristics it uses";
  - obtain consent.

  It also:
  - limits sharing of the videos;
  - requires deletion within 30 days on request;
  - requires annual race and ethnicity reporting if the employer "relies solely upon an artificial intelligence analysis" to decide who gets an in-person interview.

  — [Illinois General Assembly](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=4015&ChapterID=68)

**Speed benchmarks (all vendor, all from search summaries)**
- A sales-recruiting firm's 2026 table puts SDR/BDR time-to-hire at 21–35 days on average, 10–14 days at fastest and 45–60 days at slowest. — [Salesfolks](https://salesfolks.com/post/sales-hiring-timeline)
- Recruiting from Scratch reports about 29 days for SDRs. — [Recruiting from Scratch](https://www.recruitingfromscratch.com/roles/sales-development-representative)
- CodeSignal says sales teams average 35 days and 21 interviews per hire. — [CodeSignal](https://codesignal.com/resource/sdr-hiring-process/)

### Inferences
**Recommended SDR loop for this context.** It is synthesized from the sources above. Each stage maps to a competency, and the target is about 10–15 business days from phone screen to offer.

| Stage | What it measures | Format and length | Scored by | Notes |
|---|---|---|---|---|
| 0. Setup (once per requisition) | — | Job analysis ("what a good SDR does in the first 90 days," per CourseCareers); write anchors; freeze briefs; calibrate interviewers on 2–3 sample recordings | HM + a top SDR + recruiter | Pre-register the weights and pass bar (Skipcall). |
| 1. Application with 3 screening questions | Knockouts (work authorisation; shift availability for target-market hours; compensation *expectations*, never salary history) + a writing sample | ≤10 min. Example: "In ≤100 words: what do you expect to like least about an SDR role, and why do you still want it?" | Recruiter, blind to name | The written answer doubles as a first writing sample (Skipcall motivation question). |
| 2. Phone screen (phone, not video) | Preparation (Bertuzzi's two questions), verbal clarity, listening, motivation | 20 min (Bertuzzi). Include Skipcall's "two-minute background as if leaving a voicemail… now in one sentence" | Recruiter or HM with a 1–4 rubric | Being phone-only tests the actual medium and removes visual-appearance cues. |
| 3. Written + research exercise | Writing, research, judgment | 30–45 min timed (live-proctored, or async with an explicit AI-use policy). Fictional product or public company only (CourseCareers) | 2 reviewers, blind, independent | See Q3 for briefs and rubrics. |
| 4. Pre-read sent | Learning agility | 2-page primer on pricing/competitive intelligence for e-commerce and quick-commerce | — | Probed in the final round (Roberge). |
| 5a. Final round: structured interview | Drive, resilience, coachability history, organization, motivation | 40 min, same questions in the same order | HM | See Q4 for the question bank. |
| 5b. Final round: role-play + coachability loop + voicemail | Opener, discovery, listening, objections, next step, coachability | About 30 min (Skipcall run of show) | Second interviewer plays a scripted buyer; HM observes | See Q3. |
| 5c. Final round: prioritization triage | Organization, judgment | 20 min | HM or senior SDR | See Q3. |
| 5d. Peer conversation / realistic preview | Role realism (gate), candidate questions | 20–30 min | Peer SDR (pass/fail on role realism only) | Mirrors Dorfman's realistic job preview. |
| 6. Independent scoring → debrief → references → offer | — | Scores submitted before discussion; references use Roberge's ranking question; offer within 24–48 h | Panel | Speed matters because good candidates hold multiple offers (Dorfman). |

- **Run the final round as a single "super day"** (stages 5a–5d, about 2–2.5 hours). This follows the Bravado suggestion and cuts calendar time.
- **Skip async video for SDRs.** A phone screen, or an audio-only "voicemail" recording, tests the real medium with less legal exposure. If async video is used, score it with humans against an anchored rubric, do not use AI analysis unless you comply with Illinois-type notice and consent rules, and give every candidate the same preparation time.
- **For India-based teams that prospect into the US, UK or Australia:**
  - Hold at least one stage during the target market's business hours (for example, the role-play in the Indian evening for US-East roles) as a realistic job preview of shift work.
  - Hire in cohorts where possible (eChai).

### Gaps
- No current, documented SDR loops were found from Outreach, Salesloft, Gong, HubSpot (post-Roberge) or Snowflake beyond Glassdoor anecdotes.
- Greenhouse, Lever and Ashby SDR interview kits were not accessed; only Workable's kit was read (see Q4).
- No independent (non-vendor) time-to-hire benchmark specific to SDRs was found.
- An "Ashby 2026" figure of a 30-day median time-to-hire for business roles appeared in a search summary, but its source URL could not be confirmed.
- No source was found on India notice-period norms for SDR hires, which affect time-to-start.
- No validity evidence was found that compares async video against phone screens for sales roles specifically.

## Q3. Which work-sample exercises are used, and how are they scored?

### Takeaway
Practitioners have converged on four short simulations: (1) a cold-call role-play against a scripted buyer persona, with fixed objections and a hidden fact; (2) a coachability loop (feedback, then a re-run, scored on the improvement); (3) a timed cold-email/LinkedIn writing task on a public or fictional account; and (4) a short account-research task. Voicemail and prioritization exercises are less documented. The best published rubrics use 4–5 behaviourally anchored levels per criterion, the same brief and objections for every candidate, and independent scoring. Exercises should be short, unpaid "practice," and never real prospecting.

### Cited Findings

**Cold-call role-play with a scripted buyer persona**
- **[VEN/PRAC] Skipcall's ready-to-run brief.**
  - Setup: the candidate calls a fictional VP of Operations at an 85-person HVAC company. The company has six open technician roles, which signals growth.
  - Two objections at fixed moments: "I really don't have time right now" right after the opener, and "Just send me an email" after their first question.
  - A hidden fact revealed only to a real question about scheduling: "We lost two maintenance contracts this year because our techs kept showing up late."
  - Run of show (about 30 min): brief and solo prep (10 min), first call (5 min), one feedback point (3 min), second call (5 min), debrief "What would you still change?" (5 min).
  - The interviewer plays a prospect who is "neither a pushover nor a caricature" and drops "the two objections, always the same ones, at the same moment."

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- **[VEN/PRAC] Skipcall's 1–4 role-play anchors.**
  - *Opener*: 1 = asks "do you have two minutes?" or launches into a monologue; 3 = "credible reason to call in one or two sentences"; 4 = "Opener tailored to the prospect's situation that makes them want to answer."
  - *Questions*: 1 = "No questions: stacks arguments"; 3 = "At least one open question about their situation, and builds on the answer"; 4 = "uncovers the hidden fact."
  - *Objection*: 1 = "Argues, pushes, or gives up immediately"; 2 = "canned line"; 3 = "Acknowledges, asks a question to understand, proposes a next step"; 4 = "Turns the objection into a conversation."
  - *Next step*: 1 = nothing or "I'll call you back" with no date; 4 = "Secures a dated commitment and confirms it: who, when, what."

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- **[VEN/PRAC] CourseCareers' version.**
  - Send "a one-page brief 24 hours ahead" naming the product, the prospect's role, one pain, and the goal of "a booked 20-minute meeting, not a sale."
  - Play "one consistent prospect" with written lines: a busy opener ("I've got two minutes"), one objection ("We already have a vendor for that"), and a soft no ("Send me some information").
  - Timing: about 8 minutes, one coaching tip, then a 3-minute re-run.
  - A 1–5 rubric covering opener, discovery, objection handling, the ask and coachability.

  — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- [PRAC] Roberge's HubSpot persona: "VP of marketing at a security software startup… about 20 employees… downloaded the company's eBook… Your goal is to do some light discovery and set an appointment." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- **[VEN] Gong Labs data on cold-call openers (300M+ calls, published 2024, updated Nov 2026).** Success means a booked meeting.
  - "Did I catch you at a bad time?" 2.15%, "just slightly higher than the average baseline."
  - "How's your day going?" 7.6%.
  - Permission-based opener 11.18%.
  - "Heard the name tossed around" (context-led) 11.24%.
  - "The most important part is to lead with context."

  — [Gong](https://www.gong.io/blog/the-best-and-worst-cold-call-openers-backed-by-data-from-300m-calls)
- [VEN] Gong's earlier 2018 analysis found that giving a proactive reason for the call raised success about 2.1×. Its 2018 "best" opener no longer holds, according to Gong (search summary). — [Gong 2018](https://www.gong.io/blog/cold-call-opening-lines)

**Objection handling**
- [PRAC] At HubSpot, "strong objection-handling ability had the worst correlation with success" among interview-rated traits. — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [VEN/PRAC] The objection anchors above from Skipcall, and CourseCareers' version ("Argues or gives up" → "Acknowledges, asks one more question, stays calm"). — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard); [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)

**Cold email and LinkedIn writing**
- **[VEN/PRAC] CourseCareers' example prompt.**
  - "You sell scheduling software to dental offices. Pick any dental group with a public website. In 25 minutes, write a first-touch email of 120 words or less to its office manager, plus a subject line. Then add two sentences on why you chose your angle."
  - Score on: relevance ("mention something specific to that prospect"), length and clarity ("can the main point be read in ten seconds?"), "One clear ask," mechanics, and reasoning.
  - "Use a fictional product or a public company so you never collect free prospecting on your real accounts."
  - "Tell candidates whether they may use AI writing tools." If AI is allowed, ask for a verbal walkthrough in the final round.

  — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- [PRAC] A strong written answer shows research that produces "a first line that is true only for this account" (search summary). — [learncursor.dev](https://www.learncursor.dev/tracks/sdr-interview/sdr-interview-written-outreach)
- [PRAC] Candidate reports describe take-homes such as "research 10 companies… and write cold emails to 3 of them," and one roughly 4-hour task. Some candidates called these a "free labor scam… especially when you're researching actual leads" (search summary of Glassdoor reviews). — [Glassdoor (Greenhouse Software interview review)](https://www.glassdoor.co.in/Interview/Greenhouse-Software-Interview-E657749-RVW96431287.htm)
- [VEN] Email-length data conflicts (search summary). Hunter's analysis of its own 34M emails found that 20–39-word cold emails got the highest average reply rate, but Hunter also advises not to "worry too much about the word count." — [Hunter](https://hunter.io/blog/cold-email-word-count)

**Account and prospect research**
- [VEN/PRAC] For prospect research: "Give 15 minutes to research a real company, then ask what they found." — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- [VEN/PRAC] Skipcall's preparation question asks "How did you prepare for this interview? What did you learn about us and our customers?" A strong answer has "Specific facts about the company, its customers or market… Hypotheses about the customer's need, framed as questions." Red flags are "Only looked at the homepage" and "Endless research that delays action." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)

**Voicemail**
- [VEN/PRAC] Have candidates leave a voicemail as if the interviewer were the prospect, then ask follow-up questions (search summary). — [VanillaSoft](https://vanillasoft.com/blog/sdr-interview-questions)
- [VEN/PRAC] Skipcall's verbal-communication question: "Walk me through your background in two minutes, as if you were leaving a voicemail for someone in a hurry. (Follow-up: Now in one sentence?)" A strong answer "Gets to the point in two or three ideas… Stays within the time asked." Red flags are "Rambling with no thread," "Jargon or canned phrases," and "Runs well over time." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)

**The coachability loop (role-play, feedback, re-run)**
- **[PRAC] Roberge's three steps.**
  1. A role-play that models the buyer context.
  2. "How do you think you did?" If the candidate "simply stated, 'I did great,' that was a bad sign."
  3. "One area of positive feedback and one area of improvement," a few minutes of coaching (he watches whether the candidate is "glassy-eyed or… taking notes and asking good follow-up questions"), then a redo.

  "I am looking for effort, not perfection." In "well over 1,000 interviews… perhaps only five people absolutely crushed the second role-play attempt. Those who did so became absolute rock stars." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- **[VEN/PRAC] Skipcall's "Feedback applied (2nd call)" anchors.**
  - 1 = "The second call is a carbon copy of the first"
  - 2 = "Tries the feedback, then slips back into old habits"
  - 3 = "Visibly applies the feedback, even imperfectly"
  - 4 = "Applies the feedback and fixes other things on their own"

  For an SDR, "that second call often separates two close candidates." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [VEN/PRAC] "The coachability line often matters more than the polish of round one. A career changer who has never cold called may start at 2s and jump to 4s after one tip." — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- [VEN/PRAC] In a self-assessment, "I did great, no improvements needed!" is a red flag; "A candidate with high coachability will reflect, self-diagnose, and propose improvements." — [HubSpot](https://blog.hubspot.com/sales/how-to-interview-a-sales-rep-job-candidate-for-coachability)

**Prioritization and time management**
- [VEN/PRAC] Skipcall's behavioral question: "Describe a typical week from a period when you had a lot on your plate. How did you organize your days? (Follow-up: What tool or habit kept you from dropping anything?)" — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [VEN/PRAC] Workable's question: "How do you prioritize and manage your lead pipeline efficiently to maximize conversions?" — [Workable](https://resources.workable.com/sales-development-representative-interview-questions)
- No published, scored SDR prioritization *exercise* was found (see Gaps).

### Inferences
The following ready-to-use briefs and rubrics are synthesized and tailored to the requester's market: pricing and competitive intelligence for e-commerce, quick-commerce, retail and CPG brands, sold into India, the US, the UK and Australia. All companies and people in them are fictional. Use a 1–4 scale with written anchors (Skipcall's argument: it removes the noncommittal middle), and keep briefs identical within a requisition.

**Exercise A: Cold-call role-play (prep 10 min; call 6–8 min; feedback 3 min; re-run 4–5 min; debrief 3 min)**
- **Brief (US version).**
  - *You sell:* a platform that tracks competitor prices, promotions, stock availability and search rank across Amazon, Walmart.com, Target, Instacart and quick-commerce apps, with alerts on MAP violations.
  - *Prospect:* "Dana Ruiz," VP eCommerce at "Harbor & Pine Snacks," a fictional US CPG brand with about $180M revenue and a 6-person eCom team.
  - *Public triggers:* the brand launched a protein-bar line last month and has a job posting for a "Pricing & Revenue Growth Manager."
  - *Goal:* book a 30-minute meeting.
- **Scripted moments.**
  1. After the opener: "I've got about a minute—what's this about?"
  2. After the first question: "We already get a weekly report from our agency."
  3. Near the ask: "Just send me an email."
- **Hidden fact,** revealed only if the candidate asks how they detect price or stock problems today: "A third-party seller undercut us on Amazon last quarter and we lost the Buy Box on our top SKUs for nine days before anyone noticed."
- **Geo variants**, same structure:
  - UK: Head of Digital Commerce; Tesco, Ocado, Amazon UK.
  - Australia: eCommerce Director; Woolworths, Coles, Amazon AU.
  - India: Head of Quick Commerce at a fictional FMCG brand. Hidden fact: out-of-stocks in dark stores in two cities during a promotion while a competitor ran a 20% discount.
- **"No answer" voicemail variant** (Exercise E) at the start of round 2, optional.
- **Rubric (1–4 per criterion; anchors adapted from Skipcall, CourseCareers and Gong).** This version is only an outline (the wording below is inference); in practice each level needs a full anchor sentence, as in Skipcall's rubric.

| Criterion | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Opener and reason | Monologue, or "is this a bad time?" then stalls | Reason vague, long or product-centric | Name, company and a prospect-relevant reason (e.g., the launch or the pricing hire) in ≤2 sentences | Context-led and tailored; prospect starts talking |
| Discovery | No questions; feature-stacking | Closed or generic questions, no follow-up | ≥1 open question about the current process; builds on the answer | Prospect describes the problem and its impact; hidden fact uncovered |
| Listening | Talks over or ignores answers | Acknowledges but doesn't use answers | Paraphrases accurately; reuses the prospect's words | Links ≥2 prospect statements into a problem statement the prospect confirms |
| Objections (3 scripted) | Argues, pushes or folds | Canned rebuttal | Acknowledge, then clarifying question, then relevant response, then next step | Objection becomes a conversation; missing information obtained |
| Next step | Nothing, or "I'll call you back" | Vague ("send info," "sometime") | Specific meeting time proposed | Dated commitment confirmed (who, when, what) with the right person |
| Coachability delta (round 2) | Carbon copy | Tries, then reverts | Visibly applies the feedback | Applies it and self-corrects other issues |
| Self-diagnosis (before feedback) | "I did great" / no specifics | Vague | 1–2 specific strengths and misses, with an alternative | Accurate, prioritised, matches the assessor's view |

**Exercise B: Objection-handling drill (5 min; can follow Exercise A)**
- Four rapid objections: "We built this in-house with scrapers," "No budget this year," "Our agency already does it," and "Call me next quarter."
- Score the *pattern* (acknowledge, then question, then relevance, then next step), not cleverness.
- Keep the weight small: polish is trainable, and HubSpot found objection-handling skill correlated worst with success.

**Exercise C: Cold email + follow-up + LinkedIn note (30 min timed; same fictional account, or a public listed CPG brand)**
- **Deliverables:**
  - (a) Subject line + first-touch email, ≤120 words.
  - (b) Follow-up, ≤60 words.
  - (c) LinkedIn connection note, ≤300 characters (a self-imposed limit; LinkedIn's own limit was not verified).
  - (d) Two sentences of rationale.
- **Rules:** state the AI-use policy in advance; if AI is allowed, require a verbal walkthrough later (CourseCareers). Strip names before two independent reviewers score.
- **Rubric (1–4 each):**
  - *Relevance*: a first line true only for this account.
  - *Buyer framing*: price, stock or Buy Box outcomes in the buyer's terms, not features.
  - *Clarity and brevity*: main point readable in about 10 seconds.
  - *One low-friction ask*.
  - *Mechanics and market conventions*: grammar, spelling, and US vs UK spelling as appropriate.
  - *Rationale quality*.
- Do not reward exact word counts: vendor data on length conflicts (see Findings).

**Exercise D: Account research (20 min live, or 30 min async; a real public brand in the target market)**
- **Output:** a one-page brief with:
  - 3 dated, sourced trigger events (e.g., new channel launch, quick-commerce expansion, price moves, leadership hires);
  - 3 target personas and why (user, decision-maker, budget holder, following Skipcall's business-acumen anchors);
  - 2 pain hypotheses framed as questions;
  - recommended first-touch channel and angle.
- **Rubric:**
  - *Accuracy and sourcing*: facts dated and linked.
  - *Trigger relevance* to pricing and competitive intelligence.
  - *Persona mapping*.
  - *Hypothesis quality*: framed as questions.
  - *Prioritisation and time-box discipline*: penalise "endless research that delays action."

**Exercise E: Voicemail (30 seconds; embedded in role-play round 2 or done in the phone screen)**
- **Rubric:**
  - Name and company stated clearly once.
  - One prospect-relevant reason (the trigger) in one sentence.
  - A single call to action.
  - Points to a follow-up email ("I'll send a note titled…").
  - Callback number spoken slowly and repeated.
  - ≤30 seconds, no pitch dump.
- These criteria are inferred from general voicemail practice; no validated rubric was found.

**Exercise F: Prioritization triage, "Monday 2:00 pm IST" (20 min; most relevant for an India-based SDR covering UK and US-East)**
- **Inputs (12 items):**
  1. A reply from a VP at a tier-1 UK target account asking for Thursday times.
  2. An inbound demo request from a $300M US CPG brand (high ICP fit; it is about 3–4 am in New York).
  3. An inbound request from a 12-person D2C brand (low fit).
  4. 40 newly assigned US accounts to research and sequence by Wednesday.
  5. An AE asking for prep notes before a 9:30 pm IST discovery call.
  6. 25 CRM records missing titles.
  7. The weekly report, due Tuesday 10 am IST.
  8. 6 voicemails to return to US prospects.
  9. A 180-person webinar list to triage.
  10. Mandatory training at 4:00 pm IST.
  11. 3 accepted LinkedIn connections from target personas.
  12. A time-zone note with the UK and US calling windows.
- **Output:** a ranked list with rationale, plus a time-blocked plan to 11 pm IST.
- **Strong pattern:**
  - Reply to item 1 immediately with times (speed to lead).
  - Email item 2 now and book a US-morning call (about 7:30–8:30 pm IST in winter).
  - Route item 3 per the rules of engagement.
  - Protect UK calling blocks (afternoon IST) and US-East blocks (evening IST).
  - Prepare for item 5 before 9 pm.
  - Research item 4 in low-connect windows; batch items 6 and 9; do item 7 Tuesday morning.
- **Rubric:**
  - Time-sensitivity and revenue proximity.
  - ICP-based prioritisation.
  - Time-zone-aware calling blocks (adjusted for daylight saving).
  - Batching of administrative work.
  - Explicit trade-offs (what is dropped or delegated).
  - Clarifying questions asked.
- Time-zone windows are based on standard offsets: IST is UTC+5:30, the UK is UTC+0/+1, US-East is UTC−5/−4, and Sydney is UTC+10/+11. Australian business hours fall in the Indian early morning.

**Scoring hygiene that applies to every exercise**
- Freeze briefs and anchors before the first candidate.
- The same interviewer plays the buyer within a cohort where possible.
- Score immediately, independently, with a written evidence note.
- Run a 30-minute calibration session on 2–3 recorded mock calls before launch.
- Re-calibrate monthly.

### Gaps
- No peer-reviewed validity evidence was found for any SDR-specific exercise. The general work-sample validity (r ≈ .33, Sackett et al.) is the closest evidence.
- No published, practitioner-tested *prioritization exercise* or *voicemail rubric* for SDRs was found. Exercises E and F are inferred designs and should be piloted on current SDRs first, to check that top performers score higher.
- Lavender's widely cited claims about reading level (e.g., "3rd–5th grade gets ~67% more replies") and email length could not be traced to an original Lavender report in this session; they are secondary claims.
- No source was found on how AI writing tools change the validity of take-home writing exercises.

## Q4. Which structured behavioral and situational interview questions are recommended for SDRs, and what separates strong answers from weak ones?

### Takeaway
Use both past-behavior questions ("tell me about a time…") and situational questions ("what would you do if…"), ask them in the same order for everyone, write the anchors in advance, and score each interviewer independently. Strong answers contain a specific situation with stakes, the candidate's own actions, numbers they tracked, the result, and the lesson they applied. Weak answers are generic, hypothetical, blame others, or recite rehearsed lines; generic "sample answers" like Workable's would score low on an anchored rubric.

### Cited Findings
- [PR] Structured interviews are the top-ranked selection procedure (r = .42), although their validity varies, which points to quality of design and administration. — [Europe PMC (Sackett et al. 2022)](https://europepmc.org/article/MED/34968080); [SIOP](https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance)
- **[VEN/PRAC, citing US OPM]** "Performance on structured interviews relates highly to performance on the job," and development costs are "generally low."
  - Use both behavioral (past) and situational (future) questions.
  - "For each question, write what a 1, 3 and 5 answer sound like before the first interview."
  - "Have each interviewer rate on their own before you discuss."
  - Sample questions:
    - "Tell me about a time you set a goal that took daily effort for weeks. What did you track, and what happened?"
    - "Describe a time you got a flat no. What did you do next?"
    - "You've sent 60 emails this week and booked nothing. What do you change on Monday?"
    - "A prospect says, 'Just email me.' How do you respond, and why?"
  - A 5 answer to the "flat no" question "might name the setback, describe a specific change in approach, and show the result. A 1 answer blames others or has no example."

  — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- **[VEN/PRAC] Skipcall question bank with strong-answer criteria and red flags.**
  - *Resilience*: "Tell me about a stretch when you heard 'no' over and over… What did you actually do to keep going?"
    - Strong: "A real situation with many, concrete rejections… A way to keep going: routine, activity goal, support… A lesson they applied afterward."
    - Red flags: "Rejection framed as unfair or someone else's fault"; "'I never get discouraged,' with nothing to back it up."
  - *Active listening*: "Tell me about a conversation where you realized halfway through that the other person needed something different… What did you hear?"
    - Strong: "Quotes what the other person said… Asks a question before offering a solution… Paraphrases to check."
  - *Coachability*: "Tell me about the most useful feedback you've received. What did you change afterward?" and "Tell me about feedback you thought was unfair."
    - Red flags: "Can't recall any feedback · Gets defensive or downplays it · The feedback changed nothing."
  - *Motivation*: "What do you think a day in this role looks like, hour by hour? (What do you expect to like least?)"
    - Red flags: "Only talks about the next promotion or the pay · Idealized view: meetings and negotiation, never the phone."
  - *Business acumen*: "Think of a major purchase made by a company you know. Who made the call, and why?"
    - Strong: "Separates user, decision maker and budget holder."
  - General anchors:
    - 1 = "No example, or one that shows the opposite"
    - 2 = "vague, one-off or with no result"
    - 3 = "A concrete example, a clear approach and a result"
    - 4 = "Several demanding examples, an explicit method, repeated results"

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- **[PRAC] Roberge's questions.**
  - Work ethic: "Please tell me about your typical work day or work week. What are some of your must-do activities?"
  - Prior success: probe rank, the size of the group, the metric and the period, then "your references will verify that performance?"
  - References: "Here are four characteristics… coachability, curiosity, intelligence, and work ethic. Could you please rank those characteristics from strongest to weakest for this candidate? Why?"

  — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- **[PRAC] Dorfman's questions.**
  - Life story ("Are they the hero of their own life story?").
  - "Give me an example of a time where you did something that was really hard… where you came out on top as #1."
  - "What about marketing? Would you be open to opportunities there? Why do you want to do sales specifically?"

  — [Unusual Ventures](https://unusual.vc/articles/recruiting-your-sdr-team)
- [PRAC] Bertuzzi's screen opens with "What do you know about our company?" and "What do you know about me personally?" — [Goodreads](https://www.goodreads.com/quotes/9708212-3-phone-interview-the-third-step-is-a-more-traditional)
- [VEN/PRAC] Workable's SDR kit lists 7 questions (e.g., "How do you handle rejection in your role?") with "sample answers." The rejection sample answer is "Rejection is part of the job… I don't take it personally… Maintaining a positive attitude is key." — [Workable](https://resources.workable.com/sales-development-representative-interview-questions)

### Inferences
**SDR structured-interview bank (40 minutes; pick 7–8).** Scoring uses 1–4. "Strong" below means 3–4 and "weak" means 1–2. The anchors are synthesized from the sources above.

1. **Resilience.** "Tell me about a stretch when you heard 'no' over and over—work, school, sport or a side hustle. What did you do to keep going? What did you change the following week?"
   - Strong: names the volume and timeframe (e.g., "phonathon, ~60 calls a night, two pledges a night in week one"), a method (activity targets, tweaking the script, peer support), and a measured improvement.
   - Weak: "Rejection is part of the job; I stay positive" (generic, like Workable's sample answer); blames the market or manager; no stakes.
2. **Coachability (history).** "What's the most useful piece of feedback you've received? Quote it if you can. What did you change, and how long until it stuck?" Then: "Feedback you thought was unfair—was any of it true?"
   - Strong: verbatim feedback, a specific behaviour change, evidence it stuck, and seeks feedback unprompted.
   - Weak: can't recall any; defensive; "they didn't understand my style."
3. **Drive and self-tracking.** "Tell me about a goal that took daily effort for weeks. What did you track, and what happened?"
   - Strong: a self-set goal, numbers tracked weekly, adjustments made, an outcome compared with the target.
   - Weak: no metrics; an externally imposed goal with no ownership; a vague outcome.
4. **Prior success, in any arena.** "Tell me about something where you finished in the top 10% or came out #1. How big was the group and how was it measured?"
   - Strong: a denominator, a metric and a period that a reference can verify (Roberge).
   - Weak: unverifiable superlatives.
   - Accept non-work arenas (family business, sport, gig work, community roles) to avoid pedigree bias (see Q5).
5. **Curiosity and preparation.** "How did you prepare for today? What did you learn about us, our customers and their problems?"
   - Strong: specific facts about customers' pricing and stock pain, hypotheses phrased as questions, prioritised preparation.
   - Weak: homepage-level facts; no questions about customers (Bertuzzi: an immediate no).
6. **Listening.** "Tell me about a conversation where you realised halfway through that the other person needed something different. What did they say, and what question helped you see it?"
   - Strong: quotes the other person's words; asked before proposing; paraphrased to check.
   - Weak: describes their own pitch; no question.
7. **Organization.** "Describe a week when you had too much to do. How did you plan the days? What did you deliberately drop?"
   - Strong: time blocks, lists and tools; knows their numbers; makes an explicit trade-off.
   - Weak: "I'm very organised" with no example; fire-fighting.
8. **Role realism (gate).** "Walk me through a day in this role, hour by hour, including the hours you'd be calling the US, UK or Australia. What will you like least?"
   - Strong: volume, rejection, research and CRM work, odd hours; names a real downside and a coping plan; motivation tied to what the role offers (skills, variable pay tied to effort, a criteria-based path).
   - Weak: only talks about promotion or pay; an idealised view ("meetings and negotiations"); wants a "foot in the door" to another function (Dorfman).
9. **Situational: pipeline diagnosis.** "You've sent 60 emails and made 150 dials this week and booked nothing. What do you check and change on Monday?"
   - Strong: diagnoses the funnel step by step (deliverability, list and ICP fit, message, connect rate, then conversations); changes one variable at a time; asks peers or the manager for winning examples.
   - Weak: "just do more"; changes everything at once.
10. **Situational: brush-off.** "A VP says, 'Just email me.' What do you say?"
    - Strong: agrees; asks one qualifying question so the email is relevant; secures a specific follow-up time.
    - Weak: hangs up and sends a generic deck; argues.
11. **Business acumen.** "Think of a big purchase a company you know made. Who used it, who decided, who paid, and who could have blocked it?"
    - Strong: separates the roles; talks about stakes (time, money, risk).
    - Weak: features only; "price."
12. **Learning agility: explain-back on the pre-read.** "As if I'm a busy VP eCommerce, explain why daily competitor price and stock tracking matters on quick-commerce."
    - Ask follow-ups until the candidate is stumped (Roberge).
    - Strong: accurate, simple, uses an example, survives 2–3 follow-ups.
    - Weak: recites jargon; inaccuracies; collapses at the first follow-up.

- **Interview hygiene:**
  - Give the same follow-up prompts to everyone ("Can you give me a specific example?", "What did you do, personally?", "And what was the result?", per Skipcall).
  - Write an evidence note per rating.
  - Avoid illegal or high-risk questions (see Q8).

### Gaps
- No published, criterion-validated SDR question bank was found; all question banks are vendor or practitioner material.
- Greenhouse, Lever and Ashby SDR interview kits were not accessed.
- No evidence was found on whether situational or behavioral formats predict better for *entry-level* SDRs specifically.

## Q5. How do you hire early-career SDRs objectively when there is no sales track record, without over-indexing on charisma or extroversion?

### Takeaway
The evidence supports hiring for demonstrated behaviors and learning rate rather than résumé experience: pre-hire experience predicts almost nothing (r ≈ .06 for performance, .00 for turnover), and extraversion has an inverted-U relationship with call-centre sales. The tools that work for this are structured questions that let candidates draw on any setting, work samples limited to what you won't teach anyway, and scoring the *improvement* between role-play rounds rather than first-round polish. Claims that particular non-traditional backgrounds (teachers, hospitality, athletes, veterans) make better SDRs are anecdotal.

### Cited Findings
- [PR] Pre-hire experience r = .06 with performance and .00 with turnover (search summary). — [UNF record](https://digitalcommons.unf.edu/unf_faculty_publications/785/) and [FSU release](https://wertheim.fsu.edu/node/3636)
- [PR] Extraversion and sales revenue form an inverted U (340 outbound call-centre reps). Prior research shows "weak and conflicting relationships." — [Europe PMC (Grant 2013)](https://europepmc.org/article/MED/23567176)
- [PR] Grit is mostly conscientiousness, and only the perseverance facet adds much. Do not use "grit" scales as a novel selection tool. — [Europe PMC (Credé et al. 2017)](https://europepmc.org/article/MED/27845531)
- **[PRAC] Dorfman on entry-level hiring.**
  - "Skill can be taught, the will to do something can not." He recommends "building a team of entry, or semi-entry level SDRs."
  - Interviewing is itself a skill: a candidate "brought up around the industry will understand the nuances that hiring managers look for and play into them."
  - He warns about the biased judgement "Yeah, I see it…," which is "based on the visual memory of the sales floor you were trained in," and recommends diverse panels and external recruiters to reach beyond personal networks.

  — [Unusual Ventures](https://unusual.vc/articles/recruiting-your-sdr-team)
- **[VEN/PRAC] SV Academy.**
  - It describes "elitism in the recruiting systems": employers asked for someone "from a top 20 school with a 4.0 GPA, who's also a white male lacrosse player."
  - It reports evaluating about 25,000 applicants, graduating about 300 people ("60% women, 40% African American, Latino"), and self-reported that "70% of folks… are being promoted in the first 12 months."
  - These are vendor figures from 2019 and unaudited.

  — [GTMnow/Sales Hacker podcast](https://gtmnow.com/breaking-down-sales-stereotypes-to-hire-better-sdrs/)
- **[VEN/PRAC] CourseCareers.**
  - "Candidates without sales jobs can still give strong answers from retail, restaurants, sports, school or fundraising. Score the behavior, not the setting."
  - "Leave off what you'll teach anyway… OPM's work samples page… if training 'will be provided after selection, the work sample method may not be appropriate.'"
  - Use an optional aptitude score as an "or" alternative to experience (the publisher sells that test and says it has "not published validation studies").

  — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- **[VEN/PRAC] Skipcall on interview mistakes.**
  - "Hiring the best talker: A candidate who shines in person can freeze on the phone, and the phone is the job."
  - "Similarity bias: Same school, same former employer, same way of talking."
  - "The halo effect: One great early answer colors everything after it."

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [PRAC] Roberge counts prior success from any field (sport, music, comedy, academics) but also uses "class rank" and "standardized test scores." His MBA-plus-consulting cautionary case shows pedigree did not translate into performance. — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- **[PRAC] Background-specific claims (anecdotal, search summary).**
  - Teachers "handle rejection daily and stay organized under pressure."
  - Servers and bartenders are comfortable with rejection.
  - One startup hired a school teacher and an event manager as its first SDRs. — [Early Work (Substack)](https://earlywork.substack.com/p/how-buildpass-hired-a-school-teacher?open=false)
  - Employers recruit teachers for communication and time-management skills. — [SHRM](https://www.shrm.org/resourcesandtools/hr-topics/talent-acquisition/pages/why-more-employers-are-recruiting-teachers.aspx)
  - Bertuzzi discussed "the importance of hiring veterans" on a podcast. — [Sales Qualia podcast](https://salesqualia.libsyn.com/ep19-sales-development-strategies-with-trish-bertuzzi-the-40-second-interview-building-a-beachhead-being-direct-with-customers)
  - No SDR-specific evidence was found for veterans.

### Inferences
- **Make the posting skills-first.** Replace "1–2 years of SDR experience" with work-sample thresholds plus a plain statement that the company trains on product, CRM and call framework. Test only what anyone could prepare for in advance (OPM, via CourseCareers).
- **Measure learning rate, not starting polish.** Weight the coachability delta and self-diagnosis heavily (Exercise A). This rewards a 2→4 learner over a polished 3→3 talker and directly counters the "best talker" bias.
- **Controls against charisma and extraversion bias:**
  - Phone-only screen (removes appearance cues).
  - Brief sent in advance to everyone (levels the playing field and tests preparation).
  - Scored criteria about listening and discovery that outweigh "energy."
  - No standalone "presence" or "confidence" score.
  - Track a "talks a lot, asks little" flag (Skipcall) and prospect talk-time in the role-play.
  - Independent scoring before the debrief.
  - Diverse panel.
  - Check pass-through rates by group each quarter (CourseCareers mentions the four-fifths rule for adverse impact).
- **Prompts that "translate" non-traditional backgrounds.** These are hypotheses to probe with anchored questions, not credentials to reward:

| Background | Behaviour to probe | Prompt |
|---|---|---|
| Hospitality or retail | Volume, quick rapport, recovering after rejection, upselling to targets | "Tell me about a shift where nothing went right. What did you do in the last two hours?" |
| Athletics | Deliberate practice, taking coaching, competing | "Describe a coach's correction you resisted and later adopted." |
| Military | Discipline, routines, structured debriefs | "Walk me through how you prepared for and debriefed a mission or task." |
| Teaching | Explaining complex ideas simply, organization, managing resistance | "Teach me something in 2 minutes; I'll interrupt with objections." |
| Fresh graduates | Learning agility, self-directed projects | "What did you learn on your own in the last 6 months, and how do you know you learned it?" |
| India BPO/KPO international voice process (hypothesis, unsourced) | Phone stamina with US/UK/AU listeners, metric-driven work | "What was your AHT/CSAT target and how did you move it?" |

- **Avoid pedigree and credential screens.** Do not use GPA cut-offs, college tiers, a "sports captain" requirement or "years of experience" filters, and do not penalise job-hopping. Credential and experience proxies are weak predictors, and cognitive-type proxies carry larger group differences (OPM, via CourseCareers). Roberge's academic-rank criterion should be replaced with achievement "in any arena" plus a verifiable denominator.
- **Flag Dorfman's "hero's journey" life-story judgement as unvalidated.** It risks rewarding narrative polish, which he himself notes is easier for candidates raised around the industry. If used, anchor it to concrete facts: obstacle, action, ranked outcome.

### Gaps
- No controlled comparison was found between the performance or retention of non-traditional and traditional SDR hires. The SV Academy figures are self-reported vendor numbers.
- No SDR-specific evidence was found on veterans, teachers, hospitality workers or Indian BPO alumni.
- No independent evidence was found on optional aptitude tests (e.g., CPT) as substitutes for experience; the publisher itself says it has not published validation studies.

## Q6. What are the common red flags and anti-patterns in SDR hiring?

### Takeaway
Candidate red flags with the most practitioner agreement:
- arriving unprepared;
- an uncritical self-assessment ("I did great");
- a second role-play call that repeats the first;
- blaming others;
- not knowing their own numbers;
- talking more than asking;
- an idealised view of the job.

Process anti-patterns:
- unstructured, likability-driven interviews;
- improvised role-plays that differ by candidate;
- scoring from memory or after group discussion;
- too many competencies;
- pedigree and experience filters;
- personality typing;
- AI-scored video without consent;
- long unpaid take-homes that use real leads;
- slow processes.

### Cited Findings
**Candidate red flags**
- [PRAC] "Not being prepared is a big red flag. In my experience, candidates who don't prepare for this conversation won't prepare for future conversations with prospects." — [Bertuzzi via Goodreads](https://www.goodreads.com/quotes/9708212-3-phone-interview-the-third-step-is-a-more-traditional)
- [PRAC] Self-assessment: "If the candidate simply stated, 'I did great,' that was a bad sign." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [VEN/PRAC] Skipcall's red-flag checklist:
  - "Blames someone else in every story"
  - "Doesn't know their own numbers"
  - "Talks a lot, asks little"
  - "Nothing changes on the second call"
  - "No questions about the role or the team"
  - "Strong in person, hesitant on the phone"

  "They don't change the score: one flag on its own means little, a pattern means a lot." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [VEN/PRAC] Motivation red flags: "Only talks about the next promotion or the pay"; "Idealized view: meetings and negotiation, never the phone." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [PRAC] A candidate who sees the SDR job as a way into another department is a concern: "you will have a rep that is more interested in networking than being insanely successful at their job." — [Unusual Ventures](https://unusual.vc/articles/recruiting-your-sdr-team)
- [VEN/PRAC] Workable's generic red flags include a negative attitude and "resistance to continuous learning." — [Workable](https://resources.workable.com/sales-development-representative-interview-questions)

**Process anti-patterns**
- [VEN/PRAC] "An unstructured interview mostly measures likability." Further mistakes listed:
  - "A different role-play for each candidate: Improvised objections make calls impossible to compare."
  - "Scoring at night, from memory."
  - "Scoring twelve competencies: Past eight or nine… all ratings drift to the middle."
  - "Debating first pulls everyone toward the most confident voice in the room."

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [PR] Downgrading job-hoppers or screening on experience is unsupported (experience–turnover r = .00). — [FSU release](https://wertheim.fsu.edu/node/3636)
- [VEN] Personality typing: the MBTI "has been psychometrically validated for improving self-awareness, communication, teamwork, and more. But NOT for hiring." This is from the MBTI's own publisher. — [The Myers-Briggs Company press release (2021)](https://www.themyersbriggs.com/en-US/Access-Resources/News-Press/2021/June/Should-Personality-Assessments-Be-Used-in-Hiring)
- [PR] Grit scales: "the construct validity of grit is in question." — [Europe PMC (Credé et al.)](https://europepmc.org/article/MED/27845531)
- [PR] Hiring for maximum extraversion is unsupported (inverted U). — [Europe PMC (Grant)](https://europepmc.org/article/MED/23567176)
- [PRAC] Pedigree pattern-matching: the top-MBA-plus-consulting profile "eventually struggled." — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)
- [VEN/PRAC] The "top 20 school… 4.0 GPA… lacrosse player" stereotype. — [GTMnow](https://gtmnow.com/breaking-down-sales-stereotypes-to-hire-better-sdrs/)
- [PRAC] Unpaid take-homes that use real leads: candidates call them a "free labor scam" (search summary of Glassdoor reviews). — [Glassdoor](https://www.glassdoor.co.in/Interview/Greenhouse-Software-Interview-E657749-RVW96431287.htm)
- [VEN/PRAC] Use a fictional product or public company "so you never collect free prospecting on your real accounts." — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)
- [LAW] AI analysis of applicant video requires prior notice, explanation and consent for Illinois-based roles. — [820 ILCS 42](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=4015&ChapterID=68)
- [PRAC] Overly cumbersome processes lose candidates (Bertuzzi at INBOUND 2018, search summary). — [Brainshark/Bigtincan](https://wwwqaz2.brainshark.com/ideas-blog/3-sdr-hiring-tips-out-recruit-competition-inbound18/)
- [PRAC, India] "A lone SDR on a night shift with no peer group leaves." Also: do not hire an SDR "until a full cycle AE has already proven the close, or the meetings just bounce back to you." — [eChai](https://echai.ventures/gtm/gtm-hiring-ramping/how-do-i-hire-sdrs-in-india-and-keep-them-past-four-months)
- **[IND] Promoting SDRs to AE too early (a downstream anti-pattern).** This comes from a 2017 Bridge Group analysis of about 205 LinkedIn profiles, a small, older, observational sample.
  - 26% of former SDRs failed as AEs, defined as ≤6 months in the AE role.
  - The failure rate was 41% for those who changed companies to take the AE title.
  - It was 55% for those with ≤11 months as an SDR, versus 6% for those with 16+ months.

  — [Bridge Group blog (2017)](https://blog.bridgegroupinc.com/failure-rate-of-sdr-to-ae-promotions)

### Inferences
- **Popular but unsupported practices to drop:**
  - MBTI or DISC-style typing for selection.
  - "Grit" questionnaires.
  - Hiring "the energetic extrovert."
  - Experience-year and job-hopping filters.
  - School or GPA tiers.
  - Unanchored "culture fit" or "would I have a beer with them" judgements.
  - Improvised pressure tests (e.g., ad-hoc "sell me this" prompts) that differ by candidate and have no anchors.
  - AI-scored one-way video.
- **Supported practices to keep:**
  - Anchored structured interviews.
  - Standardised work samples with a coachability re-run.
  - Independent scoring.
  - Reference checks with structured ranking questions.
  - Monitoring of pass-rates by group.
- **Treat red flags as patterns, not single-strike vetoes** (Skipcall). The exception is non-preparation at the phone screen, which practitioners treat as disqualifying (Bertuzzi).

### Gaps
- No peer-reviewed evidence was found on how specific SDR red flags (e.g., "doesn't know own numbers") predict outcomes. These are practitioner heuristics.
- The Bridge Group SDR→AE failure analysis is from 2017 with about 205 profiles, and no newer replication was found.

## Q7. What benchmarks exist for SDR ramp time, tenure and attrition, monthly quota, promotion timelines and compensation, including India-specific data?

### Takeaway
The Bridge Group's 2025 report (351 B2B firms, 78% North American) is the reference benchmark: ramp 3.0 months, tenure 1.9 years, 40% annual attrition (of which 16 points are promotions), 10 meetings held per month (median quota), 60% of reps at quota, and a median OTE of $80K (55/25). Rep-reported RepVue data (December 2026) puts the US OTE median at $90K, the UK at about $84K, Australia at about $79K and India at about $20K, with 57–65% at quota. Promotion to AE takes a median of about 12 active SDR months among those who make it, but only about 22% of a large US cohort reached AE, and first-year promotions are shrinking. India data is thin, noisy and inconsistent across sources.

### Cited Findings
**The Bridge Group, *Sales Development Models, Metrics & Compensation: 2025* (10th edition; published 6 Feb 2025) [IND]**
- Sample: 351 B2B companies; 78% North America-based; 83% B2B SaaS; median revenue $47M; median ASP $50K.
- Limitations: an online survey from 2024–25; "observational survey data"; the sample "skews toward organizations with engaged sales development leadership."
- **Quota attainment:** 60% of SDRs at quota, "lowest reported in study history" and trending down since 2018. 67% of companies report 50–89% of reps at quota.
- **Compensation:** median OTE $80K, "unchanged since 2022." Split 68:32 ($55K base, $25K variable). OTE grew only 0.56% a year (nominal CAGR) over the past decade.
- **Pipeline:** $3.78M per SDR (up from $2.83M in 2022), driven by higher ASPs ($44K vs $27K) "rather than more meetings."
- **Monthly quota:** Stage 0 meetings held, global median 10, down 40% since 2018. By model: introductory 16.0, semi-qualified 10.4, fully qualified 9.0. The "Stage 1 converted" median is 6.
- **Ramp:** 3.0 months, the lowest since 2010 (peak 3.8 months in 2014). This "may reflect AI-powered onboarding or tightening management expectations."
- **Tenure:** 1.9 years, the highest since the early 2010s; 58% of companies report 12–23 months.
- **Attrition (2024):** 40% median (IQR 21%–57%), made up of 13% involuntary, 11% voluntary and 16% promotions. Promotions have halved since 2020 (34%).
- **Structure:**
  - 1 SDR per 2.4 AEs.
  - 82% of SDRs aligned to AE territories.
  - 60% of SDR teams report to Sales and 26% to Marketing.
  - 6.4 SDRs per leader (3.6 at companies under $5M revenue; 8.1 at $500M+).
  - "AI SDRs" appeared for the first time (1% of respondents).
- **Activity:** 4.1 quality conversations a day. 112 daily activities in total (44 phone, 41 email, 19 LinkedIn, 8 text or other). Phone-centric teams make 56 dials and have 4.6 QCs a day, versus 28 dials and 3.4 QCs for email-centric teams.
- **Leadership pay:** SDR manager OTE $146K; Director $189K; VP $240K.

— [Bridge Group 2025 key findings](https://www.bridgegroupinc.com/research/2025-sdr-models-metrics-report-the-bridge-group)

**RepVue, rep-reported "verified" submissions, trailing 12 months, as of December 2026 [IND, crowdsourced]**

| Market | Median base (USD) | Median OTE (USD) | Top performer | % at quota | Source |
|---|---|---|---|---|---|
| United States | $60,000 (P10 $47.2K; P25 $55K; P75 $70K; P90 $80K) | $90,000 | $133,764 | 56.8% | [RepVue US](https://www.repvue.com/salaries/sales-development-representative) (8,035 verified submissions) |
| United Kingdom | $54,586 | $83,802 | $122,361 | 63.1% | [RepVue UK](https://www.repvue.com/salaries/sales-development-representative/GB) |
| Australia | $55,921 | $79,038 | $114,438 | 65.4% | [RepVue AU](https://www.repvue.com/salaries/sales-development-representative/AU) |
| India | $13,425 (−10% YoY) | $20,319 (−5% YoY) | $63,382 | 62.8% (monthly series swings from 26.7% to 66.7%) | [RepVue India](https://www.repvue.com/salaries/sales-development-representative/IN) |

- [IND] RepVue US city medians (base/OTE): Seattle $70K/$100K; San Francisco $65K/$95K; New York $65K/$95K; Boston, Chicago and Austin $55K/$80K each. US Sales Development Manager: base $110K, OTE $160K, 67% at quota. — [RepVue US](https://www.repvue.com/salaries/sales-development-representative)

**Promotion timelines**
- **[VEN research, large observational dataset] Unify Research Lab, *The Path to AE* (updated 11 Aug 2026).** Cohort: about 180,000 US people whose first SDR or BDR role began between January 2021 and January 2026.
  - 22.3% reached AE.
  - Median time to promotion: 12 *active* SDR months (survivors only; "not a deadline").
  - 56% were promoted internally. Those who switched companies while still SDRs took a median of 22 months.
  - The share reaching AE within 12 months fell from 11.1% (2021 cohort) to 8.4% (2022) and 7.2% (2023).
  - Median time to promotion is 9 months at the smallest employers and 14 at the largest. The internal-promotion share rises from 36.4% at the smallest employers to over 60% at the largest.
  - US job postings (about 12,000, latest 6 months): median advertised SDR base $72,500; among postings that state OTE, median $80,000; entry-level SDR base $65,000.

  — [Unify Research Lab](https://www.unifygtm.com/resources/the-path-to-ae)
- [IND] Bridge Group 2017: SDRs promoted with ≤11 months' tenure failed as AEs 55% of the time, versus 6% for 16+ months (about 205 profiles). — [Bridge Group blog](https://blog.bridgegroupinc.com/failure-rate-of-sdr-to-ae-promotions)
- [IND/VEN] An older, roughly 2020-era SDR metrics deck reports a median of 17.5 months in the SDR role before AE promotion, ranging from 10 months for deals under $5K to 25+ months above $100K (search summary; document provenance unclear). — [PDF](https://consultingedge.substack.com/api/v1/file/b4689776-7cf8-4db4-86dd-a13f886ee4e4.pdf)

**India-specific**
- [IND, crowdsourced] Payscale India (71 salary profiles, updated 28 May 2026):
  - Average base ₹730,080; 10th–90th percentile base ₹346k–₹1m.
  - Commission ₹20k–₹572k.
  - Total pay ₹383k–₹2m, with a median of about ₹802k (P25 ₹515k; P75 ₹1.17m; P90 ₹1.62m).
  - 63.9% male (36 responses).

  — [Payscale India SDR](https://www.payscale.com/research/IN/Job=Sales_Development_Representative_(SDR)/Salary)
- [IND] SDRs with SaaS skills: median base about ₹740k (10%: ₹477k; 90%: ₹2m) (search summary). Early-career SaaS SDRs in Bangalore: about ₹719k (25th–75th percentile ₹574k–₹975k) (search summary). — [Payscale SaaS skill page](https://www.payscale.com/research/IN/Job=Sales_Development_Representative_(SDR)/Salary/4d970fe5/Software-as-a-Service-SaaS); [Payscale early-career Bangalore SaaS](https://www.payscale.com/research/IN/Job=Sales_Development_Representative_(SDR)/Salary/bf98bf5c/Early-Career-Bangalore-Software-as-a-Service-SaaS)
- **[VEN] Wisemonk (an employer-of-record provider), as summarised by eChai:**
  - "A junior SDR in India costs 4.5 to 7 lakh a year; a senior rep or team lead runs 14 to 23 lakh."
  - That is roughly "4 to 8 times cheaper than a US SDR at 55K to 60K base and about 90K OTE."
  - "Budget another 15 to 20 percent on top of gross for statutory employer contributions."
  - "Plan for about a three month ramp and average SDR tenure near two years."

  — [eChai summary of Wisemonk guide](https://echai.ventures/gtm/r/how-to-hire-b2b-saas-sdrs-in-india-cost-and-team-guide--r-hir-16) (original: [Wisemonk](https://www.wisemonk.io/blogs/sales-development-representatives-hiring-guide-india))
- **[PRAC] eChai on India-based teams selling into the US.**
  - India-based SDRs "are typically held to a pipeline number in the range of 500 to 600 thousand dollars regardless of ACV" (the period is unspecified).
  - "Pay variable in rupees on a rolling monthly or quarterly cycle, keep the mix more base heavy than a US plan, and be explicit about the odd hours."
  - Measure funnel conversion rather than quota-to-OTE multiples.

  — [eChai](https://echai.ventures/gtm/gtm-comp-quotas/what-does-sales-comp-look-like-for-an-india-based-team-selling-into-the-us)
- [PRAC] On retention: India SDRs cost "roughly a fifth to an eighth of a US hire, but attrition is the tax you pay for that." Hire in cohorts and publish the path to AE. — [eChai](https://echai.ventures/gtm/gtm-hiring-ramping/how-do-i-hire-sdrs-in-india-and-keep-them-past-four-months)
- [PRAC/community] "77 percent of Indian SaaS leaders name ramping critical talent as their biggest challenge" (as summarised by eChai). — [SaaSBoomi](https://saasboomi.org/saas/operations/challenges-in-indias-path-to-global-saas-leadership/)
- **[PRAC] India job-market signals (search summaries).**
  - A Bengaluru SDR (SaaS) posting lists ₹8–11 LPA for 1+ years' experience. — [Weekday listing](https://apply.workable.com/weekday-1/jobs/view/DF8EA52440.md)
  - US-market SDR roles based in India ask for 3–5 years (Skyflow) or 4+ years of experience. — [Skyflow listing](https://jobs.foundationcapital.com/companies/skyflow-2-022f80ea-22d7-4c26-abce-177768de112b/jobs/82255420-sales-development-representative)

### Inferences
**Planning defaults for a growth-stage team.** These are triangulated from the sources above and should be treated as starting points, not targets.

| Metric | US-based SDR | India-based SDR (US/UK/AU prospecting) | Notes |
|---|---|---|---|
| Ramp to full quota | ~3 months | ~3 months+ (unverified; budget extra for target-market nuance and time-zone shifts) | Bridge Group 2025; the Wisemonk India figure appears to echo US data. |
| Monthly quota | ~9–10 qualified meetings held (fully or semi-qualified models) | Same unit of measure; calibrate on conversion to Stage-1 opportunity | Bridge Group 2025. Enterprise CPG/retail ICPs may justify lower counts with stricter qualification. |
| Share at quota (health check) | 55–65% | 55–65% | Bridge Group 60%; RepVue 57–65%. |
| Annual attrition (incl. promotions) | ~40% | Plan ≥40% (eChai calls attrition "the tax") | Bridge Group 2025. |
| Time to AE promotion | 12–18 months with criteria | Same; publish the criteria | Unify median 12 active months; 2017 Bridge data suggests risk if under 12 months. |
| OTE | $80–90K (base ~$55–60K) | About ₹8–12 lakh total for a strong junior (Payscale median total ≈₹8L; job post ₹8–11 LPA); senior ₹14–23 lakh (Wisemonk) | RepVue India's $20.3K OTE (≈₹17–18L at ~₹85–90/USD, an *assumed* exchange rate) probably reflects reps at global SaaS firms. |

- **The sources disagree on India pay for clear reasons.** RepVue India (OTE about $20K) is well above Payscale (median total pay about ₹8 lakh). This is likely because of differences in who is sampled (RepVue skews toward reps at US/global software companies) and in small, volatile samples; RepVue India's monthly quota-attainment series swings by 40 points. Use a band rather than a point estimate, and validate with 3–5 offers.
- **US pay figures differ by source because of method.** Job-posting medians (Unify: $72.5K base) are above RepVue's ($60K base). This may reflect pay-transparency postings concentrated in high-cost states (an inference, not tested).
- **An older Bridge Group benchmark is now outdated.** "1.4 years tenure / 3.2 months ramp / $72K OTE," which still circulates online, comes from an earlier Bridge Group edition (year unconfirmed). The 2025 figures (1.9 years / 3.0 months / $80K) should be used instead.

### Gaps
- Pavilion and Gartner SDR benchmarks were not accessible in this session.
- The LinkedIn Salary/Economic Graph, Inc42 and YourStory sources for India were not reached.
- No India-specific benchmarks were found for ramp, tenure, attrition, quota or promotion timing for India-based SDRs selling into the US, UK or Australia; available figures are US-derived or anecdotal.
- RepVue does not publish sample sizes on its country pages (only the US page states 8,035 submissions), so the India, UK and Australia figures cannot be weighted.
- The eChai "$500–600K pipeline" figure has no stated period or source data.
- No source was found on India notice periods, shift allowances, or night-shift transport and safety obligations for SDRs. State laws on night work for women may apply but were not researched.

## Q8. How should communication skills be assessed objectively for SDRs who prospect into several geographies (US/UK/Australia/India) from an India-based team, without accent or background bias?

### Takeaway
Accent bias in hiring is well documented. Standard-accented candidates are rated as more hireable (d ≈ 0.47); the bias is stronger for high-communication jobs and for foreign rather than regional accents, and it is *not* explained by the candidates' actual comprehensibility. An objective approach scores what the prospect experiences (clarity and structure of the message, comprehensibility to a target-market listener, listening accuracy, turn-taking, and written correctness and relevance) against behavioural anchors, and explicitly excludes accent. It also uses mixed-geography rater panels and independent scoring. In the US, accent-based decisions can constitute national-origin discrimination, and AI video scoring triggers notice and consent rules in Illinois.

### Cited Findings
- **[PR] Spence, Hornsey, Stephenson & Imuta (2024), *Personality and Social Psychology Bulletin* 50(3):371–386, a meta-analysis of 139 effect sizes (N = 4,576).**
  - "Standard-accented candidates were considered more hireable than non-standard-accented candidates (d = 0.47)—a bias that was stronger for high communication jobs."
  - "Candidates' relative comprehensibility was not a significant moderator of hiring bias."
  - The bias was linked to perceived social status and was "particularly pronounced among female candidates and for candidates who spoke in foreign (as compared with regional) accents."

  — [Europe PMC abstract](https://europepmc.org/article/MED/36326202)
- [PR] Huang, Frideger & Pearce (2013), *Journal of Applied Psychology* 98(6):1005–1017: non-native speakers "using the same scripted responses as native speakers were found to be significantly less likely to be recommended for a middle-management position." The bias was fully mediated by perceived political skill, while "communication skill… [was] nonsignificant." — [Europe PMC abstract](https://europepmc.org/article/MED/23937299)
- [Academic research project] The Accent Bias in Britain project (Queen Mary University of London and University of York; UKRI-funded) investigates "whether unconscious accent bias plays a role in how job candidates are evaluated." Over 1,000 members of the public rated "10 mock job interview answers spoken in five different accents," and the project tests "tools, training and techniques… to combat bias." — [Accent Bias Britain](https://accentbiasbritain.org/)
- [Independent research report] The Sutton Trust (2022, authored by Levon, Sharma and Ilbury) notes that Received Pronunciation dominates positions of authority "despite less than 10% of the population estimated to have this accent," and calls accent "arguably the primary signal of socioeconomic status." — [Sutton Trust](https://www.suttontrust.com/our-research/speaking-up-accents-social-mobility/)
- **[LAW] EEOC (US).**
  - "National origin discrimination involves treating workers (applicants or employees) unfavorably or favorably because they are from a particular country or part of the world, because of ethnicity or accent."
  - "Customer or client preference" does not excuse a national-origin preference.
  - Title VII covers employers with 15+ employees.

  — [EEOC National Origin Discrimination](https://www.eeoc.gov/national-origin-discrimination)
- **[VEN/PRAC, summarising US law]**
  - "For verbal communication, score clarity, structure and the ability to hold attention, never accent: the EEOC lists accent among the grounds of national origin discrimination."
  - Do not ask "Where are you originally from? Is English your first language?"
  - "Don't ask… 'What do you make now?'" because salary history is banned in a number of states and cities, e.g., California Labor Code §432.3.
  - The page states that its legal sources were checked on 6 Nov 2026.

  — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [LAW] AI analysis of recorded video interviews for Illinois-based roles requires notice, an explanation of what is evaluated, and consent. — [820 ILCS 42](https://www.ilga.gov/legislation/ilcs/ilcs3.asp?ActID=4015&ChapterID=68)
- **[VEN] Versant (Pearson) automated English testing (search summaries).**
  - Versant markets its speaking test as measuring "fluency, pronunciation and intelligibility," with scores that are "100% AI-based," and it is used for call-centre recruiting. — [Pearson Versant](https://www.pearson.com/english/versant/our-tests/english-speaking-test.html)
  - A 2009 Pearson-authored conference study found that Indian-English expert raters and US/UK naïve listeners rated Indian English speakers *differently* on comprehensibility and pronunciation. Rater background matters. — [Downey & Van Moere, LTRC 2009](https://www.pearson.com/content/dam/one-dot-com/one-dot-com/english/versant-test/Presentations/LTRC2009-DowneyVanMoere.pdf)
- [PR] Ambiverts' sales advantage is attributed to being "more inclined to listen to customers' interests," which supports scoring listening, not only speaking. — [Europe PMC (Grant 2013)](https://europepmc.org/article/MED/23567176)
- [VEN/PRAC] Skipcall's listening anchors: "Quotes what the other person said, in their words · Asks a question before offering a solution · Paraphrases to check, then adjusts." — [Skipcall](https://skipcall.io/en/tools/sdr-interview-scorecard)
- [PRAC] Roberge defines intelligence in terms of the ability to "communicate those concepts in an easy-to-understand manner," which is a content-clarity criterion. — [Clearbit/Roberge](https://clearbit.com/resources/books/data-driven-sales/sales-hiring)

### Inferences
**Spoken-communication rubric (1–4 each; scored in the phone screen and role-play; accent is explicitly *not* a criterion)**
1. **Message structure and clarity.** The reason for the call is in ≤2 sentences, main point first, with no filler or jargon. Score 1 for rambling with no thread and 4 for a crisp, structured message that is tailored to the listener.
2. **Comprehensibility to the target listener.** Measure it functionally, not by "neutral accent."
   - After the role-play, a rater from or calibrated to the target market writes down the three things the candidate asked for or claimed, and scores the share captured correctly (0–3 key points).
   - Comprehension failures count only if they would cost the meeting in a real call (repeated "sorry, what?").
   - This separates *comprehensibility* from *accentedness*, the distinction the Spence meta-analysis shows raters conflate.
3. **Listening accuracy.** Accurate paraphrase; reuses the prospect's words; picks up the hidden fact; does not interrupt.
4. **Turn-taking and pace.** Lets the prospect talk; pauses after questions; adapts speed when asked to repeat. Track the "talks a lot, asks little" flag.
5. **Audience adaptation.** Vocabulary and formality suited to the persona and market. For example, UK and Australian buyers may respond differently to US-style enthusiasm. This is an unsourced hypothesis, so score adaptation to the brief's stated persona notes rather than assumed national traits.

**Written-communication rubric:** relevance; clarity and brevity; correctness (grammar, and spelling convention matching the target market); appropriate tone; a single call to action.
- Score blind (names removed) with two independent raters.
- Allow time-boxed editing, because real SDR writing is edited.

**Process controls**
- **Same brief and persona notes for everyone,** including a short "market note" (e.g., UK buyer prefers understated tone, Australian buyer is direct). This makes adaptation a scored, teachable criterion rather than a hidden expectation.
- **Mixed-geography rater panel.** Use at least one rater familiar with Indian English and one from, or calibrated to, the target market, given the Versant rater-background finding. Calibrate on 3–5 anchor recordings spanning accents at each score level, so raters practise scoring content rather than accent.
- **Score content from transcripts where possible.** For example, score discovery and objection handling from an auto-transcript, and keep only comprehensibility and turn-taking for audio. This reduces the accent signal for most criteria.
- **No standardised-English or AI pronunciation score as a gate.** Do not use automated pronunciation scores (Versant-type) as gates unless validated for your roles and checked for adverse impact. If you use a standardised test, use it only as one input with a published cut-off, and give every candidate the same test.
- **Ban proxy questions.** No "Is English your first language?" and no "where are you from originally?"
- **Monitor pass rates** by region of origin and gender at each stage (gender, given the Spence finding that accent bias is stronger for female candidates).
- **For US-based roles:** document job-relatedness for any communication requirement and score it against behavioural anchors, never "accent." For India-based roles, apply the same standard as company policy even where local law may be less prescriptive (whether local law is less prescriptive was not verified).

### Gaps
- **Legal positions not verified in this session (should come from the legal researcher):**
  - the UK Equality Act 2010 position on accent (race includes nationality and ethnic or national origins);
  - Indian law on discrimination in private-sector hiring, and the DPDP Act 2023/Rules obligations for recording role-plays and storing candidate audio or video;
  - how US or UK law applies to India-based employees of a US-incorporated company;
  - the EEOC's detailed Enforcement Guidance on accent (the "materially interferes with job performance" standard). It is linked from the EEOC page but was not opened.
- No peer-reviewed study was found that validates a "listener recall" comprehensibility measure in sales hiring. The rubric item is an inferred design drawn from the accentedness/comprehensibility distinction in the linguistics literature, but Munro & Derwing (1995) was not accessed in this session.
- No independent validity or adverse-impact data was found for Versant, EF SET or CEFR-based tests in Indian sales hiring; only vendor material, much of it from 2009.
- No evidence was found on which communication behaviours predict SDR meeting conversion with US vs UK vs Australian buyers. Market-specific adaptation guidance remains practitioner intuition.

## Q9. Typing speed (WPM) as a hiring parameter and as a barometer of English proficiency (added at the requester's request)

### Takeaway
- **Typing tests are rare in B2B SaaS SDR hiring.** No SDR/BDR posting or SDR hiring guide reviewed sets a WPM bar. They are standard in India's BPO "non-voice" and chat hiring, typically about 30–35 WPM at 90–95% accuracy, and in contact-centre screening generally.
- **Copy-typing WPM is a poor proxy for English proficiency.** Pearson, a major English-test publisher, uses its 60-second copy-typing task only as a *validity check* on its writing test. Typing is not one of the five scored subscores, and Pearson says typing skill must be "disambiguate[d]… from their written English proficiency." Writing researchers likewise use copy tasks specifically to *separate* motor typing skill from language processes.
- **Composition, not keystrokes, is the bottleneck.** Composing runs at about 19 WPM versus about 33 WPM for copy-typing in a classic study.
- **AI drafting further shrinks the value of raw speed.** 87% of sales organisations now use AI for tasks including drafting emails, and sellers expect agents to cut email-drafting time by 36%.
- **Recommendation:** do not use WPM as a scored criterion or as an English proxy. At most, use a low pass/fail functional floor (with accommodations) when the role includes live chat. Measure English directly through job-relevant work samples: a timed cold email from an account brief, a live chat or DM reply simulation, an edit task, and the spoken role-play.

### Cited Findings

**How typing tests are used: SDR/inside sales vs India BPO**
- [VEN/PRAC, low-quality sources, search summary] No typing-speed requirement specific to SDRs was found. Career and typing-test blogs give adjacent-role figures from 35–70 WPM for customer service or chat support, and "for most office jobs, 40 WPM (the average) is acceptable." Provenance of individual figures is unclear. — [Typelit](https://www.typelit.io/blog/typing-speed-requirements); [TypeTest.io](https://typetest.io/blog/posts/2026-03-08-typing-speed-for-job-applications.html)
- [VEN] TestGorilla (sells typing tests): "A good typing speed in the workplace is around 40 to 60 WPM," with customer service representatives at 50–70 WPM. Its tests are copy tasks: candidates "type a set passage within a time limit" for "instant results on WPM and error rates." Even this vendor states "typing speed is rarely the only factor that impacts the success of a person in a specific role." — [TestGorilla (updated Oct 2024)](https://www.testgorilla.com/blog/good-typing-speed)
- [PRAC, job posting, read directly] A Teleperformance international chat role in Mohali, India specifies: "Typing Speed - 30 WPM; Accuracy - 90%, Language Proficiency: B2, 10th + 2." Language is specified *separately*, as a CEFR level, not inferred from WPM. — [Built In posting](https://builtin.com/job/mohali-40-amr-chat-28-may-26/9368023)
- [PRAC, search summary] An IntouchCX international chat role in Hyderabad asks for "30 WPM+ with good accuracy," and another India non-voice posting asks for 35 WPM at 95% accuracy. — [beincareer](https://beincareer.com/intouchcx-hiring-in-hyderabad/)
- [VEN, conflict of interest: sells chat simulations] Harver argues typing tests "simply aren't a good indicator of job performance" when used in isolation. "Even live chat agents who are only responsible for written chat support require more skills than just typing speed or accuracy." It recommends job simulations that assess "multitasking, language and grammar proficiency, as well as typing skills" together. — [Harver (2022)](https://harver.com/blog/chat-support-simulations-vs-typing-tests/)

**How the tests are administered: copy-typing vs composing**
- [VEN, technical documentation] The Versant Writing Test's Part A is copy-typing: candidates "have 60 seconds to type the passage exactly as it appears." Passages are 120–130-word business texts at a readability of grade 10–12. Part E is composition: an email written to a work situation, with "nine minutes," "Responses of at least 100 words… expected," and "less than 30 words or… off-topic" receiving the lowest score. — [Pearson Versant Writing Test: Test Description & Validation Summary](https://www.pearson.com/content/dam/one-dot-com/one-dot-com/english/SupportingDocs/Versant/ValidationSummary/Versant-Writing-Test-Description-Validation-Summary.pdf)
- [PR, large-scale baseline] Dhakal, Feit, Kristensson & Oulasvirta (CHI 2018) studied 168,960 volunteers (136M keystrokes) transcribing 15 English sentences.
  - Mean 51.56 WPM (SD 20.2); "slowest 10% (less than approx. 26 WPM)"; the fastest typists exceed 120 WPM.
  - Mean uncorrected error rate 1.167% (SD 1.43%).
  - Trained vs untrained typists: 54.35 vs 49.00 WPM (d = 0.27).
  - Caveat on the sample: self-selected typing-test-site users; 68% US; "85% native language English"; mean 3.2 hours of typing a day.

  — [CHI '18 paper](https://userinterfaces.aalto.fi/136Mkeystrokes/resources/chi-18-analysis.pdf); [project page](https://userinterfaces.aalto.fi/136Mkeystrokes/)
- [PR, via secondary source] Karat et al. (1999) found that average computer users typed 32.5 WPM when transcribing but 19.0 WPM when composing (search summary; dated). — [Wikipedia, "Words per minute"](https://en.wikipedia.org/wiki/Words_per_minute)

**Evidence on WPM as a barometer of English proficiency**
- **[VEN, technical documentation] Pearson's Versant Writing Test treats typing as a separate construct.**
  - The typing task exists to introduce the test mode, let candidates "familiarize themselves with the keyboard," and measure typing.
  - "The Versant Writing Test assumes a basic competence in typing for every candidate. Since it is important to disambiguate candidates' typing skills from their written English proficiency… If typing speed is below 12 Words per Minute, and/or accuracy is below 90%, then it is likely that this candidate's written English proficiency was not properly measured due to poor typing skills."
  - The Overall score is a weighted average of five subscores: Grammar 30%, Vocabulary 30%, Organization 10%, Voice & Tone 10% and Reading Comprehension 20%. Typing is not a subscore.

  — [Pearson validation summary](https://www.pearson.com/content/dam/one-dot-com/one-dot-com/english/SupportingDocs/Versant/ValidationSummary/Versant-Writing-Test-Description-Validation-Summary.pdf)
- [PR] Writing-process researchers built a standardised multilingual copy task (Inputlog) to measure typing and motor skill so it can be accounted for when analysing writing. They recommend including copy-task measures "in the analysis of keystroke logging data in writing studies." The task's reliability was shown by test-retest, and "copying speed non-linearly varies with age" (search summary). — [Van Waes et al. 2019, *Journal of Open Research Software* (DOAJ record)](https://doaj.org/article/641869551df946fb8d5a2395f7d325c4); [Van Waes et al. 2021, *Journal of Writing Research*](https://jowr.org/jowr/article/download/779/836/726)
- [PR] Révész et al. (2022), *Journal of Second Language Writing* 58:100927, studied 60 Chinese L2 users of English (CEFR B1–C1) writing TOEFL iBT independent essays under keystroke logging: "proficiency was the strongest predictor of speed fluency." This concerns *composing* fluency on a real writing task, not copy-typing speed. — [UCL Discovery open-access PDF](https://discovery.ucl.ac.uk/id/eprint/10157598/1/Revesz_The%20relationship%20of%20proficiency%20to%20speed%20fluency%2C%20pausing%2C%20and%20eye-gaze%20behaviours%20in%20L2%20writing_VoR.pdf)
- **[VEN] SHL's SVAR, an automated spoken-English test from Aspiring Minds that is widely used in Indian BPO hiring.**
  - It scores eight parameters: Pronunciation, Fluency, Spoken English, Understanding, Active Listening, Grammar, Vocabulary and "Indianism."
  - On Indianism, SHL itself says "companies should not overlook candidates just because they use Indianism" and "Indianism or any other form of hybrid English should never be the main benchmark."
  - It also notes that in international calls many Indianisms "will sound like poor grammar and sentence structuring to the caller."

  — [SHL blog (2021)](https://www.shl.com/en/blog/detecting-indianism-in-spoken-english-through-assessments)
  - Separate US, UK and Australian SVAR variants exist (search summary). — [SHL SVAR (AUS)](https://shl.com/solutions/products/product-catalog/view/svar-spoken-english-aus); [SHL SVAR (U.K.)](https://www.shl.com/products/product-catalog/view/svar-spoken-english-u-k)

**Legal and fairness considerations (US)**
- **[LAW] EEOC.**
  - The EEOC lists "English proficiency tests [that] determine English fluency" among employment tests.
  - Neutral tests that disproportionately exclude people by national origin (or another protected basis) must be "job-related and consistent with business necessity," and employers should adopt an equally effective alternative with less adverse impact if one exists.
  - "While a test vendor's documentation supporting the validity of a test may be helpful, the employer is still responsible for ensuring that its tests are valid."
  - Under the ADA, it is unlawful to fail to administer tests so results "accurately reflect the skills… rather than reflecting an applicant's… impairment," or to fail to provide "reasonable accommodations, including in the administration of tests."

  — [EEOC: Employment Tests and Selection Procedures](https://www.eeoc.gov/laws/guidance/employment-tests-and-selection-procedures)

**How relevant raw typing speed is today**
- **[VEN] Salesforce *State of Sales*, 7th edition.** Survey of 4,050 sales professionals including SDRs/BDRs, run Aug–Sep 2025 across 22 countries including India.
  - "87% of sales organizations currently use some form of AI for tasks like prospecting, forecasting, lead scoring, or drafting emails."
  - 54% of sellers have used AI agents, and nearly 9 in 10 plan to by 2027. Sellers expect agents to "cut prospect research time by 34% and email drafting by 36%."
  - The average seller spends 40% of their time selling; Gen Z reps spend 35% and lose about "two full hours each week to manual data entry."

  — [Salesforce newsroom (Feb 2026)](https://www.salesforce.com/news/stories/state-of-sales-report-announcement-2026/)
- [VEN] The 2024 edition (5,500 respondents) found reps spend "70% of their time on non-selling tasks." Teams use generative AI "to write personalized emails to prospects — saving time trying to craft a message manually." — [Salesforce newsroom (July 2024)](https://www.salesforce.com/news/stories/sales-ai-statistics-2024/)
- [VEN] HubSpot (2023 survey of 1,350+ US business professionals): "26% of sales professionals who regularly use AI/automation use generative AI to write emails, social media messages, call scripts, or other types of communication for prospect outreach." Separately, 79% of sales professionals using generative AI believe it lets them spend more time selling. — [HubSpot blog](https://blog.hubspot.com/sales/sales-ai-emails)
- [IND] The median SDR does 112 activities a day, including 41 emails and 19 LinkedIn touches, and "AI SDRs" appear for the first time (1% of respondents). — [Bridge Group 2025](https://www.bridgegroupinc.com/research/2025-sdr-models-metrics-report-the-bridge-group)
- [VEN/PRAC] For writing exercises: "tell candidates whether they may use AI writing tools. If you allow them, ask for a quick verbal walkthrough of their choices… so you're scoring their judgment, not a tool's output." — [CourseCareers](https://coursecareers.com/blog-posts/how-to-assess-sdr-candidates)

### Inferences
- **WPM should not be used as an English-proficiency barometer.** Copy-typing WPM mixes motor skill, keyboard familiarity, test conditions and disability, with at most a partial language component. The English-test publisher (Pearson) and writing researchers both treat typing as something to *separate out* from language ability. Using WPM as a proxy risks two errors: rejecting strong communicators who type slowly or are mobile-first (the mobile-first effect is an unverified hypothesis), and accepting fast copy-typists who write unclear prospect emails. In US hiring it also creates disparate-impact and ADA exposure unless it is job-related and accommodations are offered.
- **The arithmetic of typing time (an upper bound, since many SDR emails are automated sequence steps).**
  - A 100-word email takes 2.5 minutes of keying at 40 WPM and 1.7 minutes at 60 WPM, a difference of about 50 seconds.
  - Even if an SDR hand-typed all 41 median daily emails at 100 words each, 40 vs 60 WPM differs by about 34 minutes a day (102.5 vs 68.3 minutes).
  - In practice, composition time (about 19 WPM in the Karat data) is dominated by thinking, research and editing, and AI drafting is expected to cut drafting time further.
  - So above a basic floor, WPM has little marginal productivity value compared with research quality, message quality and call time.
- **Where typing does still matter for SDRs:**
  - live website chat for inbound SDRs;
  - real-time LinkedIn or WhatsApp replies;
  - CRM notes during or after calls;
  - fast follow-ups.

  Only very slow typists (roughly the slowest decile in the Dhakal sample, under about 26 WPM) are likely to create friction.
- **If a WPM gate is kept, use it only as a pass/fail floor** (all of the following is inference):
  - About 25–30 WPM net at ≥90% accuracy on a 1–2-minute business-text copy test. This aligns with Indian chat-process postings (30 WPM / 90%) and sits near the slowest decile of the Dhakal sample.
  - Never rank or weight candidates above the floor.
  - Use the same text and keyboard type for everyone, with a practice run.
  - Offer accommodations and an alternative (e.g., a live chat simulation) on request.
  - Document why it is job-related (e.g., the role includes live chat).
  - Mirror Pearson's approach: an unusually low typing result means "this written score may not be valid; re-test or accommodate," not "reject."
- **Recommended written-English battery to replace WPM as the proficiency signal** (integrates with Q3 Exercise C and the Q8 rubric):
  1. **Timed cold email from an account brief** (25–30 min; first-touch email ≤120 words, a follow-up, a LinkedIn note, and a 2-sentence rationale).
     - Rubric: relevance and personalisation; buyer framing; clarity and brevity; grammar, mechanics and target-market conventions (US vs UK spelling); a single call to action; quality of the rationale.
     - Record *time to complete* as a composing-fluency signal; this is the speed measure that the L2 research ties to proficiency.
  2. **Live chat / LinkedIn DM simulation** (10 min). The interviewer sends 3–4 prospect messages in a chat window ("What exactly do you do?", "We already use an agency", "Send me pricing"). Score:
     - reply latency (e.g., each reply within about 60–90 seconds; an untested threshold);
     - clarity;
     - grammar and tone;
     - whether each reply moves toward a next step.

     This tests "speed + English" together, as the job does.
  3. **Edit or "fix-this-draft" task** (5–10 min). Give a 120-word draft written for a US, UK or Australian buyer that contains errors, unclear phrasing and Indian-English idioms that a foreign buyer may misread (e.g., "do the needful," "revert back"). The candidate edits it and explains the changes. This measures target-market written English directly.
     - Treat idioms as a teachable *usage* issue, not a disqualifier, consistent with SHL's caution.
     - Where AI tools are allowed, use an AI-generated draft with planted flaws, because "AI drafts, human edits" mirrors the job.
  4. **Spoken English:** the phone screen and role-play scored with the Q8 rubric. Optionally add a standardised spoken test (SVAR or Versant, matched to the target-market variant) as *one* input with a published cut-off applied equally, never as a sole gate, and monitor pass rates by group.
  5. **AI-use policy:** state it up front. If AI is allowed, require the verbal walkthrough (CourseCareers) and score editing judgment and fact accuracy, which are the skills that matter when tools write the first draft.
- **Make the change visible to recruiters.** Record "WPM" only as a pass/fail logistics field, outside the competency score, and move "written English" into the scored rubric. This prevents a fast-typing result from creating a halo over weak writing.

### Gaps
- No SDR/BDR-specific WPM thresholds were found, and no evidence links typing speed to SDR output (meetings booked, pipeline).
- No peer-reviewed study was found that validates copy-typing WPM as a measure of English proficiency. A study reporting the size of the correlation between copy-task speed and L2 proficiency was not found or verified. A search summary pointed to a 2025 study of 40 German students in which language proficiency predicted typing dynamics beyond typing skill, but its full text and URL could not be confirmed.
- India BPO thresholds come from job postings and prep sites. No industry standard (e.g., from NASSCOM) was found.
- No data was found on typing speeds or keyboard-versus-mobile familiarity among Indian SDR candidates.
- The Karat et al. (1999) composition-vs-transcription figures come from a secondary source and are dated.
- The Salesforce and HubSpot AI statistics come from vendor surveys with a marketing interest; HubSpot's figures vary across its own posts.
- Whether Indian law imposes job-relatedness or accommodation duties on typing or English tests for private employers was not researched (defer to the legal researcher).
