# PARTIAL: A maker leaves a product line: owners named on TED must re-buy

**Idea.** When a maker stops making or supporting a capital device, the hospitals that own it tender a replacement of that device class.
**Rule.** If a maker announces it leaves a capital device line, expect each known owner to publish a competition notice for that device class (CPV 33 or 38) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Maker announcements (Getinge year-end report 2024, Medtronic release Feb 2024, ANSM notice on Siemens Dimension Vista, Getinge CS300 letter) joined to owners named in TED notices

**Verdict: PARTIAL.** fails: enough signals (14 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 0.74 (95% interval 0.28 to 1.98) over a baseline of 40%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.36 (95% interval 0.40 to 4.65) over a baseline of 20%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-02-20: before 40% (4 of 10), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 70 in the file, 14 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 4 of 14 (95% interval 12% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 29%; n=14) |
| Baseline 2: matched organisations without the signal | 20% (279 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 0.74 (95% interval 0.28 to 1.98) |
| Lift over matched organisations | 1.36 (95% interval 0.40 to 4.65) |
| Lead time (signal to tender) | median 395.0 days; middle half 261.0 to 520.2; 75% at least 30 days ahead (n=4) |
| Real tenders in scope | 3473; caught 20 (0.6%); missed 3453 |
| Of those in Viran's dataset | 85 in scope, 1 caught |

## What to tune: how long after the exit we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 70 | 7.1% (5) | 0.2% (8 of 3473) | 0.82 |
| balanced | 730 | 14 | 29% (4) | 0.6% (20 of 3473) | 0.74 |
| wide | 1000 | 10 | 40% (4) | 0.8% (28 of 3473) | 0.64 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 14 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 12% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.74 (95% interval 0.28 to 1.98) over a baseline of 40%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.36 (95% interval 0.40 to 4.65) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 4 of 70 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 395.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-20: before 40% (4 of 10), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 4. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-20: before 40% (4 of 10), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 69 organisations in the signals, 69 found as buyers in the corpus (69 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-20: SPITAL CLINIC DE BOLI INFECTIOASE "SF. PARASCHEVA", IASI, Medtronic exits ventilators (Puritan Bennett 840/980). Owner known from its own TED notices naming the product (165563-2023, 366659-2023, 34987-2023; first 2023-01-18). Predicted: ICU ventilator tender.. [source](https://news.medtronic.com/Ventilator-Business-Changes-February-2024)  
  **Predicted** If a maker announces it leaves a capital device line, expect each known owner to publish a competition notice for that device class (CPV 33 or 38) within 730 days. Window closes 2026-02-19.  
  **Happened** 2025-01-24, 339 days later: SPITAL CLINIC DE BOLI INFECTIOASE "SF. PARASCHEVA", IASI, ACORD CADRU DE FURNIZARE APARATURA SI DISPOZITIVE MEDICALE IN SPITALUL CLINIC DE BOLI INFECTIOASE ,,SF.PARASCHEVA’’ IASI-CU CLAUZA SUSPENSIVA. [ted:50376-2025](https://ted.europa.eu/en/notice/-/detail/50376-2025)
- **Saw** 2024-02-20: Wojewódzki Szpital Zespolony w Kielcach, Medtronic exits ventilators (Puritan Bennett 840/980). Owner known from its own TED notices naming the product (715904-2023; first 2023-11-24). Predicted: ICU ventilator tender.. [source](https://news.medtronic.com/Ventilator-Business-Changes-February-2024)  
  **Predicted** If a maker announces it leaves a capital device line, expect each known owner to publish a competition notice for that device class (CPV 33 or 38) within 730 days. Window closes 2026-02-19.  
  **Happened** 2024-03-18, 27 days later: Wojewódzki Szpital Zespolony w Kielcach, Zakup i dostawa różnego sprzętu jednorazowego użytku dla potrzeb Wojewódzkiego Szpitala Zespolonego w Kielcach. [ted:160051-2024](https://ted.europa.eu/en/notice/-/detail/160051-2024)
- **Saw** 2024-02-20: SPITALUL MUNICIPAL DR. ALEXANDRU SIMIONESCU HUNEDOARA, Medtronic exits ventilators (Puritan Bennett 840/980). Owner known from its own TED notices naming the product (135586-2023; first 2023-03-06). Predicted: ICU ventilator tender.. [source](https://news.medtronic.com/Ventilator-Business-Changes-February-2024)  
  **Predicted** If a maker announces it leaves a capital device line, expect each known owner to publish a competition notice for that device class (CPV 33 or 38) within 730 days. Window closes 2026-02-19.  
  **Happened** 2025-05-16, 451 days later: SPITALUL MUNICIPAL DR. ALEXANDRU SIMIONESCU HUNEDOARA, MATERIALE SANITARE 2. [ted:315168-2025](https://ted.europa.eu/en/notice/-/detail/315168-2025)
- **Saw** 2024-02-20: SPITALUL CLINIC NICOLAE MALAXA, Medtronic exits ventilators (Puritan Bennett 840/980). Owner known from its own TED notices naming the product (392222-2023; first 2023-06-30). Predicted: ICU ventilator tender.. [source](https://news.medtronic.com/Ventilator-Business-Changes-February-2024)  
  **Predicted** If a maker announces it leaves a capital device line, expect each known owner to publish a competition notice for that device class (CPV 33 or 38) within 730 days. Window closes 2026-02-19.  
  **Happened** 2026-02-17, 728 days later: SPITALUL CLINIC NICOLAE MALAXA, Materiale sanitare/dispozitive medicale. [ted:113153-2026](https://ted.europa.eu/en/notice/-/detail/113153-2026)

Signals with no tender (false alarms): 2024-02-20 ARNAS "G. Brotzu"; 2024-02-20 Spitalul Clinic de Pneumoftiziologie Iasi; 2024-06-01 10 Wojskowy Szpital Kliniczny z Polikliniką Samodzielny Publiczny Zakład Opieki Zdrowotnej.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824762-2026](https://ted.europa.eu/en/notice/-/detail/824762-2026) 2026-11-27; [ted:825499-2026](https://ted.europa.eu/en/notice/-/detail/825499-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row supplier-exit; supplier-exit.md owner join", "n_signals": 70, "hit_rate": 0.14, "median_lead_days": 579.5, "baseline": 0.12, "verdict": "PARTIAL", "text": "owner join: PB 840/980 owners 6/10 vs 47/162 owners of other makes; Siemens owners 3/49 vs 17/258; Getinge HLM owners 1/7 vs 3/118; CS300 0/4 vs 1/10. Class level: heart-lung machine tenders x3.0 vs four control classes 18-21 months after the exit"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
