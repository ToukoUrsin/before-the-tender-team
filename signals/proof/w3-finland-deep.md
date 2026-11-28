# Finland end to end: every earlier trace we can reach, measured against Hilma (wave 3, finland-deep)

Researcher lane w3-finland-deep, 28 Nov 2026. Every number below was computed today by a script named next to it; nothing is estimated. Pairs: `w3-finland-deep-pairs.csv` (1,959 rows, both ends fetched live today). Data, scripts and logs: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/`.

## The tender side: all of Hilma, not a sample

Hilma (hankintailmoitukset.fi) is where every Finnish public tender above the national threshold must be published, EU-level and national alike. Its search index and its notice pages are open without a key:

- Search index: `GET https://www.hankintailmoitukset.fi/search/eformnotices?search=*&$top=1000&$filter=...` (Azure search syntax). We pulled all of it today: **164,075 notices, 2018 to 28 Nov 2026** (about 20,000 a year): 95,948 EU-level, 65,496 national, 1,335 small-value, plus 1,296 "planned procurement" entries. Script `scripts/hilma_pull.py`, copy `hilma/index.parquet`.
- Notice detail (contract term, option text, EU-fund fields, planned dates): `https://www.hankintailmoitukset.fi/web/api/notices/<id>` (notices before Sep 2023) and `https://www.hankintailmoitukset.fi/web/api/public/procedure/<procedureId>/enotice/<id>` (eForms). All notices of one procedure: `https://www.hankintailmoitukset.fi/web/api/public/procedure/<procedureId>`. Planned procurements: `https://www.hankintailmoitukset.fi/web/api/public/procurementplan/<planId>`.
- Human pages: `https://www.hankintailmoitukset.fi/fi/public/procurement/<projectId>/notice/<id>/overview` (old) and `.../fi/public/procedure/<procedureId>/enotice/<id>/` (eForms).

Viran's dataset holds 1,239 Finnish tenders with a call. The full index holds **95,465 calls, one per procedure; 70,305 of them since 2021**. So every rate below is measured on the whole population, national below-EU-threshold tenders included. TED alone misses 53% of Finnish calls (37,462 of the 70,305 are national).

**A trap in the index, found and fixed today.** When a buyer corrects a call, Hilma's search index keeps only the corrected version. That is the case for 16,975 of the 95,468 call procedures (one in six), and the corrected version is dated a median 16 days after the first publication (34 days or more for one in ten). Anyone who filters corrections out loses one call in six; anyone who keeps them dates those calls too late. We fetched the first publication of 16,972 of them from the notice API (`scripts/mkcorr_first.py`, `hilma/corr_first.json`) and reran every measurement; all dates below are first publications.

**How two notices are joined when no ID links them (one sentence):** same buyer (same business ID, Y-tunnus), same first four CPV digits, and the titles share their rare words (cosine similarity of 0.6 or more on IDF-weighted word stems). Calibration on 1,273 pairs that Hilma itself links by project ID: the rule finds 79% of true pairs, and fires on 1.7% of random later notices of the same buyer (`scripts/calib.py`). A looser rule (similarity 0.5, CPV ignored) finds 90% and fires on 3.1%. Tune here: lower threshold = fewer misses, more false links.

## The Finland chain on one page

![Finland chain](/bulk2/runs/prompthack-viran/work/w3-finland-deep/finland_chain.png)

Seven traces were measured against every call on Hilma. They are listed from the earliest warning to the latest. "A call follows" is counted on signals old enough to judge; "chance" is the same rule run where no signal exists (a year earlier, another buyer, or dismissed court appeals). The last column is the miss side: of the 22,748 calls first published since 1 January 2025, how many had this trace before them.

| Median days before the call | Trace | Where it is public | A call follows | Chance | Calls since 2025 that had it | Verdict |
|---|---|---|---|---|---|---|
| window opens 615 | 1. Contract end date + option periods in the old call | Hilma, old call | 1,933 of 10,496 inside the window (18.4%); 26% to 49% at any time | 1.9% | 1,289 (5.7%) | ALIVE as a ranking, DEAD as a timer |
| 345 | 3. Grant or donation that the later call names | research.fi, Business Finland, university news | 7 of 53 | "same instrument class" join fires as often before the grant (10 of 18) as after (8 of 18) | 7 | ALIVE only when the money names the thing |
| 254 / 164 | 5. Ministry lists of funded sports buildings (plan / grants) | ministry lists | 29 of 88 (33%) / 37 of 104 (36%) | 9 of 88 / 6 of 104 | 31 (all money lists) | ALIVE, thin; housing grants DEAD |
| 117.5 | 4. Market Court annuls the award | Finlex, markkinaoikeus.fi | 110 of 295 within a year (37.3%); 47.3% when the court orders a new competition | 2.9% (dismissed appeals) | 15 | ALIVE, small |
| 111 / 102 / 73.5 | 6b. Buyer calendars (HUS / Tuomi Logistiikka / shared calendar) | buyer sites, Internet Archive | 77 of 321 (24%) / 87 of 198 (44%) / 810 of 2,256 (36%) | 3 of 321 / 7 of 198 / 4% | 595 (2.6%); medical 156 (13.9%) | ALIVE; the strongest one for medical |
| 96.5 | 6a. Hilma planned-procurement entry | Hilma | 238 of 925 (25.7%) | 3.4% | 251 (1.1%) | ALIVE, thin |
| 86 | 2. Market consultation or prior notice | Hilma | 3,969 of 8,730 (45.5%) | 3.1% | 2,515 (11.1%) | PROVEN |

**All seven together** (`scripts/chain.py`, log `chain.log`):

| Calls since 1 Jan 2025 | Calls | With at least one trace before | Median earliest warning | No trace |
|---|---|---|---|---|
| All | 22,748 | 4,111 (18.1%) | 194 days | 18,637 (81.9%) |
| EU-level | 11,354 | 3,169 (27.9%) | 206 days | 72.1% |
| National (not on TED) | 11,394 | 942 (8.3%) | 144 days | 91.7% |
| Medical supplies and devices (CPV 33) | 1,119 | 424 (37.9%) | 194 days | 62.1% |
| Lab and measuring instruments (CPV 38) | 455 | 43 (9.5%) | 182 days | 90.5% |
| IT services | 1,135 | 336 (29.6%) | 169 days | 70.4% |
| Health and social services | 817 | 246 (30.1%) | 163.5 days | 69.9% |
| Construction works | 6,633 | 428 (6.5%) | 80 days | 93.5% |

Read it like this:

- **No single Finnish trace sees more than about one call in nine.** The best is the consultation or prior notice (11.1%). All seven together see 18.1% of calls, with a median first warning 194 days ahead.
- **Medical is the best covered sector (37.9%)** because hospitals post prior notices (24.4% of medical calls) and their purchasing bodies keep calendars (13.9%). For one buyer the calendar is close to complete: HUS had 112 of its 142 calls on its list first (79%), Tuomi Logistiikka 112 of 243 (46%).
- **Lab instruments are the worst covered (9.5%).** The buyers are universities and institutes; they rarely consult, keep no calendar, and the money traces fire for a handful of calls. This is where a new source would add the most.
- **National calls are nearly invisible (8.3%)**, EU-level calls more than three times better (27.9%).
- **81.9% of calls had none of the seven.** That is the room left for the other lanes (board decisions, budgets, council streams).
- The counts for traces 3, 4, 5 and 6b in the first table are floors: they count only calls that sit in the verified pair file, and only the buyers whose lists we could recover.

**What to tune, in one place.** Fewer misses: loose title rule (similarity 0.5, CPV ignored) on traces 1, 2 and 6a roughly doubles the hits at twice the chance level; follow buyer successors (2023 health reform); take first publications behind corrected notices; poll calendars weekly instead of relying on archive captures; read court rulings instead of matching titles. Fewer false alarms: on trace 1 alert only in the 150 days before end + options and only for frameworks and repeat sectors; on trace 2 keep plain advance notices (62%) and notices that state a date; on trace 4 keep rulings that order a new competition (47%); on trace 6b keep buyers whose own history is above 40% and rows seen in two captures; on traces 3 and 5 act only when the money names the object.

## Trace 1. The contract end date written in the old call, then the re-tender

**Verdict: ALIVE as a ranking, DEAD as a tight timer. Option periods are the part that matters: for contracts that have them, the stated end date alone points at the wrong year.**

What we did. Every Finnish call for services and supplies published on Hilma in 2019–2022 (old notice format; 30,709 notices, all fetched from Hilma's open notice API, 5,242 of them first publications recovered from behind a corrected version) was read for three fields: the contract term (start/end dates, or a length in months), the option or renewal clause (free text, e.g. "2 + 1 + 1 vuotta", "kaksi yhden vuoden optiokautta", "optio ajalle 1.1.2024–31.12.2025"), and the framework flag. 23,599 calls state a term. 13,732 of them carry an option or renewal clause; we could turn the clause into an end date for 8,571 (62%). A hand check of 40 parsed clauses found 36 read correctly before three parser fixes. Scripts `scripts/t1_extract.py`, `scripts/t1_enddates.py`, `scripts/t1_tune.py`; logs `t1/run.log`, `t1/tune.log`.

We used call notices, not award notices, because the call is where Hilma carries the term and the option text for every procedure; in our count before the corrected calls were recovered, 7,848 of 19,585 old calls with a stated term had an award notice on Hilma.

"Re-tender" = the first later call by the same buyer whose title and CPV match (the rule above), published at least 180 days after the old call. Four predictions were compared against the day the re-tender was actually published:

- **A. stated end date**: when the call says the contract ends (options ignored);
- **B. stated end date + option periods**: the date if every option is used;
- **C. no end date at all**: old call date + 1,090 days, the median gap in this data (the "know nothing" baseline);
- **D. frameworks only: start + 48 months**, the legal maximum for a framework agreement.

![When the re-tender came](/bulk2/runs/prompthack-viran/work/w3-finland-deep/t1_options_timing.png)

### How well each date predicts (contracts of 12+ months, due at least a year ago, re-tender found: n = 3,362)

| Predictor | Median: re-tender published … | Re-tenders inside "12 months before to 3 months after" | Narrowest window holding half of them |
|---|---|---|---|
| A. stated end date | 9 days after | 1,134 (33.7%) | 688 days |
| **B. end date + options** | **101.5 days before** | **1,639 (48.8%)** | **463 days** |
| C. no end date (baseline) | — | 28.1% | 744 days |

Split by whether the contract has options (share of re-tenders inside the same 15-month window):

| Contracts | n | A. stated end | B. end + options | C. baseline |
|---|---|---|---|---|
| with an option clause we could read | 1,529 | 300 (19.6%) | **805 (52.6%)** | 27.6% |
| with no option clause | 1,298 | 52.6% | same date | 31.6% |
| option clause, length not readable | 535 | 28.2% | same date | 21.1% |
| frameworks | 1,199 | 32.7% | **52.4%** | 26.8% |
| frameworks, D. start + 48 months | 1,199 | 40.6% | | |

**Answer to "how much do renewals add":** for a contract with options, the stated end date alone is *worse than knowing nothing* (19.6% against 27.6%). Adding the option periods lifts it to 52.6%, the same as a contract with no options. The picture shows why: counted from the stated end, re-tenders pile up one and two years *after* it (options used); counted from end + options there is one sharp peak in the 120 days before the date.

**How often are options used?** Of the 1,529 re-tendered contracts with a readable option: 899 (59%) were re-tendered for the end of the option periods, 154 (10%) later still (the contract ran past its options), 301 (20%) for the base term end (options not used, or only partly), 175 (11%) more than a year before the base term ended. So **plan for "all options used" (69%)**, and keep the base end as the second date.

**Framework maximum term (48 months):** worse than end + options (40.6% against 52.4%); the median re-tender came 377 days *before* the four-year mark. Finnish buyers mostly set frameworks shorter than the maximum. Use it only when the call states no term.

### The window needed to catch 80%: the honest part

| Window around "end + options" | Width | Re-tenders caught (of 3,362) | Same window on stated end only |
|---|---|---|---|
| 120 d before → 30 d after | 150 d | 1,003 (29.8%) | 646 (19.2%) |
| 180 d before → 60 d after | 240 d | 1,253 (37.3%) | 811 (24.1%) |
| 270 d before → 90 d after | 360 d | 1,491 (44.3%) | 993 (29.5%) |
| 12 mo before → 3 mo after | 455 d | 1,639 (48.8%) | 1,134 (33.7%) |
| 18 mo before → 6 mo after | 720 d | 2,063 (61.4%) | 1,514 (45.0%) |
| 24 mo before → 12 mo after | 1,095 d | 2,478 (73.7%) | 2,130 (63.4%) |
| 1,000 d before → 400 d after | 1,400 d | 2,757 (82.0%) | 2,305 (68.6%) |

**To catch 80% you need a window about 3.5 years wide (1,284 days at best), whatever date you use.** Out of sample (window fitted on 2,180 re-tenders of 2019–20 calls, tested on 1,182 re-tenders of 2021–22 calls) it holds 84.9%, but a window that wide placed anywhere holds 70.8% by chance. So the last 30% of re-tenders are not timed by the contract clock at all: they come early (contract cut short, scope changed, a sister purchase with the same name) or late (contract stretched past its options). The clock is good for **the first half**: three re-tenders in ten land in a 5-month window, and that is where it beats the stated end date by the most (29.8% against 19.2%).

Cleaner data helps a little, not a lot. Restricting to buyers who published exactly one matching call afterwards (n = 1,905): 54.5% inside the 15-month window (baseline 26.9%), half of them inside 327 days.

### How often is a contract re-tendered at all, and what does the clock miss?

- **Forward (false alarms).** Of 17,972 contracts whose end (with options) passed at least 12 months ago, a re-tender by the same buyer under a matching title was found for 4,705 (**26.2%**); with the looser title rule 8,820 (49.1%). Chance level (another buyer's title with the same CPV swapped in): 633 of 17,785 (3.6%). Frameworks 37.6%, other contracts 24.3%. By sector: repair and maintenance 43.0%, transport 40.2%, education 37.7%, vehicles 35.6%, cleaning and waste 35.3%, business services 30.8%, architecture and engineering 20.7%, medical supplies 19.2%, health and social services 18.4%, IT services 11.5%. These are floors: a renamed purchase, a buyer that merged or a move to a central purchasing body all count as "not re-tendered" here.
- **Inside the window.** Of 10,496 due contracts (12+ months, buyer still publishing in 2025–26), a matching call appeared between 12 months before the stated end and 3 months after end + options for 1,933 (**18.4%**); chance level 201 of 10,401 (1.9%). For the 3,523 with readable options: a window on the stated end alone catches 282 (8.0%), a window on end + options 794 (22.5%), the two joined 1,124 (31.9%).
- **Backward (misses).** Of all 15,234 service and supply calls published in 2025–26, 3,894 (25.6%) have an earlier call by the same buyer or its predecessor with a matching title: that is the ceiling for any re-tender clock built this way. 2,038 (13.4%) have a predecessor from 2019–2024 with a stated term, and **1,159 (7.6%) fell inside the window** (1,373, 9.0%, with a window from 24 months before to 6 months after). Medical supplies: 67 of 1,040 (6.4%). Lab and measuring equipment: 8 of 434 (1.8%). **The contract clock sees about one call in thirteen; in medical one in sixteen, in lab equipment one in fifty-four.** Most Finnish calls are not a repeat of something with the same buyer and name, which is why the other traces are needed. (Log `t1/run_all_succ.log`: 2019–2024 calls, successors applied.)

### What to tune

- Fewer misses: widen the window (table above) and use the loose title rule (re-tender share 26.2% → 49.1%, chance matches roughly double).
- Fewer false alarms: keep only frameworks and the high-repeat sectors (repair, transport, cleaning, vehicles), and alert only in the 150-day window before end + options.
- Biggest single gain: parse the option clause. 5,161 option clauses could not be turned into a date here (wording like "optio" with no length); reading the tender documents would close that.
- Take the first publication of every call, not the corrected version in the index (see the top of this page).

### Buyer successors: the 2023 health reform hides re-tenders

On 1 January 2023 the hospital districts were replaced by wellbeing counties with new business IDs, so "same buyer" breaks for most hospital contracts signed before 2023. Mapping 23 old health bodies to their successor county (list in `scripts/base.py`, `SUCC`) changes the numbers above like this (logs `t1/run.log` and `t1/run_succ.log`):

| | without mapping | with mapping |
|---|---|---|
| Re-tender found, all contracts due 12+ months ago (N=17,972) | 4,705 (26.2%) | 4,933 (27.4%) |
| Medical supplies and devices (N=1,020) | 196 (19.2%) | 275 (27.0%) |
| Health and social services (N=1,230) | 226 (18.4%) | 278 (22.6%) |
| Medical calls of 2025–26 that fell inside a window predicted from a 2019–22 contract (N=1,040) | 33 (3.2%) | 51 (4.9%) |

So for medical buyers 79 of the 275 re-tenders are only visible when the successor is followed. Anyone tracking end dates in Finland needs this table of successors; the same will apply to the 2025 employment-services reform and to municipal mergers.

### Independent check: a county's own contract register

The Etelä-Karjala wellbeing county publishes a register of its contracts in force with end dates and option years (PDF, five versions since April 2023 in the Internet Archive). Tested the same way (`calendars2/RESULT.md`, source 11): over the 22 contracts with a later call for the same object, the call came a median 586 days *after* the stated end and a median 130.5 days *before* end + all option years (middle half 198 to 70 days before); 17 of the 22 fell in the 365 days before end + options. A window on end + options caught 13 of 50 closed rows (26%, chance 6); a window on the stated end caught 5 of 73 (7%), below its own chance level (31). Same answer as the Hilma-wide numbers: **the clock is end + options, and the call comes about four months before it.**

### Three cases (what we saw → what we predicted → what happened)

1. **HUS Kuvantaminen, EEG examination system.** Saw: call published 19 Aug 2019, 24-month contract with two option years ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/22174/notice/26469/overview)). Predicted: stated end 29 Oct 2021; end + options 29 Oct 2023; re-tender in the 12 months before that. Happened: new call "EEG-tutkimusjärjestelmä ja siihen liittyvät palvelut" on 26 Aug 2023, 65 days before end + options and 666 days *after* the stated end ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/91941/notice/135127/overview)).
2. **Ministry of Social Affairs and Health, HPV vaccine.** Saw: call of 10 Nov 2019 "HPV 2020–2021 (2022–2023)" ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/24492/notice/29543/overview)). Predicted: end + options 20 Jan 2024. Happened: new call "HPV 2024–2026" on 1 Oct 2023, 112 days before ([notice](https://www.hankintailmoitukset.fi/fi/public/procedure/421/enotice/436/)).
3. **Finnish Institute for Health and Welfare, buccal-cell sampling device.** Saw: call of 28 Jan 2020, two-year term plus two option years ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/30002/notice/37402/overview)). Predicted: end + options 8 Apr 2024. Happened: new call on 24 Mar 2024, 16 days before ([notice](https://www.hankintailmoitukset.fi/fi/public/procedure/5829/enotice/7374/)).

Open predictions: 3,339 contracts whose window is open now or opens within 12 months and that have no new call yet (378 medical or lab), successors applied, are listed in `/bulk2/runs/prompthack-viran/work/w3-finland-deep/t1/open_all_succ.csv`. All old-call → re-tender pairs: `t1/pairs_all_all_succ.csv` in the same folder.

Limits. Start dates are estimated for the 10,923 calls that give only a length (publication + 71 days, the median in calls that state both). The 6,638 service and supply calls of Sep 2023–Dec 2024 (new eForms format) were parsed too, but only for the miss count and the open list; every timing number above comes from the 2019–22 calls, the ones old enough to have run out. Only the first lot's term is used for multi-lot calls.

## Trace 2. Market consultations and requests for information on Hilma, then the tender

**Verdict: PROVEN as a signal with a known hit rate and lead; coverage is small (8% of calls).** Viran already holds these notices (they are the `prior_info` rows). What is new: the link to the call. Hilma links only 1 in 7 of them by ID; the title rule above links the rest.

**Rule.** A buyer publishes a market consultation (tietopyyntö, markkinakartoitus, kutsu markkinavuoropuheluun; national notice types 9901 and E1) or an EU prior information notice. Predict a call for tenders from the same buyer for the same object, most likely 7 to 22 weeks later.

**What we measured** (`scripts/t2_consult.py`, log `t2/run.log`; signals 2019 to Nov 2024 so that each has 24 months to run; 13,264 distinct signals in all, 8,730 in the cohort):

| Signal | Signals | Call within 12 months | Within 24 months | Same test, looser title match | Baseline: same match in the 12 months BEFORE the signal | Median lead | Lead 30+ days |
|---|---|---|---|---|---|---|---|
| All | 8,730 | 3,776 (43.3%) | 3,969 (45.5%) | 64.7% | 271 (3.1%) | 86 d (middle half 49 to 155) | 91% |
| National market consultation (types 9901, E1) | 4,669 | 1,564 (33.5%) | 1,657 (35.5%) | 58.6% | 117 (2.5%) | 84 d | 87% |
| EU prior information notice | 4,061 | 2,212 (54.5%) | 2,312 (56.9%) | 71.7% | 154 (3.8%) | 87 d | 94% |
| Title says "tietopyyntö / RFI / markkinavuoropuhelu" | 5,958 | 2,124 (35.6%) | 2,256 (37.9%) | 60.9% | 166 (2.8%) | 91 d | 90% |
| Title is a plain advance notice of a tender | 2,772 | 1,652 (59.6%) | 1,713 (61.8%) | 73.0% | 105 (3.8%) | 80 d | 92% |

The rate is stable by year: 46.1%, 48.6%, 47.9%, 45.3%, 43.5%, 42.9% for 2019 to 2024. The true rate sits between the strict 45% and the loose 65%: the strict rule misses about 1 true pair in 5 (see calibration). Exact project ID alone links 1,242 of the 8,730 (14.2%).

By sector (strict, within 24 months; median lead): construction works 58.6% (59.5 d), transport services 58.1% (65 d), architecture and engineering 56.1% (67 d), furniture 53.3% (91 d), vehicles 51.6% (107 d), business services 51.3% (90 d), repair and maintenance 48.3% (83 d), waste and cleaning 47.3% (64.5 d), lab and measuring 42.7% (123 d), medical 42.6% (100 d), IT services 41.3% (111 d), health and social services 40.5% (93 d), software 22.8% (128 d). Software and IT consultations are the earliest and the least likely to end in a call.

**Misses (what Viran said matters most).** Of the 70,305 calls published on Hilma since 2021, 5,693 (8.1%) had a consultation or prior notice from the same buyer for the same object in the two years before, median warning 104 days. By ID alone (what a tender database that groups by procedure sees) it is 1,042 (1.5%). So the title rule finds 5.5 times more warned tenders than the IDs do, and still 92% of calls come with no such notice. EU-level calls: 4,720 of 32,843 warned (14.4%); national calls: 973 of 37,462 (2.6%). Best covered sectors: IT services 20.0%, software 20.0%, health and social services 17.4%, medical 17.0% (605 of 3,567, median warning 132 d), catering 14.0%, clothing 13.5%, transport 12.7%. Worst: fuel and energy 3.6%, construction works 3.6%; lab and measuring 7.0% (94 of 1,340).

**What to tune.** Fewer false alarms: keep only plain advance notices (62% hit) or works and transport. Fewer misses: use the loose title rule (65% hit, but 3.1% chance links per candidate instead of 1.7%).

**Not measured:** consultations that buyers post only on their own sites or tender portals and never on Hilma. The buyer calendars in Trace 6b are the closest thing we reached.

### Add-on: when the prior notice itself names the call date

5,741 of the 15,162 prior notices and consultations state a planned date for the call (old EU prior notices and the new eForms ones; fetched one by one from Hilma's notice API; `scripts/t2_planned.py`). For the 5,349 whose planned date passed at least 90 days ago:

| | All | Works | Medical and lab | IT and software |
|---|---|---|---|---|
| Notices | 5,349 | 640 | 726 | 1,088 |
| Call found | 3,017 (56.4%) | 455 (71.1%) | 304 (41.9%) | 519 (47.7%) |
| Call within ±30 days of the stated date | 1,742 (32.6%) | 338 (52.8%) | 135 (18.6%) | 224 (20.6%) |
| Call within ±90 days | 2,452 (45.8%) | 400 (62.5%) | 231 (31.8%) | 361 (33.2%) |
| Median slip (call minus stated date) | +19 days | +6 days | +33 days | +40 days |

Two rules of thumb fall out. (1) **The stated date is a floor, not a forecast**: only 68 calls came more than 30 days early, 1,207 came more than 30 days late; the quartiles of the slip are +2 and +62 days. Watch from the stated date to three months after it. (2) **A notice that names a date is more serious**: a call followed within 24 months for 56.3% of them (2,946 of 5,231) against 38.0% (2,672 of 7,024) of notices with no date.

## Trace 3. Donations and research grants → lab and equipment tenders (Viran's own example)

**Verdict: the pattern is real, but only when the money names the thing. As an automatic alarm ("this university got a grant for instruments, so expect an instrument tender") it is DEAD: it fires as often before the grant as after it.** Full detail: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/grants/RESULT.md`.

What was measured:

- **Does the tender say where the money came from? Rarely.** Of 3,059 calls by Finnish universities, universities of applied sciences and research institutes on Hilma since 2020, 145 (4.7%) name a funder; of 765 lab-instrument calls, 35 (4.6%). A foundation or a donation is named in exactly 1. So the link cannot be found from the tender; it has to be made from the money side.
- **Automatic join, same organisation + same instrument class, within 3 years:** of 18 Research Council infrastructure grants (decided mid-2021 to end-2023) that name an instrument class, 8 (44%) were followed by a matching tender — and 10 (56%) had one in the 3 years *before* the grant. Wider cohort: 26 of 46 after, 27 of 46 before. Business Finland grants of 500,000 euros or more: 9 of 29 after, 14 of 29 before. No lift. Big universities buy microscopes and sequencers all the time. (This corrects an earlier figure in `nordic-research-infra.md`, 61% against 35%, which used EU-level tenders only.)
- **The tender names the grant (exact link):** 34 pairs from 23 grants, median lead 345 days (goods and works 447, services 279). Forward: of 53 Research Council infrastructure projects decided mid-2021 to end-2023, 7 were later named in a recipient's tender, median 318 days.
- **Donations announced in the news:** 9 dated announcements were read. 4 were followed by a notice for the same object (6 notices, 17 to 151 days later, median 32.5). 2 were announced only *after* the purchase. 2 of the 4 hits were direct-award notices: the alarm is real but the supplier was already chosen.
- Viran's own example (University of Helsinki, donation January 2024, tender June 2024) could not be identified from public sources in the time available.

Cases:

1. **University of Turku, PET scanner.** Saw: news of 6 Oct 2021 that a foundation gives 5 million euros for a new PET scanner ([news](https://yle.fi/a/3-12130419)). Predicted: a PET scanner purchase by the university within months. Happened: 11 Dec 2021, direct-award notice for a whole-body PET/CT device, 66 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/62246/notice/88110/overview)).
2. **University of Helsinki, veterinary hospital X-ray.** Saw: university news of 22 Jun 2020 that a 100,000-euro donation makes new X-ray equipment possible. Predicted: an X-ray tender. Happened: 20 Nov 2020, call for a direct-digital X-ray system for the veterinary hospital, 151 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/44002/notice/58807/overview)). It is the buyer's only X-ray notice since 2019.
3. **University of Oulu, surface-analysis instrument.** Saw: Research Council infrastructure decision 353233 of 13 Dec 2022 ([decision](https://research.fi/en/results/funding/71135)). Predicted: the instruments named in the project. Happened: 9 Jun 2023, tender for an ambient-pressure X-ray photoelectron spectroscopy setup that prints the decision number, 178 days later ([notice](https://ted.europa.eu/en/notice/-/detail/345526-2023)).
4. **Tampere University, epitaxy system.** Saw: Business Finland decision of 13 Oct 2023 whose text says the project will design and buy an MBE system. Happened: 2 Sep 2024, tender "MBE (Molecular beam epitaxy) system", 325 days later.

What to tune. Fewer false alarms: alert only when the grant or donation text itself names a purchase, or the grant type is investment-only. Fewer misses: read tender attachments (funding is often stated only there), watch foundation grant lists and university donation news directly, and watch the universities' fund entities and property companies as buyers.

Open watch list (decisions already public, tenders expected): in `grants/RESULT.md`, section "Open predictions".

## Trace 4. Market Court annuls an award, then the buyer runs it again

**Verdict: ALIVE, small. Over six years, 110 of 295 annulments (37.3%) were followed by a new call from the same buyer for the same thing within a year, median 117.5 days after the ruling. After a dismissed appeal the like-for-like rate is 2.9%.**

### 2019–2024: every published ruling (1,021 procurement rulings, Finlex)

Source: the Market Court's rulings on Finlex (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2019 … /2024); all 1,462 listed pages returned 200, 1,021 procurement rulings were parsed (7 exist only in Swedish and were skipped). 295 annulled the buyer's decision, 583 dismissed the appeal, 143 ended otherwise. Each ruling has more than 365 days of follow-up. Full detail: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/court/RESULT.md`, numbers in `court/stats.txt`.

| | Within 180 days | Within 365 days | Median days |
|---|---|---|---|
| Automatic rule (same buyer or successor, title match, same CPV), not checked | 57 of 295 (19.3%) | 74 of 295 (25.1%) | 96.5 |
| Rule + every hit read by eye | 64 (21.7%) | 79 (26.8%) | 97 |
| **Final: rule + hand check + reading every ruling the rule missed** | **79 (26.8%)** | **110 (37.3%)** | **117.5** (quarter within 59 days, three quarters within 190; earliest 15, latest 350) |
| **Baseline: dismissed appeals, rule + hand check** | | **17 of 583 (2.9%)** against 64 of 295 (21.7%) for annulments, same method | |

- **The ruling's own words carry the signal.** When the court writes that the buyer must run a new competition: 89 of 188 (47.3%) re-ran within a year. When it orders the evaluation or the award decision redone inside the same competition: 16 of 93 (17.2%).
- Defect in the call documents: 72 of 160 (45.0%); defect elsewhere (evaluation, exclusion, award): 38 of 135 (28.1%).
- 20 of the 110 new calls were national only: a TED watch would not have seen them.
- Medical and lab purchases behave like the rest: original call CPV 33: 6 of 15; CPV 38: 1 of 1. 10 of the 106 distinct new calls are medical or lab.
- A second trigger: dismissed appeals against the buyer's *own cancellation* of a procedure: 9 of 66 (13.6%) were followed by a new call; all other dismissed appeals 8 of 517 (1.5%).
- The automatic rule alone is 86.5% precise (64 true of 74 hits) but finds only 64 of the 110; 31 re-runs were found only by reading, 19 of them because the annulled call was not on Hilma.

Three cases:

1. **Lab instrument, re-run as a national call.** Saw: 10 Dec 2024, ruling MAO:699/2024 annuls a university of applied sciences' purchase of a liquid chromatograph-mass spectrometer ([ruling](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/699)). Predicted: a new LC-MS call from the same buyer within a year. Happened: 6 Feb 2025, 58 days later, same title, CPV 38434560, national only ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/105647/notice/153423/overview)).
2. **Medical supplies, found only by reading.** Saw: 22 May 2020, ruling MAO:227/2020 annuls a South Karelia health authority's purchase of haemodialysis treatment packs and says a new competition is needed ([ruling](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2020/227)). Predicted: a new haemodialysis call. Happened: 16 Aug 2020, 86 days later, "Hemodialyysihoitopaketit", CPV 33181100 ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/39631/notice/52099/overview)). The automatic rule missed it: shortened title, changed CPV.
3. **Same purchase annulled twice.** Saw: 23 May 2019, ruling MAO:254/2019 annuls the City of Rovaniemi's purchase of an oral-health management system ([ruling](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2019/254)). Predicted: a new call. Happened: 27 Jun 2019, 35 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/21258/notice/25168/overview)); that one was annulled too (MAO:514/2020) and a third call followed 105 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/49220/notice/66944/overview)).

A miss for contrast: MAO:340/2024 annulled a wellbeing county's health-care supplies call with a new-competition order; no matching call appeared in the next 365 days.

### 2025–26: the recent check (273 rulings from markkinaoikeus.fi, matched against all of Hilma)

| Rulings (decided up to 31 Aug 2026) | N | New call by the same buyer for the same object afterwards |
|---|---|---|
| Award annulled or correction ordered, automatic rule | 70 | 18 (25.7%); 3 of the 18 were wrong on reading (a sister purchase, a different service, a duplicate) |
| Award annulled, automatic rule + hand-checked TED pairs, each read by eye | 70 | **20 (28.6%)**, of which 3 national-only (never on TED) |
| Baseline: appeal dismissed, automatic rule | 135 | 7 (5.2%) |
| Appeal inadmissible or lapsed, automatic rule | 27 | 2 (7.4%) |

Lead (ruling → new call) for the 20: 12, 31, 62, 70, 71, 74, 74, 75, 83, 91, 97, 114, 119, 121, 141, 151, 159, 184, 216, 217 days; median 94; 17 within 180 days. The same method on 2019–2024 gives 26.8%, so the recent number holds. Scripts `scripts/t4_court.py`, `scripts/t4_union.py`.

Open predictions: 19 annulments of March–November 2026 have no new call yet, among them patient monitors and supplies (MAO:570/2026, 23 Nov 2026, a hospital logistics company), breast prostheses with fitting service (MAO:491/2026, 8 Oct 2026, same buyer) and the life-cycle service of central monitoring equipment (MAO:127/2026, 13 Mar 2026, a wellbeing county). List at the end of `t4/run.log`.

**Misses.** 99 of the 69,321 calls first published in 2019–2024 were such re-runs (0.14%). This is a "second chance" alert for a supplier who lost or skipped the first round, not a pipeline source. Published rulings cover 42–62% of the cases the court resolves in a year; the rest end without a text to read.

**What to tune.** Fewer misses: read each annulment against the buyer's calls of the next 12 months (40 to 60 rulings a year), use the court's description when the old call is not on Hilma, drop the CPV condition when the title match is good, add dismissed appeals against the buyer's own cancellation. Fewer false alarms: alert first on "new competition" rulings (47.3%), treat "redo the evaluation" as low priority (17.2%), cap the window at 365 days, and suppress purchases the buyer repeats every year.

## Trace 5. State and EU project money → the funded body's tender

**Verdict: ALIVE for sports-facility money and for EU-funded equipment projects (thin), DEAD for housing money.** Full detail, scripts and misses: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/subsidies/RESULT.md`.

Rule: when a ministry or an EU funder publishes a list that names a project, expect the funded body to publish a tender whose title names that project within 24 months. Where both ends print a project number, the join is the number.

| Money list (signal) | Projects | Tender naming the project within 24 months | Same test against another municipality (chance) | Median lead |
|---|---|---|---|---|
| Ministry of Education and Culture, 4-year sports-facility financing plan (first listing) | 88 | 29 (33%), 18 of them works | 9 (10%) | 254 days |
| Same ministry, yearly list of granted sports-facility subsidies 2019–24 | 104 | 37 (36%), 24 works | 6 (6%) | 164 days |
| Traficom walking and cycling investment grants 2020–23 | 221 | 13 (6%) | 2 of 215 (1%) | 181 days |
| EU structural fund (EURA 2021) project code, one region's list of funded projects | 120 | 1 (exact code in the notice) | exact | 110 days |
| EU transport fund (CEF) decision of Aug 2020, action number | 5 | 2 actions, 24 tenders quoting the number | exact | first tender 894 and 917 days |
| ARA housing grants with a decision date | 112 | 2 after the decision, 11 **before** it | – | DEAD |
| ARA interest-subsidy loans with a decision date | 170 | 0 after, 15 **before** | – | DEAD |

What the numbers say:

- **Sports facilities work, and the plan beats the grant list.** For 50 of the 104 grants the municipality had already tendered something for the facility before the grant was announced; for the plan that is only 21 of 88. The plan is the earlier and cleaner list. But the law that required the plan was repealed from 1 January 2025: the 2024–2027 plan is the last one, and only the yearly grant list remains public.
- **Misses, from the tender side:** of 38 municipalities that tendered swimming-hall works in 2020–26, 13 had been on a ministry list before; sports halls 12 of 40; ice halls 2 of 34. The lists cover large new builds and full renovations, not repairs.
- **Street and cycling money mostly never becomes a named tender** (193 of 221 projects show no tender naming the route): the work goes into yearly framework contracts.
- **EU-funded equipment is where instruments show up.** 42 distinct EU project codes are quoted in Hilma notices, almost all by universities, universities of applied sciences and vocational colleges buying teaching and research equipment. Of 41 codes first seen 12+ months ago, 14 came back in a later, differently titled tender (median gap 136 days). But buyers rarely print the code: 1 of 120 funded projects on the one regional list tested. Working backwards from tenders that print a code, a dated public announcement of the grant was found for four projects (7 pairs, lead 118–550 days) — proof that the pattern exists, not a hit rate.
- **Housing money is the wrong way round:** ARA decides after the project has been tendered, and publishes the list the following winter.

Cases:

1. **Vantaa, Elmo swimming hall.** Saw: the ministry's financing plan 2023–2026, uploaded 14 Dec 2022, lists the hall. Predicted: Vantaa tenders design and then works. Happened: 16 Jul 2023 call for a construction-management consultant for the new hall, 214 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/90912/notice/133124/overview)).
2. **University of Eastern Finland, electron beam writer.** Saw: regional council news of 30 May 2024 that the university's investment project for an electron beam writer is backed. Predicted: an open tender for the instrument. Happened: 18 Jun 2025, call "Electron Beam Writer" quoting project code A81069, 384 days later.
3. **Kajaani University of Applied Sciences.** Saw: the Kainuu regional council list of 5 Aug 2025 with project A81669 (technology investments, 708,884 euros). Predicted: equipment tenders quoting A81669. Happened: 23 Nov 2025, call for a motion-amplification camera; the notice says the purchase is part of project A81669. 110 days.

What to tune. Fewer misses: add each municipality's property companies as buyers, match the facility name in the description as well as the title, use a 36-month window for plan entries two or more years ahead, and collect every regional council's list of funded projects (only one was done). Fewer false alarms: title-only matching, require the place name where a city has several halls, grants of 700,000 euros or more, drop company applicants (4 hits of 42).

Not checked: ELY centres, Business Finland innovative-procurement funding, later CEF decisions, the national recovery plan's project lists.

## Trace 6a. Hilma's own "planned procurement" entries, then the call

**Verdict: ALIVE but thin. One entry in four is followed by a matching call (one in two with the loose rule); it fires for about 1 call in 100.**

Since January 2024 a buyer can post a *planned procurement* on Hilma (hankintailmoitukset.fi/fi/public/plan/<id>): name, CPV, value range, and the date it plans to publish the call. All 1,296 entries (69 buyers) were pulled from the open API. 333 were edited after first publication. Script `scripts/t6_plans.py`, log `t6/run.log`.

| | Count |
|---|---|
| Entries whose planned date passed 90+ days ago | 925 |
| A matching call by the same buyer was found (strict rule) | 238 (25.7%) |
| … with the loose title rule | 446 (48.2%) |
| Call within ±90 days of the planned date | 188 (20.3%) |
| Call within ±30 days of the planned date | 134 (14.5%) |
| Baseline: a matching call in the 12 months *before* the entry | 31 (3.4%) |
| Median days from entry to call | 96.5 |
| Median slip against the planned date | +5.5 days (quartiles −9 and +51); 27 came more than 30 days early, 77 more than 30 days late |

By buyer the range is wide: Tampereen Infra Oy 29 of 32 (90.6%, median slip 0 days); City of Helsinki 14 of 32 (43.8%); City of Turku 37 of 101 (36.6%); Pohjois-Pohjanmaa wellbeing county 36 of 151 (23.8%); Kela 16 of 92 (17.4%); City of Hämeenlinna 4 of 55 (7.3%). Medical entries: 27 of 113 (23.9%), median lead 211 days.

Misses: of 27,630 calls since July 2024, 278 (1.01%) had a plan entry first; among the 5,533 calls of the 69 buyers that use the feature, 5.02%. Median warning 155.5 days.

Why the hit rate is low: entries are named loosely ("ICT-hankinnat 2025"), bundled or split before the call, and never marked as done. 290 entries (61 medical or lab) are open predictions today: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/t6/plans_open.csv`.

Tune: the loose title rule doubles the hits (25.7% → 48.2%); restricting to buyers with a track record (Tampereen Infra) gives a near-calendar.

## Trace 6b. Buyers' own tender calendars (shared calendar, HUS, Tuomi, Hansel, Sarastia, state property, roads, wellbeing counties)

**Verdict: ALIVE. The strongest new trace in Finland: the buyer itself says what it will tender, about 2.5–4 months before the notice, and for HUS three of four calls were on the list first.** Full detail, per-buyer tables and scripts: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/calendars/RESULT.md`.

Rule: when a buyer lists an object on its tender calendar, expect a call from the same buyer whose title names the same object by the end of the planned window plus 90 days.

Join: HUS rows carry the HUS tender number that Hilma stores inside the notice, and Hansel pages carry the framework number printed in the Hilma title (exact). Everywhere else: same buyer, and the words of the calendar row appear in the call title. The signal date is the Internet Archive capture of the calendar (or the date the page or file states about itself, when earlier). "Chance" = the same rule run for the same buyer one year earlier.

| Calendar | Rows old enough to judge | Call by window end + 90 days | Chance | Median lead | Of the buyer's calls, how many were on the calendar first |
|---|---|---|---|---|---|
| hankintakalenteri.fi (shared calendar, 30 buyers: regional purchasing bodies, cities, 5 wellbeing counties) | 2,256 | 810 (36%) | 98 (4%) | 73.5 days | 1,687 of 5,985 (28%) |
| HUS list of upcoming tenders (monthly spreadsheet) | 321 | 77 (24%) on Hilma within 180 days; 142 (44%) counting HUS's own later "published" sheet | 3 (1%) | 111 days | 112 of 142 (79%) |
| Hansel joint-procurement pages (first seen in pre-study or preparation) | 19 | 12 (63%) within 365 days | 0 of 16 pages first seen already in force | 174.5 days | 23 of 163 (14%) |
| Senaatti (state property) tender calendar | 142 | 32 (23%) | 3 (2%) | 131.5 days | 82 of 342 (24%) |
| Väylävirasto (roads and rail) procurement programme, incl. ELY centres | 981 | 192 (20%) | 30 (3%) | 54.5 days | 102 of 1,094 (9%) |
| Lapland wellbeing county calendar | 443 | 29 (7%) | 1 (0%) | 83 days | 60 of 201 (30%) |

What the numbers say:

- **HUS is the medical one.** The spreadsheet lists every tender in preparation with its internal number, object, category (diagnostics, laboratory, surgery, imaging, intensive care, ICT) and planned contract start. Of 100 HUS medical-device and supply calls (CPV 33) published since late December 2025, 77 had been on an earlier file; lab instruments 5 of 5. Rows on the "in preparation" sheet: 69 of 238 (29%) reached Hilma within 180 days; rows on the "planned" sheet: 8 of 83 (10%), with a median lead of 194 days. Only four monthly files could be recovered, so anything listed and tendered between two files is invisible: fetch it weekly.
- **Buyers differ a lot on the shared calendar.** Sansia (Kuopio region, includes the North Savo wellbeing county) 245 of 407 (60%); Lohja 33 of 63 (52%); Kajaani 26 of 64 (41%); North Karelia purchasing office 382 of 1,103 (35%); the old North Karelia health authority 5 of 125 (4%). A buyer's own history tells you whether to trust its rows.
- **Hit rates are lower bounds.** A reworded title is a miss, mini-competitions inside a dynamic purchasing system are on the calendars but never on Hilma (HUS: 0 of 53), and rows the buyer later removed are still counted. 1,357 shared-calendar rows vanished without a call.
- **Hansel** publishes a prior notice for about half of its frameworks anyway (Trace 2); the page adds the phase (pre-study → preparation → tendering) and covers the other half.

### Second wave: ten more calendars and plans (wellbeing counties and joint purchasing bodies)

Same rule and same chance test; signal date = Internet Archive capture, or the date stored in the file when earlier. Full detail and per-source tuning: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/calendars2/RESULT.md`.

| Calendar or plan | Rows old enough to judge | Call by window end + 90 days | Within a year | Chance | Median lead | Of the buyer's calls, how many were listed first |
|---|---|---|---|---|---|---|
| Tuomi Logistiikka (medical purchasing for Pirkanmaa county and Tampere, incl. the university hospital) | 198 | 87 (44%) | 106 (54%) | 7 | 102 days | 112 of 243 (46%); medical CPV 33: 48 of 112 |
| KuHa Oy (joint purchasing of seven Tampere-region municipalities) | 41 | 19 (46%) | 20 (49%) | 1 | 84 days | 29 of 150 (19%) |
| Sarastia / Numera joint purchases in preparation (2020–22 captures) | 44 | 15 (34%) | 22 (50%) | 1 | 116 days | 22 of 67 (33%) |
| Pohjois-Savo county plan 2026 | 40 | 14 (35%) | 16 (40%) | 4 | 54.5 days | 22 of 279 (8%) |
| Sansia own page (Pohjois-Savo joint purchasing) | 62 | 19 (31%) | 27 (44%) | 7 | 148 days | 63 of 317 (20%); CPV 33: 25 of 86 |
| Varsinais-Suomi county tender plan 2024–25 | 121 | 21 (17%) | 36 (30%) | 4 | 74 days | 25 of 97 (26%) |
| Pirkanmaa county plan 2024–25 | 74 | 11 (15%) | 14 (19%) | 6 | 134 days | 15 of 104 (14%) |
| Keski-Uusimaa county calendar 2022–23 | 33 | 4 (12%) | 5 (15%) | 3 | 47 days | 4 of 11 |
| Keski-Suomi county procurement plan 2024–26 | 180 | 20 (11%) | 28 (16%) | 5 | 210 days | 46 of 189 (24%) |
| Etelä-Pohjanmaa county calendar 2025–26 | 100 | 8 (8%) | 8 (8%) | 0 | 141.5 days | 15 of 95 (16%) |

- **Tuomi Logistiikka is the second medical calendar after HUS.** Its medical and lab rows: 30 of 80 (38%) by window + 90 days, 37 of 80 (46%) within a year, chance 2.
- **A calendar that lists working titles of real tenders converts at 44–46% (Tuomi, KuHa); a yearly county plan that lists product areas converts at 8–17%** under the same title rule. Plans are an early list of what is coming, not a clock.
- In the Varsinais-Suomi plan, rows marked "market dialogue planned" convert twice as often: 17 of 82 (21%) against 4 of 40 (10%).
- Sansia's page states both the current contract end and the planned call quarter: the planned quarter lies a median 138 days before the contract end (75 rows; middle half 109 to 198 days). That is a buyer's own figure for how long before expiry it goes to market.
- **Dead or empty:** KuntaPro, Kuntien Tiera and LHJ Group publish no dated list of upcoming tenders (Tiera runs standing dynamic purchasing systems). Sarastia/Numera after 2022 and Keski-Uusimaa after 2023 are dead for history. Kainuu county (12 rows) and the City of Tampere have a list only live, with no archived history. Pohjois-Pohjanmaa, Satakunta, Kanta-Häme and Länsi-Uusimaa counties: no list found. Istekki posts its calendar as Hilma plan entries (128 of the 1,296 in Trace 6a). The per-buyer pages of the shared calendar repeat the site-wide list (82 new rows only).
- Open predictions from this wave: 364 rows, 162 of them medical or lab: `calendars2/open_predictions.csv`.

Cases:

1. **HUS, immunostaining automation (laboratory).** Saw: the HUS list of 25 Nov 2025 shows tender "HUS 424-2025", an open immunostaining instrument for HUS Diagnostics, in preparation, contract start planned May 2026 ([file](https://www.hus.fi/sites/default/files/2025-11/hus-hankinnat-tulevat-ja-valmistelussa-olevat-kilpailutukset_hus-nettisivut-24.11.2025.xlsx)). Predicted: a HUS call with that number within 180 days. Happened: 24 Mar 2026, 119 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procedure/29656/enotice/44494/)).
2. **Kymenlaakso wellbeing county, mobile C-arm.** Saw: the shared calendar listed "C-kaari liikuteltava" on 12 Apr 2024, window March–September 2024 ([archived calendar](https://web.archive.org/web/20240527022235/http://www.hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat)). Predicted: a call by end of September + 90 days. Happened: 31 Jul 2024, "Liikuteltava C-kaari", 110 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/101494/notice/148145/overview)).
3. **Hansel, mobile devices framework.** Saw: Hansel's page for framework 00725 first captured 19 Nov 2025 in the pre-study phase ([archived page](https://web.archive.org/web/20251119035650/https://www.hansel.fi/yhteishankinnat/mobiilipaatelaitteet-00725/)). Predicted: a Hansel call for 00725 within 365 days. Happened: 5 May 2026, 167 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procedure/32064/enotice/48080/)).
4. **Senaatti, Turku coast-guard base.** Saw: the calendar of 14 Apr 2024 lists the construction contract for Q4 2024 ([archived calendar](https://web.archive.org/web/20240414203944/https://www.senaatti.fi/tietoa-meista/hankinnat/kilpailutuskalenteri/)). Happened: 13 Oct 2024, main contract call, 182 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procedure/9827/enotice/13798/)).

What to tune. Fewer false alarms: keep buyers whose own history is above about 40%, drop one-word rows, for HUS use the "in preparation" sheet and drop dynamic-purchasing mini-competitions, for Hansel act from the preparation phase. Fewer misses: crawl the calendars weekly instead of relying on the archive, accept a looser word match, map joint purchasing bodies to their member buyers, and poll the lists that exist only live (Kainuu county, City of Tampere).

Open predictions: 527 calendar rows whose window is open and that have no call yet (HUS 148, shared calendar 221, Väylävirasto 94, Senaatti 34, Hansel 20, Lapland 10): `calendars/open_predictions.csv`.

## The pair file

`w3-finland-deep-pairs.csv`: **1,959 pairs, 294 buyers, 353 of them medical devices, medical supplies or lab instruments.** Every row has a signal that was public on date S with its URL, a call published on a later date T with its URL, and the join (exact identifier or the one-sentence rule). Both ends were fetched today: tenders through the Hilma notice API (or the TED search API), where the publication date had to match; signal pages had to return HTTP 200. Rows from the helper runs were fetched a second time by this lane (`scripts/verify_sub.py`) and dropped when either end failed. Tender dates are first publications.

| Trace | Pairs | Medical or lab | Median lead, days | Range |
|---|---|---|---|---|
| 1. Contract end date + options (incl. a county contract register) | 83 | 21 | 1408 | 79 to 2,166 |
| 2. Consultation or prior notice | 95 | 36 | 93 | 30 to 620 |
| 3. Grant or donation | 42 | 19 | 315.5 | 14 to 2,094 |
| 4. Court annulment | 126 | 12 | 110.5 | 12 to 350 |
| 5. State or EU project money | 126 | 3 | 288.5 | 4 to 2,219 |
| 6a. Hilma plan entry | 45 | 13 | 138 | 23 to 619 |
| 6b. Buyer calendar | 1,442 | 249 | 91 | 1 to 1,090 |

Sectors by CPV division of the call (rows where the division is recorded): construction works 45, medical 33, health and social services 85, architecture and engineering 71, transport 60, repair and maintenance 50, business services 79, waste and cleaning 90, vehicles 34, IT services 72, lab and measuring 38, software 48 and 25 more. Traces 1, 2 and 6a hold a sample of the full pair lists (`t1/pairs_all_all_succ.csv`, `t2/pairs_all.csv`, `t6/plans_pairs_all.csv` under the work folder), picked to spread across sectors with medical first.

## Limits of this page

- "A call follows" depends on the title rule; it misses about 1 true pair in 5 (calibration at the top), so hit rates are floors and "no trace" shares are ceilings.
- Trace 1 uses the contract term written in the call notice, not the award notice. The start date is estimated when the call gives only a length.
- Trace 2 covers Hilma only. Consultations that buyers run on their own sites were not measured.
- Trace 3: Viran's own example (a University of Helsinki donation in January 2024 and a tender in June 2024) could not be identified from public sources.
- Trace 4 signal date is the date of the ruling; the delay until the text is online was not measured. About half of resolved cases have no published ruling.
- Trace 6b history comes from Internet Archive captures, so a row listed and tendered between two captures is invisible, and the signal date is the capture date, later than the true first listing. KuntaPro, Kuntien Tiera and LHJ Group publish no dated list of upcoming tenders that we could find; Hansel and Sarastia are measured; the Kainuu county and City of Tampere lists exist only live, with no history to score.
- Municipal board decisions, budgets and council streams belong to other lanes and are not here.
- Organisations only: no personal names or e-mail addresses are in this page or in the pair file.
