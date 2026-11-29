# PROVEN: World Bank: prequalification notice for works, then any works invitation for bids of the same project

**Idea.** Weaker, project-level form of the step: after a works prequalification the project starts tendering works.
**Rule.** If a World Bank borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project on the bank's notice list within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** World Bank procurement notices API, notice type 'Invitation for Prequalification'

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 241 in the file, 188 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 120 of 188 (95% interval 57% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.6% (organisation level; after the signal: 64%; n=188) |
| Baseline 2: matched organisations without the signal | 28% (390 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 7.20 (95% interval 4.50 to 11.53) |
| Lift over matched organisations | 2.34 (95% interval 1.81 to 3.04) |
| Lead time (signal to tender) | median 276.0 days; middle half 131.0 to 404.0; 92% at least 30 days ahead (n=120) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 214 | 40% (85) | n/a (0 of 0) | 4.78 |
| balanced | 730 | 188 | 64% (120) | n/a (0 of 0) | 7.20 |
| wide | 1095 | 160 | 71% (114) | n/a (0 of 0) | 8.92 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 188 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 57% to 70% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.20 (95% interval 4.50 to 11.53) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.34 (95% interval 1.81 to 3.04) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 276.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-08-24: before 59% (77 of 131), after 75% (43 of 57)

## Leakage
- Signals with any linked tender: 174. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-08-24: before 59% (77 of 131), after 75% (43 of 57). Holds.

## Organisations
- 142 organisations in the signals, 135 found as buyers in the corpus (130 exact name, 0 by name inside name, 5 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-08-15: World Bank project P146464 (Bangladesh), LGED/MDSP/PATU/14-15/NW-5 | Construction of 36 no. school cum disaster shelter building with connecting roads in  Patuakhali districts. | roads and bridges | South Asia | RFB | applications due 2017-10-16 (PQOP00044648). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00044648)  
  **Predicted** If a World Bank borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project on the bank's notice list within 730 days. Window closes 2019-08-15.  
  **Happened** 2019-02-06, 540 days later: World Bank project P146464 (Bangladesh), Construction of 25 Multipurpose Disaster Shelter Steel Frame Buildings in Chittagong District (03-A). [OP00066141](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00066141)
- **Saw** 2019-09-04: World Bank project P162933 (Western and Central Africa), WAPP-NC-REF-1B-SS-003 | Substations and dispatching centers in Niger and Benin | power | Western and Central Africa | RFB | applications due 2019-10-21 (PQOP00076968). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00076968)  
  **Predicted** If a World Bank borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project on the bank's notice list within 730 days. Window closes 2021-09-03.  
  **Happened** 2020-10-12, 404 days later: World Bank project P162933 (Western and Central Africa), Conception, fourniture, montage et mise en services des systèmes de télécommunications pour le Projet d’interconnexion 330 kV / Ghana – Togo - Bénin. [OP00099414](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00099414)
- **Saw** 2020-10-21: World Bank project P170409 (Nepal), SRCTIP-DOR-W-NNM-ICB-1 | Improvement of Nagdhunga - Naubise - Mugling Road and Bridges [CH: 0+000 Km to CH: 12+260 Km, Tribhuban Highway] | roads and bridges | South Asia | RFB | applications due 2020-12-30 (PQOP00100886). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00100886)  
  **Predicted** If a World Bank borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project on the bank's notice list within 730 days. Window closes 2022-10-21.  
  **Happened** 2021-03-01, 131 days later: World Bank project P170409 (Nepal), Periodic Maintenance  of Dolalghat - Chautara NH31-001,Charikot Division, DOR. [OP00119136](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00119136)
- **Saw** 2023-11-12: World Bank project P178926 (Egypt, Arab Republic of), EG-EHCSS-342914-DANDARA-RFP | new grain storage silo with (90) thousand tons capacity, railway & river transportation at Dandara - Quena governorate. | water, sanitation, irrigation, dams | Middle East and North Africa | RFP | applications due 2023-12-31 (PQOP00257241). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00257241)  
  **Predicted** If a World Bank borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project on the bank's notice list within 730 days. Window closes 2025-11-11.  
  **Happened** 2024-08-14, 276 days later: World Bank project P178926 (Egypt, Arab Republic of), Rehabilitation of operating and storage wards &  making one iron and iron sheds and concrete floor For (SAKHA-SAKHA) Seeds Production station The affiliated body / Central Administration for Seed Production
SAKHA Seeds Production Station. [OP00305301](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00305301)
- **Saw** 2023-12-07: World Bank project P178362 (Cote d'Ivoire), CI-CC-PRICI-386905-CW-RFB | TRAVAUX D’ENTRETIEN DES ROUTES RURALES DANS LE DISTRICT DU DENGUELE - PROGRAMME 2024 - 2026 | roads and bridges | Western and Central Africa | RFB | applications due 2024-01-30 (PQOP00261867). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00261867)  
  **Predicted** If a World Bank borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project on the bank's notice list within 730 days. Window closes 2025-12-06.  
  **Happened** 2024-01-19, 43 days later: World Bank project P178362 (Cote d'Ivoire), TRAVAUX D'AMENAGEMENT ET DE BITUMAGE DE LA ROUTE DIANRA - BOUANDOUGOU: ITINERAIRE DIANRA - MISSIDOUGOU (LOT 1) - ITINERAIRE MISSIDOUGOU - BOUANDOUGOU (LOT 2). [OP00269168](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00269168)

Signals with no tender (false alarms): 2024-10-08 World Bank project P178926 (Egypt, Arab Republic of) (PQOP00314642); 2021-01-18 World Bank project P132821 (Eastern and Southern Africa) (PQOP00113141); 2016-01-21 World Bank project P149952 (Georgia) (PQOP00035879).

## Earlier claim
- {"where": "lane w4-devfinance (project level, every notice of the type incl. bid invitations filed under it)", "n_signals": 735, "hit_rate": 0.74, "median_lead_days": 101, "baseline": null, "verdict": "not benched", "text": "prequalification notice -> works invitation of the same project: 74% within two years, median 101 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4bs-iewb-wb-notices.jsonl (62955 tenders). Thresholds: lab/bench.py, top of file.
