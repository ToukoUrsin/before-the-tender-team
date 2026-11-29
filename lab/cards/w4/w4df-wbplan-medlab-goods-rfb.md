# PROVEN: World Bank procurement plans: new medical and laboratory goods lines under Request for Bids (repaired join)

**Idea.** Medical and laboratory equipment shows up as a new line in a project's published procurement plan before it is advertised; the invitation for bids later quotes the same reference.
**Rule.** If a medical or laboratory goods line under Request for Bids first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 872 in the file, 647 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 201 of 647 (95% interval 28% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 84%; n=610) |
| Baseline 2: matched organisations without the signal | 45% (541 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 5.56 (95% interval 4.59 to 6.73) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.88 (95% interval 1.71 to 2.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 273 codes ever seen in a notice |
| Lead time (signal to tender) | median 47.0 days; middle half 15.0 to 93.0; 59% at least 30 days ahead (n=201) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 765 | 28% (216) | n/a (0 of 0) | 5.68 |
| balanced | 365 | 647 | 31% (201) | n/a (0 of 0) | 5.56 |
| wide | 540 | 520 | 33% (170) | n/a (0 of 0) | 5.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 647 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 28% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 273 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.56 (95% interval 4.59 to 6.73) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-07: before 31% (142 of 453), after 30% (59 of 194)

## Leakage
- Signals with any linked tender: 273. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 26 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 273; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-03-07: before 31% (142 of 453), after 30% (59 of 194). Holds.

## Organisations
- 214 organisations in the signals, 210 found as buyers in the corpus (199 exact name, 0 by name inside name, 11 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-06: World Bank project P173287 (Gambia, The), Medical Equipment for the NBTC (National Blood Transfusion Center) | RFB | Open - International | est USD 1000000.0 | planned notice 2023-01-08 | agency: MINISTRY OF HEALTH (GM-MOH-GM-334259-GO-RFB). [source](https://documents.worldbank.org/curated/en/099815001062342112)  
  **Predicted** If a medical or laboratory goods line under Request for Bids first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-01-06.  
  **Happened** 2023-01-11, 5 days later: World Bank project P173287 (Gambia, The), Medical Equipment for the NBTC (National Blood Transfusion Center). [OP00210156](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00210156)
- **Saw** 2023-10-31: World Bank project P155617 (India), -2 / Procurement of Feed analytical laboratory equipmentunder APART | RFB | Open - National | est USD 132148.0 | planned notice 2023-11-04 | agency: Assam Agricultural University (IN-OPIU-AAU-367650-GO-RFB-2). [source](https://documents.worldbank.org/curated/en/099103123123083037)  
  **Predicted** If a medical or laboratory goods line under Request for Bids first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-10-30.  
  **Happened** 2024-04-25, 177 days later: World Bank project P155617 (India), Procurement of Feed analytical laboratory equipment under APART. [OP00286205](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00286205)
- **Saw** 2024-09-02: World Bank project P163399 (Eastern and Southern Africa), PROCUREMENT OF ENGINEERING LABORATORIES EQUIPMENT FOR KENGEN GEOTHERMAL TRAINING CENTER | RFB | Open - National | est USD 238000.0 | planned notice 2024-08-09 | agency: Kenya Electricity Generating Company (KE-KENGEN-442400-GO-RFB). [source](https://documents.worldbank.org/curated/en/099090224055530718)  
  **Predicted** If a medical or laboratory goods line under Request for Bids first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2025-09-02.  
  **Happened** 2024-12-04, 93 days later: World Bank project P163399 (Eastern and Southern Africa), PROCUREMENT OF  ENGINEERING LABORATORIES EQUIPMENT FOR KENGEN GEOTHERMAL TRAINING CENTER. [OP00326401](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00326401)
- **Saw** 2025-02-17: World Bank project P161706 (Western and Central Africa), Acquisition des Equipements de laboratoires du centrede climatologie, Météorologieet hydrologie de l'Universitéde Maroua (UMa) à kousséri | RFB | Open - National | est USD 440000.0 | planned notice 2025-03-02 | agency: MINISTRY OF ECONOMY, PLANNING AND REGIONAL DEVELOPMENT (CM-MINEPAT-477149-GO-RFB). [source](https://documents.worldbank.org/curated/en/099021725094553246)  
  **Predicted** If a medical or laboratory goods line under Request for Bids first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2026-02-17.  
  **Happened** 2025-04-05, 47 days later: World Bank project P161706 (Western and Central Africa), Acquisition des Equipements de laboratoires du centre de climatologie, Météorologie et hydrologie de l'Université de Maroua (UMa) à kousséri. [OP00350065](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00350065)
- **Saw** 2025-10-21: World Bank project P505187 (Malawi), Supply and delivery of lab reagents | RFB | Open - National | est USD 180000.0 | planned notice 2025-10-24 | agency: Ministry of Health (MW-MOH-518867-GO-RFB). [source](https://documents.worldbank.org/curated/en/099102125052545387)  
  **Predicted** If a medical or laboratory goods line under Request for Bids first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2026-10-21.  
  **Happened** 2025-11-05, 15 days later: World Bank project P505187 (Malawi), Supply and delivery of lab reagents. [OP00406475](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00406475)

Signals with no tender (false alarms): 2025-02-19 World Bank project P158570 (Zambia) (ZM-MOGE-476142-GO-RFB); 2025-08-22 World Bank project P164785 (Pakistan) (PK-PSHD-509582-GO-RFB); 2025-03-04 World Bank project P168539 (OECS Countries) (TT-CARPHA-463208-GO-RFB).

## Earlier claim
- {"where": "lab/cards/wb-procurement-plan-lines-medical (first join: latest plan per quarter, every method)", "n_signals": 360, "hit_rate": 0.0583, "median_lead_days": 70, "baseline": 0.3179, "verdict": "PARTIAL", "text": "360 scoreable medical goods lines, hit 5.8%, lift 1.65"}

Corpus: 4,720,359 notices (2,120,847 calls), 2011-01-07 to 2026-11-27; plus lab/corpus_extra/w4df-wb-goods-notices.jsonl (18280 tenders). Thresholds: lab/bench.py, top of file.
