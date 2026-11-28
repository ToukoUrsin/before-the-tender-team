# The Signal Lab: one bench for every idea

Updated 28 Nov 2026 18:05 UTC. Page: `hackathon/lab/site/index.html`. Bench: `python3 lab/bench.py SIGNAL.json`. Differences from earlier figures: `hackathon/lab/DIFFS.md`.

**So far: 110 ideas scored under one definition. 9 proven, 76 partial, 25 dead.** Tender side: 4,720,359 notices (2,120,847 tender calls), 2021-01-04 to 2026-11-27, TED plus Viran's dataset.

## The bench in plain language

**What goes in.** A list of dated events (date, organisation, a code if there is one, a link) and one sentence: "if we see this, expect that kind of tender within N days". Nothing else. The format is in `lab/SCHEMA.md`.

**What comes out.** A card with the same items for every idea:
- how many signals could be scored, and how often a matching tender followed, with a 95% interval;
- the same organisations on 20 random days each (days whose window would overlap the signal's own window are left out, because they would count the very tender the signal predicts), and five matched organisations without the signal on the same days, and the lift over both;
- how early: the spread of days from signal to tender;
- how much of the real demand it sees: the share of in-scope tenders that had a signal before them, and the count it missed;
- a tuning table: one knob at cautious, balanced and wide, with predictions, share that came true and share of tenders caught at each;
- an out-of-time check, a leakage check, and five examples as "what we saw, what we predicted, what happened", with both links;
- a verdict: PROVEN, PARTIAL or DEAD.

**Why it can be trusted.**
- One definition of a hit for everything: a tender call that is a different document, not the same procedure, published strictly after the signal, inside the window, tied by the exact code or by the same organisation and the rule's filter. Award notices and the signal's own procedure never count.
- The thresholds are fixed at the top of the code: at least 30 scoreable signals; lower end of the hit-rate interval at 10%; lift of 1.5 over random days and over matched organisations, with the interval above 1.2; at most 10% of linked signals not ahead of the tender; median lead of 30 days; after the cut date the hit rate keeps at least 50% of its earlier level.
- DEAD is also fixed: the lift interval lies below 1.5 and includes 1; or these bodies publish such a tender on 67% of random days anyway; or more than 50% of linked signals come after their tender.
- The rule and its knob are read from the file and never fitted to the outcome. The random days are seeded, so the same file gives the same card.
- Only complete lists get a hit rate. A list of pairs someone already matched is marked as such and cannot pass.
- A date that is an estimate is scored at the latest day it can have become public. A file that does not state that margin fails a check.
- It says when it cannot judge. A window so long that no random day fits beside it in the tender history gets no baseline and cannot pass; the card says so and the tuning table shows the shorter window that can be compared.
- Known limit, and its guard. Random days come from other periods than the signal, so a buyer whose publishing grew over the years, or whose name changed, gets a random-day rate that is too low. That is why there is a second baseline from the same days (matched organisations without the signal) and why a rule must beat both.
- It kills our own claims. 25 of 110 come out dead, among them the cyber-attack rule the film quoted. Every difference from the earlier write-up is listed in DIFFS.md.

**How to tune.** Every card names one knob and says which way to turn it. For fewer false alarms, take the cautious row: fewer predictions, a larger share comes true. For fewer misses, take the wide row: more tenders caught, more predictions that stay open. The page has a slider per rule that moves the three numbers.

**Finding ideas.** `lab/find.py` proposes candidates two ways and writes them as signal files the bench can score: code shapes that repeat in tender text (how the Italian project code was found), and for a buyer type and country, who must fund, approve or schedule a purchase and whether they publish it. Results are in the section "The finder" below.

**Testing a new idea.** `python3 lab/test_idea.py "If a university gets a grant, expect a lab equipment call (CPV 38) within 12 months" events.csv` turns a sentence and a list (date, organisation, link) into a signal file, runs the bench and prints the card. `lab/INTEGRATE.md` says how the same thing becomes the chat command "test: IDEA" in Tender Watch.

## Seven fresh ideas, end to end

Ideas 1 and 2 are Viran's from the brief, 3 to 5 are ideas a supplier might suggest, and the rest came up on the call of 28 November. Each was scored as first written. Where a tighter variant was added after the first card, the text says so and both cards are kept.

### 1. Contract end dates, with and without option periods (Viran's idea 1): PARTIAL, one variant PROVEN

Signal: a TED award notice that states one clear end date. Prediction: the same buyer publishes a new call in the same CPV class (4 digits) around that date. The knob is which contracts count: only those that say no renewal, also those that say nothing, or also those with renewals allowed.

**What the bench found.** As first written the rule is weak: 71% of end dates without option periods are followed by a call from the same buyer in the same class, but so are 60% of random days (lift 1.18). With option periods, counted from the base end date, it is dead: 39% against 37%. After that first card we tightened the rule to the same title start and to contracts that state no renewal; both cards are kept. The tight version passes every threshold: from 6 months before to 2 months after the end date, 32% of 1,119 against 21% on random days (lift 1.52), and it holds on awards published after the cut date. The tuning table answers the false-alarm question: 4 months before to 1 month after gives lift 1.71 on fewer calls, 12 months before gives 1.34. So an option period kills the signal, buyer and class alone are too coarse, and the same object near a stated end date is a rule to act on.

**Rule.** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date.

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 1.14 to 1.22) over a baseline of 59%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 12,000 in the file, 4,277 scoreable (2023-06-19 to 2026-11-27) |
| A matching tender followed | 70%: 2,980 of 4,277 (95% interval 68% to 71%) |
| Same organisations on random days | 59%, lift 1.18 (1.14 to 1.22) |
| Matched organisations without the signal, same days | 18%, lift 3.79 (3.55 to 4.05) |
| Same organisations, same length of time before the signal | 68% |
| Lead time | median 153 d; 10% within 8 d, 90% within 401 d; 77% give 30 days or more |
| Real in-scope tenders caught | 7%: 35,564 of 541,665, so 506,101 missed |
| Out of time | cut 2025-04-30: before 72% of 2,994, after 64% of 1,283: holds |
| Leakage | 0.3% of linked signals not ahead of their tender; 8% of hits come within 7 days |

**What to turn: which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods.** Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | no renewal | 2,040 | 70% (1,432) | 2.2% | 148 d | 1.21 (1.15 to 1.27) |
| balanced | no renewal + not stated | 4,277 | 70% (2,980) | 7% | 153 d | 1.18 (1.14 to 1.22) |
| wide | no renewal + not stated + renewals allowed | 6,148 | 60% (3,713) | 8% | 160 d | 1.16 (1.13 to 1.20) |

- **Saw** 2024-05-15, Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP: [Award notice: Sprzedaż energii elektrycznej dla SPSK. Term 12 months, ends 2025-06-01; not stated.](https://ted.europa.eu/en/notice/-/detail/285096-2024). **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2025-08- **Happened** 2025-02-24, +285 days: [Sprzedaż energii elektrycznej dla SPSK w Otwocku](https://ted.europa.eu/en/notice/-/detail/120120-2025).
- **Saw** 2024-09-27, СТОЛИЧНА ОБЩИНА: [Award notice: Доставка на специализирана храна (смески и гранули) за екзотични животни за нуждите на ОП "Зоологическа градина - София". Term](https://ted.europa.eu/en/notice/-/detail/583299-2024). **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2025-12- **Happened** 2024-10-31, +34 days: [Доставка на гранулирана храна за възрастни и малки /до 4 м. възраст/ кучета настанени в обектите на ОП „Екоравновесие“ п](https://ted.europa.eu/en/notice/-/detail/664178-2024).
- **Saw** 2025-03-31, Spitalul Clinic de Urgenta Bagdasar-Arseni: [Award notice: STIMULATOARE CARDIACE. Term 24 months, ends 2026-08-22; no renewal.](https://ted.europa.eu/en/notice/-/detail/205407-2025). **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2026-11- **Happened** 2026-05-06, +401 days: [MATERIALE SPECIFICE PROCEDURILOR DE DIAGNOSTIC ŞI TRATAMENT ÎN CARDIOLOGIA INTERVENŢIONALĂ](https://ted.europa.eu/en/notice/-/detail/310637-2026).

Run it: `python3 lab/bench.py lab/signals/fresh/contract-end-date.json`. Full card: `lab/cards/contract-end-date.md`.

Variants of the same idea:

| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| contract-end-date | re-tender | org | 4,277 | 70% (68% to 71%) | 59% | 1.18 | 153 d | 7% | **PARTIAL** | beats the same organisations on random days |
| contract-end-same-object-timing | re-tender | org | 1,119 | 32% (30% to 35%) | 21% | 1.52 | 258 d | 0.7% | **PROVEN** | passes every fixed threshold |
| contract-end-no-options | re-tender | org | 2,549 | 71% (69% to 72%) | 60% | 1.18 | 146 d | 9% | **PARTIAL** | beats the same organisations on random days |
| contract-end-options-base-date | re-tender | org | 2,311 | 39% (37% to 41%) | 37% | 1.06 | 197 d | 4% | **DEAD** | no better than the same organisations on a random day |
| contract-end-same-object | re-tender | org | 1,052 | 36% (34% to 39%) | 27% | 1.33 | 229 d | 0.8% | **PARTIAL** | beats the same organisations on random days |
| contract-end-options-final-date | re-tender | org | 169 | 63% (56% to 70%) | 58% | 1.09 | 402 d | 0.8% | **DEAD** | no better than the same organisations on a random day |
| contract-end-date-medical-lab | re-tender | org | 4,665 | 88% (87% to 89%) | 79% | 1.11 | 77 d | 15% | **DEAD** | these organisations publish such a tender anyway |

### 2. A donation or large grant to a university, then a lab or building tender (Viran's idea 2): DEAD, one variant PARTIAL

Signal: a foundation or research council announces a large grant to a named university. Prediction: that university publishes a laboratory-equipment or building call within the window.

**What the bench found.** Dead at the level we can test it. A university that receives a large grant does publish a lab-equipment call afterwards (98% of 65), but it publishes one after 98% of random days as well. The same holds for every funder tried, from a Finnish and a Danish foundation to the European Research Council (82% against 81%). For building calls the base is lower (56%); 65 Finnish grants are too few to rule the idea out (lift 1.15, partial), and the Danish building card is dead. To revive it the grant would need a code or an object the tender repeats; a named organisation is not enough.

**Rule.** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced.

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.95 to 1.05, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 98% of random days are followed by one inside the window, so the best possible lift is 1.02 and the measured one is 1.00

| | |
|---|---|
| Signals | 132 in the file, 65 scoreable (2023-04-06 to 2025-12-17) |
| A matching tender followed | 98%: 64 of 65 (95% interval 92% to 100%) |
| Same organisations on random days | 98%, lift 1.00 (0.95 to 1.05) |
| Matched organisations without the signal, same days | 52%, lift 1.88 (1.49 to 2.38) |
| Same organisations, same length of time before the signal | 97% |
| Lead time | median 78 d; 10% within 35 d, 90% within 251 d; 100% give 30 days or more |
| Real in-scope tenders caught | 43%: 362 of 842, so 480 missed |
| Out of time | cut 2024-10-04: before 100% of 45, after 95% of 20: does not hold |
| Leakage | 0% of linked signals not ahead of their tender; 0% of hits come within 7 days |

**What to turn: smallest grant we act on (EUR).** Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | smallest grant we act on (EUR) | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | EUR 1,000,000 or more | 25 | 96% (24) | 37% | 72 d | 0.98 (0.87 to 1.10) |
| balanced | EUR 500,000 or more | 65 | 98% (64) | 43% | 78 d | 1.00 (0.95 to 1.05) |
| wide | EUR 100,000 or more | 105 | 98% (103) | 45% | 74 d | 1.00 (0.96 to 1.04) |

- **Saw** 2023-10-10, Helsingin yliopisto: [Jane and Aatos Erkko Foundation grant (medicine): Extracellular Matrix Microenvironment in Breast Cancer Initiation. 3 years.](https://jaes.fi/tiedotteet/ennatysmaara-avustuksia-riskipitoisille-proof-of-concept-hankkeille/). **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for lab **Happened** 2024-02-23, +136 days: [Two Photon polymerization laser micro 3D bio-printer](https://ted.europa.eu/en/notice/-/detail/113277-2024).
- **Saw** 2023-12-19, Åbo Akademi: [Jane and Aatos Erkko Foundation grant (technology): The next generation biohybrid systems for photosynthetic fuels and chemicals production.](https://jaes.fi/tiedotteet/32-miljoonaa-euroa-tieteelle-ja-taiteelle-vuonna-2023/). **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for lab **Happened** 2024-07-23, +217 days: [High-precision printing system](https://ted.europa.eu/en/notice/-/detail/440563-2024).
- **Saw** 2024-06-11, Tampereen korkeakoulusäätiö sr: [Jane and Aatos Erkko Foundation grant (medicine): EVIL-AI (”evil eye”) – The identification and the mitigation of the negative effects of Ar](https://jaes.fi/tiedotteet/merkittava-avustuskokonaisuussuomalaiselle-musiikkikoulutukselle/). **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for lab **Happened** 2024-08-26, +76 days: [Flip-chip bonder](https://ted.europa.eu/en/notice/-/detail/509783-2024).

Run it: `python3 lab/bench.py lab/signals/fresh/fi-erkko-grants-equipment.json`. Full card: `lab/cards/fi-erkko-grants-equipment.md`.

Variants of the same idea:

| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| fi-erkko-grants-equipment | new demand | org | 65 | 98% (92% to 100%) | 98% | 1.00 | 78 d | 43% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| fi-erkko-grants-building | new demand | org | 65 | 65% (52% to 75%) | 56% | 1.15 | 202 d | 64% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal |
| dk-nnf-grants-equipment | new demand | org | 126 | 98% (94% to 100%) | 98% | 1.00 | 9 d | 99% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| dk-nnf-grants-building | new demand | org | 126 | 98% (94% to 100%) | 95% | 1.03 | 182 d | 100% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| se-kaw-project-grants-equipment | new demand | org | 30 | 97% (83% to 99%) | 97% | 1.00 | 42 d | 61% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| de-excellence-clusters-equipment | new demand | org | 79 | 96% (89% to 99%) | 91% | 1.06 | 97 d | 75% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| fi-research-council-grants-equipment | new demand | org | 669 | 97% (95% to 98%) | 95% | 1.02 | 83 d | 45% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| eu-erc-grants-instruments | new demand | org | 1,122 | 82% (79% to 84%) | 81% | 1.01 | 39 d | 45% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |

### 3. The buyer asks the market before it buys (Supplier idea 3): PROVEN

Signal: a preliminary market consultation notice on TED (a notice type that exists since March 2025). Prediction: the same buyer publishes a call in the same CPV group.

**What the bench found.** Proven. 65% of 753 consultations are followed by a call in the same class within a year, against 40% of random days: lift 1.62, median lead 86 days. At 180 days the hit rate is 53% and the lift 1.66. On the first run the lift read 1.44, because random days could fall inside the consultation's own year and count the very call it predicts; the bench change is logged in lab/STATUS.md (17:35).

**Rule.** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days.

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2,513 in the file, 753 scoreable (2025-03-24 to 2026-11-27) |
| A matching tender followed | 65%: 492 of 753 (95% interval 62% to 69%) |
| Same organisations on random days | 40%, lift 1.62 (1.46 to 1.79) |
| Matched organisations without the signal, same days | 27%, lift 2.43 (2.14 to 2.77) |
| Same organisations, same length of time before the signal | 48% |
| Lead time | median 86 d; 10% within 7 d, 90% within 241 d; 74% give 30 days or more |
| Real in-scope tenders caught | 12%: 4,447 of 36,229, so 31,782 missed |
| Out of time | cut 2025-10-09: before 64% of 529, after 68% of 224: holds |
| Leakage | 0% of linked signals not ahead of their tender; 9% of hits come within 7 days |

**What to turn: how long we wait for the call.** Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | how long we wait for the call | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | 0 to 180 days | 1,569 | 53% (837) | 10% | 56 d | 1.66 (1.53 to 1.81) |
| balanced | 0 to 365 days | 753 | 65% (492) | 12% | 86 d | 1.62 (1.46 to 1.79) |
| wide | 0 to 540 days | 187 | 66% (124) | 13% | 107 d | 1.44 (1.19 to 1.73) |

- **Saw** 2025-09-16, Gemeente Almere: [Market consultation: Reinigen en onderhoud daken](https://ted.europa.eu/en/notice/-/detail/604156-2025). **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-09-16. **Happened** 2025-12-11, +86 days: [Deelscootmobielen voor Buurtmobiel Almere](https://ted.europa.eu/en/notice/-/detail/822537-2025).
- **Saw** 2025-10-07, Poliisihallitus: [Market consultation: Markkinakartoitus: UAS- laitteiden hankinta](https://ted.europa.eu/en/notice/-/detail/654750-2025). **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-10-07. **Happened** 2026-03-17, +161 days: [UAS- laitteet puitejärjestely](https://ted.europa.eu/en/notice/-/detail/182662-2026).
- **Saw** 2025-10-20, Dienstencentrum voor de Rechtspraak: [Market consultation: Duurzame Geschenken](https://ted.europa.eu/en/notice/-/detail/688051-2025). **Predicted** If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. Window closes 2026-10-20. **Happened** 2026-06-17, +240 days: [Duurzame Geschenken](https://ted.europa.eu/en/notice/-/detail/415752-2026).

Run it: `python3 lab/bench.py lab/signals/fresh/market-consultation-notices.json`. Full card: `lab/cards/market-consultation-notices.md`.

### 4. Service contracts come back every four years (Supplier idea 4): DEAD

Signal: a service call published four years ago. Prediction: the same buyer publishes a call in the same CPV class within six months either side of the fourth anniversary. What every sales team assumes.

**What the bench found.** Dead. 37% of 4,305 service calls are followed by a call in the same class around the fourth anniversary, and 40% of random days are too (lift 0.93). The four-year cycle every sales team assumes is not in the data at buyer and class level.

**Rule.** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary.

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.89 to 0.99, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 6,000 in the file, 4,305 scoreable (2021-01-04 to 2022-11-30) |
| A matching tender followed | 37%: 1,607 of 4,305 (95% interval 36% to 39%) |
| Same organisations on random days | 40%, lift 0.93 (0.89 to 0.99) |
| Matched organisations without the signal, same days | 15%, lift 2.57 (2.37 to 2.79) |
| Same organisations, same length of time before the signal | 45% |
| Lead time | median 1385 d; 10% within 1288 d, 90% within 1546 d; 100% give 30 days or more |
| Real in-scope tenders caught | 2.4%: 14,737 of 615,459, so 600,722 missed |
| Out of time | cut 2022-01-10: before 37% of 3,018, after 39% of 1,287: does not hold |
| Leakage | 0% of linked signals not ahead of their tender; 0% of hits come within 7 days |

**What to turn: how far around the anniversary we look.** Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | how far around the anniversary we look | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | -90 to 90 days | 5,112 | 29% (1,465) | 1.5% | 1428 d | 1.00 (0.94 to 1.07) |
| balanced | -180 to 180 days | 4,305 | 37% (1,607) | 2.4% | 1385 d | 0.93 (0.89 to 0.99) |
| wide | -365 to 365 days | 2,706 | 46% (1,258) | 4% | 1263 d | 0.86 (0.82 to 0.91) |

- **Saw** 2021-03-26, Município da Amadora: [Service call: Concurso Público com publicação de anuncio no JOUE para aquisição de serviços de licenciamento de software Microsoft](https://ted.europa.eu/en/notice/-/detail/151098-2021). **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2025-09-22. **Happened** 2025-01-09, +1385 days: [Concurso público com publicação de anúncio no JOUE para aquisição de serviços de licenciamento de software Microsoft, po](https://ted.europa.eu/en/notice/-/detail/11295-2025).
- **Saw** 2021-11-22, Polska Grupa Górnicza S.A.: [Service call: Remont kombajnu chodnikowego MR 340X Ex-S dla potrzeb Polskiej Grupy Górniczej S.A. Oddział KWK ROW Ruch Marcel](https://ted.europa.eu/en/notice/-/detail/596085-2021). **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2026-05-21. **Happened** 2025-06-02, +1288 days: [Remont podzespołów przenośników taśmowych dla Oddziałów PGG S.A.](https://ted.europa.eu/en/notice/-/detail/351440-2025).
- **Saw** 2022-01-28, meteo france: [Service call: entretien des espaces verts des parcs météorologiques de cinq zones d'observation de Météo-France](https://ted.europa.eu/en/notice/-/detail/48435-2022). **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2026-07-27. **Happened** 2026-02-02, +1466 days: [Entretien des espaces verts des parcs météorologiques sur les six zones d’Observation métropolitaines (hors Corse) de Mé](https://ted.europa.eu/en/notice/-/detail/72881-2026).

Run it: `python3 lab/bench.py lab/signals/fresh/four-year-anniversary-service-calls.json`. Full card: `lab/cards/four-year-anniversary-service-calls.md`.

### 5. A hospital building tender, then the imaging tender (Supplier idea 5 (construction)): PARTIAL

Signal: a call for hospital building works (CPV 45215). Prediction: the same buyer publishes an imaging-equipment call (CPV 3311) within two years. Construction is the sector Viran named next after medical.

**What the bench found.** Not at buyer level. 31% of 6,155 hospital building calls are followed by an imaging call from the same buyer within two years, against 28% on random days (lift 1.11), and matched buyers without a building call publish one more often. Buyers that build hospitals buy imaging all the time; the building call does not say when. The construction lane's sharper version names the building (Finland, all sectors): 12% of the 458 buildings old enough to score get a fit-out call that repeats the name within 36 months. That window is too long to compare with random days in a six-year tender history, so the bench gives no lift and the card stays partial; within 18 months it is 8% against 4% (lift 2.00).

**Rule.** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days.

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.11 (95% interval 1.05 to 1.19) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.67 (95% interval 0.64 to 0.70) over a baseline of 47%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-02-26: before 32% (1360 of 4310), after 31% (576 of 1845))

| | |
|---|---|
| Signals | 8,823 in the file, 6,155 scoreable (2021-01-04 to 2025-11-27) |
| A matching tender followed | 31%: 1,936 of 6,155 (95% interval 30% to 33%) |
| Same organisations on random days | 28%, lift 1.11 (1.05 to 1.19) |
| Matched organisations without the signal, same days | 47%, lift 0.67 (0.64 to 0.70) |
| Same organisations, same length of time before the signal | 30% |
| Lead time | median 148 d; 10% within 13 d, 90% within 481 d; 82% give 30 days or more |
| Real in-scope tenders caught | 62%: 4,604 of 7,413, so 2,809 missed |
| Out of time | cut 2024-02-26: before 32% of 4,310, after 31% of 1,845: does not hold |
| Leakage | 0.8% of linked signals not ahead of their tender; 4% of hits come within 7 days |

**What to turn: how long we wait for the equipment call.** Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | how long we wait for the equipment call | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | 0 to 365 days | 8,823 | 28% (2,435) | 47% | 88 d | 1.11 (1.06 to 1.17) |
| balanced | 0 to 730 days | 6,155 | 31% (1,936) | 62% | 148 d | 1.11 (1.05 to 1.19) |
| wide | 0 to 1095 days | 3,788 | 34% (1,293) | 70% | 220 d | n/a |

- **Saw** 2021-10-12, Secretaria General del Servicio de Salud de Castilla-La Mancha: [Health building works: Obras de construcción del nuevo Hospital de Puertollano](https://ted.europa.eu/en/notice/-/detail/515352-2021). **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2023-10-12. **Happened** 2022-03-09, +148 days: [Adquisición, instalación, mantenimiento y puesta en marcha de 37 arcos quirúrgicos con destino a los distintos hospitale](https://ted.europa.eu/en/notice/-/detail/123894-2022).
- **Saw** 2022-10-28, Kliniken HochFranken: [Health building works: Sterilisatoren, Reinigungs- und Desinfektionsgeräte, Zentrale Dosiermittelanlage](https://ted.europa.eu/en/notice/-/detail/593230-2022). **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2024-10-27. **Happened** 2023-09-08, +315 days: [Radiologische Großgeräte](https://ted.europa.eu/en/notice/-/detail/539747-2023).
- **Saw** 2022-12-16, Gesundheitszentrum Wetterau gGmbH: [Health building works: Hochwaldkrankenhaus Bad Nauheim 4. Bauabschnitt Umbau Labor u. Radiologie: Dachabdichtungsarbeiten](https://ted.europa.eu/en/notice/-/detail/701104-2022). **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2024-12-15. **Happened** 2023-02-03, +49 days: [Hochwaldkrankenhaus Bad Nauheim 4. Bauabschnitt Umbau Labor u. Radiologie: Angiographieanlage](https://ted.europa.eu/en/notice/-/detail/70350-2023).

Run it: `python3 lab/bench.py lab/signals/fresh/hospital-building-works-then-imaging.json`. Full card: `lab/cards/hospital-building-works-then-imaging.md`.

Variants of the same idea:

| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| hospital-building-works-then-imaging | new demand | org | 6,155 | 31% (30% to 33%) | 28% | 1.11 | 148 d | 62% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| fi-construction-chain-fit-out | new demand | org | 458 | 12% (10% to 16%) | n/a | n/a | 340 d | 5% | **PARTIAL** | hit rate; beats the same organisations on random days |

### 6. A cancelled tender comes back (Viran's ask on the call): PARTIAL

Signal: a TED result notice in which no lot got a winner. Prediction: the same buyer publishes a new call in the same CPV class. Three strengths of the link: same title start (strict), any call in the class (loose), and medical only. The earlier no-winner trace on Viran's own sample is the card winners-curse-no-winner.

**What the bench found.** The need does come back. With the same title start, 32% of 3,000 failed tenders are followed by a new call within 180 days, against 10% on random days (lift 3.33); within 90 days the lift is 4.13. The title rule was added after the first card (same buyer and class only: 58% against 34%, lift 1.73); both are kept. It misses PROVEN on one threshold: the new call comes a median 25 days after the result notice, and the bench asks for 30. For a supplier that is still the notice to watch: the buyer, the object and the budget problem are all known. The cancellations lane measured the same thing on all 82,033 notices with a stricter title rule (27% back within a year against 5.8% after a normal award): signals/proof/w3-cancellations.md.

**Rule.** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.

**Verdict: PARTIAL.** fails: lead time (median 25.0 days (need 30))

| | |
|---|---|
| Signals | 3,000 in the file, 3,000 scoreable (2025-01-02 to 2025-09-19) |
| A matching tender followed | 32%: 954 of 3,000 (95% interval 30% to 33%) |
| Same organisations on random days | 10%, lift 3.33 (2.95 to 3.76) |
| Matched organisations without the signal, same days | 0.5%, lift 57.85 (35.65 to 93.87) |
| Same organisations, same length of time before the signal | 25% |
| Lead time | median 25 d; 10% within 3 d, 90% within 115 d; 46% give 30 days or more |
| Real in-scope tenders caught | 1.1%: 2,175 of 198,832, so 196,657 missed |
| Out of time | cut 2025-06-25: before 32% of 2,124, after 31% of 876: holds |
| Leakage | 1.0% of linked signals not ahead of their tender; 19% of hits come within 7 days |

**What to turn: how long we wait for the new call.** Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | how long we wait for the new call | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | 0 to 90 days | 3,000 | 26% (780) | 0.7% | 18 d | 4.13 (3.55 to 4.80) |
| balanced | 0 to 180 days | 3,000 | 32% (954) | 1.1% | 25 d | 3.33 (2.95 to 3.76) |
| wide | 0 to 365 days | 3,000 | 36% (1,092) | 1.7% | 34 d | 2.60 (2.35 to 2.87) |

- **Saw** 2025-03-24, MUNICIPIUL MOTRU: [Result notice with no winner: ACHIZIȚIA DE DOTĂRI PENTRU ȘCOLILE DIN MUNICIPIUL MOTRU ÎN CADRUL PROIECTULUI „DOTAREA CU MOBILIER, MATERIALE ](https://ted.europa.eu/en/notice/-/detail/189007-2025). **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-09-2 **Happened** 2025-05-27, +64 days: [ACHIZIȚIA DE DOTĂRI PENTRU ȘCOLILE DIN MUNICIPIUL MOTRU ÎN CADRUL PROIECTULUI „DOTAREA CU MOBILIER, MATERIALE DIDACTICE ](https://ted.europa.eu/en/notice/-/detail/342107-2025).
- **Saw** 2025-05-14, Uniwersytecki Szpital Dziecięcy w Lublinie: [Result notice with no winner: Postępowanie o udzielenie zamówienia publicznego prowadzone w trybie z wolnej ręki na dostawę materiałów dla D](https://ted.europa.eu/en/notice/-/detail/308001-2025). **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-1 **Happened** 2025-09-05, +114 days: [Postępowanie o udzielenie zamówienia publicznego w trybie przetargu nieograniczonego na dostawę odczynników dla Działu D](https://ted.europa.eu/en/notice/-/detail/581135-2025).
- **Saw** 2025-05-30, Národný ústav tuberkulózy, pľúcnych chorôb a hrudníkovej chirurgie Vyšné Hágy: [Result notice with no winner: Diagnostické súpravy - EIA testy](https://ted.europa.eu/en/notice/-/detail/347978-2025). **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-2 **Happened** 2025-06-02, +3 days: [Diagnostické súpravy - EIA testy I](https://ted.europa.eu/en/notice/-/detail/352002-2025).

Run it: `python3 lab/bench.py lab/signals/fresh/cancelled-tenders-same-object.json`. Full card: `lab/cards/cancelled-tenders-same-object.md`.

Variants of the same idea:

| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| cancelled-tenders-same-object | re-tender | org | 3,000 | 32% (30% to 33%) | 10% | 3.33 | 25 d | 1.1% | **PARTIAL** | lead time |
| cancelled-tenders | re-tender | org | 6,000 | 58% (57% to 59%) | 34% | 1.73 | 21 d | 8% | **PARTIAL** | lead time |
| cancelled-tenders-medical | re-tender | org | 6,959 | 77% (76% to 78%) | 60% | 1.28 | 17 d | 18% | **PARTIAL** | beats the same organisations on random days; lead time |

### 7. The buyer announces its plan in a prior information notice (Supplier idea 7): PROVEN

Signal: a TED prior information or planning notice. Prediction: the same buyer publishes a call in the same CPV class within a year. The official early-warning channel, tested like any other idea.

**What the bench found.** Proven across sectors: 74% of 6,000 prior notices are followed by a call in the same class within a year, against 42% on random days (lift 1.76); at 180 days the lift is 2.00. The warning is short: half the calls come within 42 days. In medical and laboratory classes it is partial: those buyers publish in their class so often (65% of random days) that the notice adds less (lift 1.29), and half the calls come within 24 days.

**Rule.** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days.

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6,000 in the file, 6,000 scoreable (2024-01-02 to 2025-11-27) |
| A matching tender followed | 74%: 4,450 of 6,000 (95% interval 73% to 75%) |
| Same organisations on random days | 42%, lift 1.76 (1.71 to 1.82) |
| Matched organisations without the signal, same days | 18%, lift 4.20 (3.96 to 4.44) |
| Same organisations, same length of time before the signal | 51% |
| Lead time | median 42 d; 10% within 4 d, 90% within 189 d; 61% give 30 days or more |
| Real in-scope tenders caught | 12%: 23,801 of 203,237, so 179,436 missed |
| Out of time | cut 2025-03-31: before 74% of 4,201, after 75% of 1,799: holds |
| Leakage | 0% of linked signals not ahead of their tender; 15% of hits come within 7 days |

**What to turn: how long we wait for the call.** Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | how long we wait for the call | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |
|---|---|---|---|---|---|---|
| cautious | 0 to 180 days | 6,000 | 66% (3,965) | 8% | 36 d | 2.00 (1.92 to 2.08) |
| balanced | 0 to 365 days | 6,000 | 74% (4,450) | 12% | 42 d | 1.76 (1.71 to 1.82) |
| wide | 0 to 540 days | 4,718 | 78% (3,657) | 14% | 46 d | 1.64 (1.59 to 1.70) |

- **Saw** 2024-03-07, Administración de Infraestructuras Ferroviarias: [Prior information notice (pin-rtl): SUMINISTRO ELECTRICO PARA ALIMENTACIÓN DE NUEVA SUBESTACIÓN DE TRACCIÓN EN SANTANDER](https://ted.europa.eu/en/notice/-/detail/141466-2024). **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2025-03-07. **Happened** 2024-03-22, +15 days: [Suministro y transporte de traviesas para la remodelación integral de la estación de Grisén](https://ted.europa.eu/en/notice/-/detail/173670-2024).
- **Saw** 2024-12-24, Landratsamt Göppingen: [Prior information notice (pin-tran): Vergabe von Personenbeförderungsleistungen im Linienverkehr mit Kraftfahrzeugen im Landkreis Göppingen;](https://ted.europa.eu/en/notice/-/detail/793820-2024). **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2025-12-24. **Happened** 2025-03-31, +97 days: [Vergabe von Personenbeförderungsleistungen im Linienverkehr mit Kraftfahrzeugen im Landkreis Göppingen; Linienbündel 5 „](https://ted.europa.eu/en/notice/-/detail/205599-2025).
- **Saw** 2025-02-04, Gmina Wrocław - Urząd Miejski Wrocławia: [Prior information notice (pin-rtl): Świadczenie usługi w zakresie asysty technicznej oraz hostingu i aktualizacji modułów OPDR i REKO, które](https://ted.europa.eu/en/notice/-/detail/76025-2025). **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-02-04. **Happened** 2025-03-18, +42 days: [Świadczenie usługi w zakresie asysty technicznej oraz hostingu i aktualizacji modułów OPDR i REKO, które stanowią rozsze](https://ted.europa.eu/en/notice/-/detail/175162-2025).

Run it: `python3 lab/bench.py lab/signals/fresh/ted-prior-notices.json`. Full card: `lab/cards/ted-prior-notices.md`.

Variants of the same idea:

| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| ted-prior-notices | both | org | 6,000 | 74% (73% to 75%) | 42% | 1.76 | 42 d | 12% | **PROVEN** | passes every fixed threshold |
| ted-prior-notices-medical-lab | both | org | 4,459 | 84% (83% to 85%) | 65% | 1.29 | 24 d | 13% | **PARTIAL** | beats the same organisations on random days; lead time |

## The finder

**Route A, code shapes.** `python3 lab/find.py shapes --country ITA` reads every code-shaped token in one country's notices, drops the noise (dates, phone numbers, company numbers, law references; the rules and the count each one dropped are printed), groups codes by shape, and ranks shapes by how many buyers quote them and how often a code is seen first outside a call and later in one. For Italy the first row is the project code (CUP) and the second the programme-line code (CUI): the two codes behind the proven Italian traces, found from the tender text alone. `--emit` writes a shape as a signal file. Scored by the bench:

| Candidate | Codes scored | Quoted again in a later call | Already in a notice on or before | Median lead | Verdict |
|---|---|---|---|---|---|
| ESP: codes of prefix MN- (shape AA-AA-99-9999) seen in a non-call notice, then quoted in a | 52 | 94% (49) | 1 of 50 | 219 d | **PARTIAL** |
| ITA: codes of prefix PIR (shape AAA99_99999) seen in a non-call notice, then quoted in a c | 13 | 77% (10) | 6 of 12 | 155 d | **PARTIAL** |
| FIN: codes of prefix BC (shape AA99999) seen in a non-call notice, then quoted in a call | 47 | 51% (24) | 18 of 46 | 139 d | **PARTIAL** |
| ITA: codes of prefix IR (shape AA9999999) seen in a non-call notice, then quoted in a call | 20 | 50% (10) | 11 of 17 | 49 d | **PARTIAL** |
| SWE: codes of prefix UH- (shape AA-9999-999) seen in a non-call notice, then quoted in a c | 736 | 20% (147) | 577 of 608 | 61 d | **DEAD** |
| FIN: codes of prefix VD/ (shape AA/9999/99.99.99.99/9999) seen in a non-call notice, then  | 138 | 12% (16) | 86 of 101 | 122 d | **DEAD** |
| ITA: codes of shape A99A99999999999 seen in a non-call notice, then quoted in a call | 4,391 | 7% (293) | 3,385 of 3,474 | 89 d | **DEAD** |
| ESP: codes of prefix EQC (shape AAA9999-999999-A) seen in a non-call notice, then quoted i | 312 | 6% (18) | 240 of 251 | 36 d | **DEAD** |

How to read it: these are self-tests inside the tender corpus, where the event is the first non-call notice quoting a code. A code that is first printed in the call itself (the Italian project code, the Spanish grant code, a buyer's file number) comes out DEAD here, which is the right answer: tender text alone gives no advance notice. The advance notice is in the register that issues the code, and those register traces are in the table below (it-cup-*, it-cui-*, es-eqc-*). The live candidates are the small ones the finder surfaced without being told: Italian research-infrastructure project codes (PIR01_, IR000) quoted in instrument tenders, and a Spanish file-number family that links prior notices to calls a median 219 days later. Details: `lab/notes/find.md`.

**Route B, who must say yes.** `python3 lab/find.py approvals --country FIN --buyer hospital` lists, for a buyer type and country, each body that must fund, approve or schedule a purchase before the tender, whether it publishes, and the bench verdict of the trace that tested it. 757 rows so far across 18 countries and the EU; rows nobody has checked are marked as such. `--emit` writes each step as a signal file, or as an empty skeleton with a field map where the events still have to be fetched.

## Every trace under the single definition

Sorted by verdict, then lift. "code" = exact identifier join, "org" = same organisation plus the rule's tender filter. For code joins the hit rate is the share of codes later quoted in a tender call, and the baseline is the code's own: an exact code cannot match by chance, so the bench asks instead how many codes were already in a call on or before the signal day (limit 10%).

| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| it-cup-works-design | new demand | code | 5,762 | 14% (13% to 15%) | code already in a call: 91 of 1,175 | n/a | 231 d | 2.9% | **PROVEN** | passes every fixed threshold |
| it-cup-works-large | new demand | code | 2,901 | 19% (18% to 21%) | code already in a call: 63 of 751 | n/a | 202 d | 2.9% | **PROVEN** | passes every fixed threshold |
| ted-prior-notices | both | org | 6,000 | 74% (73% to 75%) | 42% | 1.76 | 42 d | 12% | **PROVEN** | passes every fixed threshold |
| market-consultation-notices | new demand | org | 753 | 65% (62% to 69%) | 40% | 1.62 | 86 d | 12% | **PROVEN** | passes every fixed threshold |
| recurrence-bt95-next-tender-wording | re-tender | org | 835 | 66% (62% to 69%) | 41% | 1.62 | 357 d | 1.4% | **PROVEN** | passes every fixed threshold |
| contract-end-same-object-timing | re-tender | org | 1,119 | 32% (30% to 35%) | 21% | 1.52 | 258 d | 0.7% | **PROVEN** | passes every fixed threshold |
| it-cui-programme-lines | both | code | 1,984 | 15% (13% to 16%) | code already in a call: 44 of 472 | n/a | 152 d | 6% | **PROVEN** | passes every fixed threshold |
| uk-pipeline-notices-all | both | code | 5,210 | 14% (13% to 15%) | code already in a call: 27 of 1,341 | n/a | 142 d | 8% | **PROVEN** | passes every fixed threshold |
| uk-pipeline-notices-medlab | both | code | 324 | 18% (14% to 22%) | code already in a call: 0 of 108 | n/a | 181 d | 2.4% | **PROVEN** | passes every fixed threshold |
| winners-curse-no-winner | re-tender | org | 395 | 30% (26% to 35%) | 8% | 3.83 | 29 d | 0.7% | **PARTIAL** | lead time |
| it-consip-tender-plan-health | both | org | 9 | 100% (70% to 100%) | 25% | 3.41 | 240 d | 11% | **PARTIAL** | enough signals; holds after the cut date |
| cancelled-tenders-same-object | re-tender | org | 3,000 | 32% (30% to 33%) | 10% | 3.33 | 25 d | 1.1% | **PARTIAL** | lead time |
| de-saxony-anhalt-device-grant-releases | new demand | org | 5 | 80% (38% to 96%) | 20% | 3.00 | 518 d | 6% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; holds ... |
| nl-utrecht-university-tender-calendar | both | org | 26 | 81% (62% to 91%) | 30% | 2.56 | 103 d | 75% | **PARTIAL** | enough signals |
| it-cup-supplies | new demand | code | 3,804 | 21% (19% to 22%) | code already in a call: 461 of 1,272 | n/a | 58 d | 5% | **PARTIAL** | the code is not in tenders before the signal; signal really ahead of the tender |
| it-cup-services | new demand | code | 21,262 | 8% (8% to 9%) | code already in a call: 306 of 2,437 | n/a | 112 d | 7% | **PARTIAL** | hit rate; the code is not in tenders before the signal; signal really ahead of the tender |
| infra-failures-fi-buildings | new demand | org | 11 | 91% (62% to 98%) | 48% | 1.82 | 200 d | 66% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; holds ... |
| cancelled-tenders | re-tender | org | 6,000 | 58% (57% to 59%) | 34% | 1.73 | 21 d | 8% | **PARTIAL** | lead time |
| facility-pipeline-new-build-notices | new demand | org | 239 | 24% (19% to 30%) | 15% | 1.71 | 235 d | 50% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal; signal really ahead of the tender |
| citation-census-pairs | both | org | 3 | 100% (44% to 100%) | 50% | 1.67 | 45 d | 41% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; holds ... |
| wb-procurement-plan-lines-medical | new demand | code | 360 | 6% (4% to 9%) | code already in a call: 18 of 48 | n/a | 70 d | n/a | **PARTIAL** | hit rate; the code is not in tenders before the signal; signal really ahead of the tender |
| se-skane-procurement-plan | both | org | 56 | 64% (51% to 76%) | 43% | 1.50 | 200 d | 31% | **PARTIAL** | beats the same organisations on random days |
| se-halland-procurement-plan | both | org | 134 | 48% (39% to 56%) | 33% | 1.46 | 246 d | 99% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal |
| fi-county-investment-plans | both | org | 13 | 100% (77% to 100%) | 71% | 1.38 | 69 d | 7% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; holds ... |
| incumbent-distress-bankruptcy | re-tender | org | 18 | 67% (44% to 84%) | 48% | 1.38 | 80 d | 0.8% | **PARTIAL** | enough signals; beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| contract-end-same-object | re-tender | org | 1,052 | 36% (34% to 39%) | 27% | 1.33 | 229 d | 0.8% | **PARTIAL** | beats the same organisations on random days |
| council-audio-pairs | both | org | 8 | 100% (68% to 100%) | 74% | 1.32 | 3 d | 61% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| recurrence-bt95-any-dated-text | re-tender | org | 4,315 | 51% (49% to 52%) | 39% | 1.32 | 331 d | 2.2% | **PARTIAL** | beats the same organisations on random days |
| cn-zhejiang-procurement-intentions | both | org | 1,859 | 68% (66% to 70%) | 52% | 1.31 | 57 d | 48% | **PARTIAL** | beats the same organisations on random days |
| ted-prior-notices-medical-lab | both | org | 4,459 | 84% (83% to 85%) | 65% | 1.29 | 24 d | 13% | **PARTIAL** | beats the same organisations on random days; lead time |
| cancelled-tenders-medical | re-tender | org | 6,959 | 77% (76% to 78%) | 60% | 1.28 | 17 d | 18% | **PARTIAL** | beats the same organisations on random days; lead time |
| cz-device-commission | both | org | 456 | 50% (45% to 54%) | 39% | 1.27 | 132 d | 5% | **PARTIAL** | beats the same organisations on random days |
| se-vgr-procurement-plan-2026 | both | org | 69 | 61% (49% to 72%) | 48% | 1.27 | 110 d | 59% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| incumbent-distress-prepayment-end | re-tender | org | 5 | 80% (38% to 96%) | 61% | 1.26 | 36 d | 0.4% | **PARTIAL** | enough signals; beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| device-age-recalls-pairs | re-tender | org | 3 | 100% (44% to 100%) | 78% | 1.24 | 6 d | 67% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| contract-end-date-award-notices | re-tender | org | 200 | 70% (63% to 75%) | 57% | 1.21 | 64 d | 11% | **PARTIAL** | complete signal list; hit rate; beats the same organisations on random days |
| market-court-annulments | re-tender | org | 62 | 56% (44% to 68%) | 47% | 1.21 | 62 d | 8% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal |
| cz-eu-fund-operations-all | new demand | code | 24,133 | 2.0% (1.9% to 2.2%) | code already in a call: 216 of 830 | n/a | 123 d | 3% | **PARTIAL** | hit rate; the code is not in tenders before the signal; signal really ahead of the tender; holds after the cut date |
| contract-end-date | re-tender | org | 4,277 | 70% (68% to 71%) | 59% | 1.18 | 153 d | 7% | **PARTIAL** | beats the same organisations on random days |
| contract-end-no-options | re-tender | org | 2,549 | 71% (69% to 72%) | 60% | 1.18 | 146 d | 9% | **PARTIAL** | beats the same organisations on random days |
| contract-expiry-fi-48-months | re-tender | org | 114 | 43% (34% to 52%) | 36% | 1.18 | 1333 d | 5% | **PARTIAL** | beats the same organisations on random days |
| de-dfg-large-instrument-grants | new demand | org | 230 | 33% (27% to 39%) | 28% | 1.18 | 182 d | 6% | **PARTIAL** | beats the same organisations on random days; holds after the cut date |
| fi-erkko-grants-building | new demand | org | 65 | 65% (52% to 75%) | 56% | 1.15 | 202 d | 64% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal |
| portal-lag-exhaust-pairs | both | org | 7 | 100% (65% to 100%) | 86% | 1.15 | 3 d | 33% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| hta-coverage-pairs | new demand | org | 3 | 100% (44% to 100%) | 86% | 1.14 | 3 d | 20% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| ted-mirror-bt95-stated-year | re-tender | org | 1,072 | 71% (68% to 73%) | 63% | 1.12 | 330 d | 6% | **PARTIAL** | beats the same organisations on random days |
| care-queues-pairs | new demand | org | 3 | 100% (44% to 100%) | 88% | 1.11 | 7 d | 84% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| hospital-building-works-then-imaging | new demand | org | 6,155 | 31% (30% to 33%) | 28% | 1.11 | 148 d | 62% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| bridge-extension-modification-notices | re-tender | org | 397 | 69% (65% to 74%) | 63% | 1.10 | 32 d | 10% | **PARTIAL** | complete signal list; hit rate; beats the same organisations on random days |
| winners-curse-control-normal-awards | re-tender | org | 353 | 4% (2.4% to 7%) | 4% | 1.08 | 16 d | 0.1% | **PARTIAL** | hit rate; beats the same organisations on random days; lead time; holds after the cut date |
| cz-eu-fund-operations-health-research | new demand | code | 877 | 17% (15% to 20%) | code already in a call: 50 of 225 | n/a | 93 d | 5% | **PARTIAL** | the code is not in tenders before the signal; signal really ahead of the tender |
| fi-board-council-decisions-pairs | both | org | 4 | 100% (51% to 100%) | 94% | 1.05 | 6 d | 40% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| radiation-regulator-pairs | both | org | 4 | 25% (5% to 70%) | 24% | 1.02 | 11 d | 50% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| es-eqc-grants-2021 | new demand | code | 217 | 58% (51% to 64%) | code already in a call: 1 of 131 | n/a | 340 d | 7% | **PARTIAL** | holds after the cut date |
| es-eqc-grants-all-calls | new demand | code | 532 | 29% (26% to 33%) | code already in a call: 0 of 189 | n/a | 319 d | 8% | **PARTIAL** | holds after the cut date |
| sk-eu-fund-grant-approvals | new demand | code | 1,666 | 8% (6% to 9%) | code already in a call: 12 of 255 | n/a | 199 d | 8% | **PARTIAL** | hit rate |
| stock-releases-pairs | re-tender | org | 9 | 100% (70% to 100%) | 99% | 1.01 | 6 d | 32% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| inhouse-loss-pairs | re-tender | org | 1 | 100% (21% to 100%) | 100% | 1.00 | 10 d | 50% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| installed-base-press-pairs | both | org | 6 | 100% (61% to 100%) | 100% | 1.00 | 27 d | 51% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| job-ads-se-equipment | new demand | org | 5 | 80% (38% to 96%) | 80% | 1.00 | 36 d | 6% | **PARTIAL** | enough signals; beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| purchase-invoices-consultant-start | both | org | 67 | 0% (0% to 5%) | 0% | 1.00 | n/a | 0% | **PARTIAL** | hit rate; beats the same organisations on random days; beats matched organisations without the signal; signal really ahead of the tender; lead time... |
| satellite-groundworks-hospitals | new demand | org | 2 | 100% (34% to 100%) | 100% | 1.00 | 886 d | 27% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; holds ... |
| es-eqc-grants-2024 | new demand | code | 315 | 19% (15% to 24%) | code already in a call: 0 of 64 | n/a | 329 d | 8% | **PARTIAL** | holds after the cut date |
| se-uppsala-university-procurement-plan | both | org | 44 | 32% (20% to 47%) | 36% | 0.89 | 151 d | 67% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| pl-eu-fund-selection-lists | new demand | code | 931 | 5% (4% to 7%) | code already in a call: 3 of 85 | n/a | 186 d | 1.9% | **PARTIAL** | hit rate |
| eos-contagion-owners | re-tender | org | 50 | 26% (16% to 40%) | 31% | 0.83 | 93 d | 0.3% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| supplier-exit-owners | new demand | org | 14 | 29% (12% to 55%) | 40% | 0.74 | 395 d | 0.6% | **PARTIAL** | enough signals; beats the same organisations on random days; beats matched organisations without the signal; holds after the cut date |
| radiation-regulator-asn-plan-letters | both | org | 43 | 0% (0% to 8%) | 2.7% | 0.30 | n/a | 0.4% | **PARTIAL** | hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead time; holds after the cut date |
| ca-cfi-quebec-infrastructure-grants | new demand | org | 46 | 89% (77% to 95%) | n/a | n/a | 101 d | 46% | **PARTIAL** | complete tender list; beats the same organisations on random days; beats matched organisations without the signal |
| calendar-opening-dates | new demand | org | 2 | 100% (34% to 100%) | n/a | n/a | 8 d | 42% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| citation-waves-pairs | re-tender | org | 0 | n/a | n/a | n/a | n/a | 96% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| citation-waves-sap-installed-base | re-tender | org | 151 | 40% (32% to 48%) | n/a | n/a | 625 d | 62% | **PARTIAL** | beats the same organisations on random days; beats matched organisations without the signal |
| de-federal-grant-numbers-equipment | new demand | code | 0 | n/a | code already in a call: 0 of 0 | n/a | n/a | 0% | **PARTIAL** | enough signals; hit rate; the code is not in tenders before the signal; signal dates are public dates; signal really ahead of the tender; lead time... |
| es-eqc-grants-2025 | new demand | code | 0 | n/a | code already in a call: 0 of 5 | n/a | n/a | 2.6% | **PARTIAL** | enough signals; hit rate; lead time; holds after the cut date |
| eu-horizon-europe-grant-numbers | new demand | code | 4,930 | 1.2% (1.0% to 1.6%) | code already in a call: 46 of 205 | n/a | 287 d | n/a | **PARTIAL** | hit rate; the code is not in tenders before the signal; signal really ahead of the tender |
| fi-construction-chain-fit-out | new demand | org | 458 | 12% (10% to 16%) | n/a | n/a | 340 d | 5% | **PARTIAL** | hit rate; beats the same organisations on random days |
| fr-anr-france2030-project-codes | new demand | code | 392 | 0.5% (0.1% to 1.8%) | code already in a call: 0 of 3 | n/a | 773 d | 0% | **PARTIAL** | hit rate; holds after the cut date |
| inhouse-10pct-pairs | re-tender | org | 0 | n/a | n/a | n/a | n/a | 100% | **PARTIAL** | complete signal list; enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead t... |
| inhouse-10pct-register-planned-tenders | re-tender | org | 0 | n/a | n/a | n/a | n/a | 12% | **PARTIAL** | enough signals; hit rate; beats the same organisations on random days; beats matched organisations without the signal; lead time; holds after the c... |
| jp-hospital-budget-device-clauses | both | org | 24 | 58% (39% to 76%) | n/a | n/a | 118 d | 3.0% | **PARTIAL** | enough signals; beats the same organisations on random days |
| jp-national-pre-tender-notices | both | org | 101 | 90% (83% to 95%) | n/a | n/a | 76 d | 8% | **PARTIAL** | beats the same organisations on random days |
| tw-public-review-of-tender-documents | both | code | 125 | 82% (74% to 87%) | code already in a call: 12 of 140 | n/a | 18 d | 71% | **PARTIAL** | complete tender list; lead time |
| uk-research-equipment-grants | new demand | org | 123 | 26% (19% to 34%) | n/a | n/a | 106 d | 36% | **PARTIAL** | complete tender list; beats the same organisations on random days; beats matched organisations without the signal |
| us-dhs-acquisition-forecast | both | code | 4,570 | 0.4% (0.2% to 0.6%) | code already in a call: 0 of 17 | n/a | 115 d | 10% | **PARTIAL** | complete tender list; hit rate |
| vn-contractor-selection-plans-medical-equipment | both | code | 89 | 78% (68% to 85%) | code already in a call: 19 of 83 | n/a | 5 d | 79% | **PARTIAL** | complete tender list; the code is not in tenders before the signal; signal really ahead of the tender; lead time |
| hu-supported-projects-call-code | new demand | org | 1,680 | 1.1% (0.7% to 1.7%) | 0.3% | 3.80 | 538 d | 2.1% | **DEAD** | almost never followed by a tender |
| care-queues-fi-supervisor-orders | new demand | org | 26 | 96% (81% to 99%) | 70% | 1.36 | 48 d | 62% | **DEAD** | these organisations publish such a tender anyway |
| co-annual-purchase-plan-equipment-2026 | both | code | 66 | 30% (21% to 42%) | code already in a call: 1,008 of 1,128 | n/a | 44 d | 8% | **DEAD** | not ahead of the tender |
| medtech-planners-pairs | new demand | org | 25 | 100% (87% to 100%) | 84% | 1.19 | 49 d | 28% | **DEAD** | these organisations publish such a tender anyway |
| cyber-shocks-attacked-bodies | new demand | org | 14 | 86% (60% to 96%) | 73% | 1.17 | 112 d | 16% | **DEAD** | these organisations publish such a tender anyway |
| contract-end-date-medical-lab | re-tender | org | 4,665 | 88% (87% to 89%) | 79% | 1.11 | 77 d | 15% | **DEAD** | these organisations publish such a tender anyway |
| contract-end-options-final-date | re-tender | org | 169 | 63% (56% to 70%) | 58% | 1.09 | 402 d | 0.8% | **DEAD** | no better than the same organisations on a random day |
| maintenance-end-device-service-notices | re-tender | org | 535 | 46% (42% to 51%) | 42% | 1.09 | 160 d | 2.1% | **DEAD** | no better than the same organisations on a random day |
| meetings-fi-spoken-tender-plans | both | org | 15 | 87% (62% to 96%) | 79% | 1.09 | 33 d | 10% | **DEAD** | these organisations publish such a tender anyway |
| pt-charge-authorisations-devices | both | org | 139 | 47% (39% to 55%) | 44% | 1.07 | 114 d | 2.0% | **DEAD** | no better than the same organisations on a random day |
| contract-end-options-base-date | re-tender | org | 2,311 | 39% (37% to 41%) | 37% | 1.06 | 197 d | 4% | **DEAD** | no better than the same organisations on a random day |
| de-excellence-clusters-equipment | new demand | org | 79 | 96% (89% to 99%) | 91% | 1.06 | 97 d | 75% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| medtech-planners-planning-notices | new demand | org | 273 | 24% (19% to 29%) | 23% | 1.04 | 174 d | 48% | **DEAD** | no better than the same organisations on a random day |
| dk-nnf-grants-building | new demand | org | 126 | 98% (94% to 100%) | 95% | 1.03 | 182 d | 100% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| fi-research-council-grants-equipment | new demand | org | 669 | 97% (95% to 98%) | 95% | 1.02 | 83 d | 45% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| eu-erc-grants-instruments | new demand | org | 1,122 | 82% (79% to 84%) | 81% | 1.01 | 39 d | 45% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| gr-kimdis-approved-requests-equipment | both | code | 390 | 40% (35% to 45%) | code already in a call: 890 of 1,642 | n/a | 5 d | 0.5% | **DEAD** | not ahead of the tender |
| dk-nnf-grants-equipment | new demand | org | 126 | 98% (94% to 100%) | 98% | 1.00 | 9 d | 99% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| fi-erkko-grants-equipment | new demand | org | 65 | 98% (92% to 100%) | 98% | 1.00 | 78 d | 43% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| it-intercent-er-tender-plan-2026 | both | org | 74 | 39% (29% to 51%) | 39% | 1.00 | 91 d | 85% | **DEAD** | no better than the same organisations on a random day |
| se-kaw-project-grants-equipment | new demand | org | 30 | 97% (83% to 99%) | 97% | 1.00 | 42 d | 61% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |
| donor-funded-equipment-pairs | new demand | org | 14 | 93% (69% to 99%) | 100% | 0.93 | 66 d | 38% | **DEAD** | these organisations publish such a tender anyway |
| four-year-anniversary-service-calls | re-tender | org | 4,305 | 37% (36% to 39%) | 40% | 0.93 | 1385 d | 2.4% | **DEAD** | no better than the same organisations on a random day |
| fr-heavy-imaging-authorisations | new demand | org | 205 | 19% (14% to 25%) | 21% | 0.91 | 216 d | 0.6% | **DEAD** | no better than the same organisations on a random day |
| fi-research-infra-grants | new demand | org | 43 | 70% (55% to 81%) | 68% | 0.71 | 230 d | 8% | **DEAD** | no better than the same organisations on a random day; these organisations publish such a tender anyway |

