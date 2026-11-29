# PROVEN: World Bank procurement plans: new goods lines, Request for Bids, Open - International

**Idea.** Goods purchases planned for international open competition must be advertised on the World Bank site; the plan line comes first.
**Rule.** If a goods line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1442 in the file, 1106 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 555 of 1106 (95% interval 47% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 91%; n=1099) |
| Baseline 2: matched organisations without the signal | 38% (707 control organisations) |
| Same organisations, same length of time just before the signal | 65% |
| Lift over random days | 7.23 (95% interval 6.18 to 8.46) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.41 (95% interval 2.23 to 2.61) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 7 of 743 codes ever seen in a notice |
| Lead time (signal to tender) | median 69.0 days; middle half 28.0 to 127.5; 72% at least 30 days ahead (n=555) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1291 | 43% (550) | n/a (0 of 0) | 6.82 |
| balanced | 365 | 1106 | 50% (555) | n/a (0 of 0) | 7.23 |
| wide | 540 | 928 | 52% (479) | n/a (0 of 0) | 7.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1106 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 47% to 53% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 743 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 7.23 (95% interval 6.18 to 8.46) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-13: before 51% (391 of 774), after 49% (164 of 332)

## Leakage
- Signals with any linked tender: 743. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 0.9%.
- Hits inside 7 days: 30 (5.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 743; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-13: before 51% (391 of 774), after 49% (164 of 332). Holds.

## Organisations
- 405 organisations in the signals, 400 found as buyers in the corpus (376 exact name, 0 by name inside name, 24 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-25: World Bank project P173287 (Gambia, The), User Devices for E-Surveillance System | RFB | Open - International | est USD 300000.0 | planned notice 2023-07-25 | agency: MINISTRY OF HEALTH (GM-SWEDD-GM-373093-GO-RFB). [source](https://documents.worldbank.org/curated/en/099072523114025674)  
  **Predicted** If a goods line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-07-24.  
  **Happened** 2023-08-22, 28 days later: World Bank project P173287 (Gambia, The), User Devices for E-Surveillance System. [OP00243466](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00243466)
- **Saw** 2023-11-03: World Bank project P179293 (Eastern and Southern Africa), Production & Supply of SchoolUniforms 2025 | RFB | Open - International | est USD 9960000.0 | planned notice 2025-08-31 | agency: Secretary of State for Youth and Employment (MZ-SEJE-389198-GO-RFB). [source](https://documents.worldbank.org/curated/en/099110223211523373)  
  **Predicted** If a goods line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-11-02.  
  **Happened** 2024-06-04, 214 days later: World Bank project P179293 (Eastern and Southern Africa), Production & Supply of School Uniforms 2025. [OP00293893](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00293893)
- **Saw** 2024-10-21: World Bank project P172945 (Pakistan), Procurement of High Resolution Satellite/Aerial Imagery | RFB | Open - International | est USD 5000000.0 | planned notice 2024-10-29 | agency: Punjab Land Records Authority (PK-PLRA-457647-GO-RFB). [source](https://documents.worldbank.org/curated/en/099102124111061441)  
  **Predicted** If a goods line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2025-10-21.  
  **Happened** 2024-10-30, 9 days later: World Bank project P172945 (Pakistan), Procurement of High Resolution Satellite/Aerial Imagery. [OP00319416](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00319416)
- **Saw** 2025-03-18: World Bank project P173296 (Uganda), Supply of 1500 two wheel (single Axle) tractors under Lots1&2 | RFB | Open - International | est USD 15235500.0 | planned notice 2025-04-18 | agency: Ministry of Agriculture, Animal Industry and Fisheries (UG-MAAIF-483162-GO-RFB). [source](https://documents.worldbank.org/curated/en/099031825063028735)  
  **Predicted** If a goods line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2026-03-18.  
  **Happened** 2025-07-23, 127 days later: World Bank project P173296 (Uganda), Supply of 1500 two wheel (single Axle) tractors under Lots 1 & 2. [OP00357820](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00357820)
- **Saw** 2025-07-03: World Bank project P176693 (Western and Central Africa), Acquisition de 17820 kits scolaires par an (fournitures scolaires, les radios, les cléUSB et autres supports pour les cours à distance) aux fillesvuln | RFB | Open - International | est USD 3318207.0 | planned notice 2025-07-15 | agency: Support Program for Health Development (BF-SWEDD-BF-489744-GO-RFB). [source](https://documents.worldbank.org/curated/en/099070325074031172)  
  **Predicted** If a goods line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2026-07-03.  
  **Happened** 2025-09-10, 69 days later: World Bank project P176693 (Western and Central Africa), Acquisition de 17820 kits scolaires par an  (fournitures scolaires, les radios, les clé USB et autres supports pour les cours à distance) aux filles vulnérables
En accord cadre. [OP00377807](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00377807)

Signals with no tender (false alarms): 2024-12-19 World Bank project P131324 (Pakistan) (PK-AFOFSBIP-466414-GO-RFB); 2023-11-30 World Bank project P171305 (Uganda) (UG-NITA-U-391106-GO-RFB); 2024-04-17 World Bank project P167347 (St Maarten) (SX-NRPB-419027-GO-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-01-07 to 2026-11-27; plus lab/corpus_extra/w4df-wb-goods-notices.jsonl (18280 tenders). Thresholds: lab/bench.py, top of file.
