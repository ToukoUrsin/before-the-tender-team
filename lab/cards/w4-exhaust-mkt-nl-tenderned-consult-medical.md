# PARTIAL: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (medical and lab only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 1.01 to 1.30) over a baseline of 46%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 714 in the file, 497 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 265 of 497 (95% interval 49% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 53%; n=497) |
| Baseline 2: matched organisations without the signal | 24% (338 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.15 (95% interval 1.01 to 1.30) |
| Lift over matched organisations | 2.17 (95% interval 1.83 to 2.59) |
| Lead time (signal to tender) | median 98.0 days; middle half 28.0 to 176.0; 73% at least 30 days ahead (n=265) |
| Real tenders in scope | 21776; caught 664 (3.0%); missed 21112 |
| Of those in Viran's dataset | 162 in scope, 40 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 591 | 43% (256) | 2.3% (497 of 21776) | 1.19 |
| balanced | 365 | 497 | 53% (265) | 3.0% (664 of 21776) | 1.15 |
| wide | 540 | 420 | 58% (244) | 3.3% (723 of 21776) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 497 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 49% to 58% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 1.01 to 1.30) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.17 (95% interval 1.83 to 2.59) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-10: before 47% (162 of 348), after 69% (103 of 149)

## Leakage
- Signals with any linked tender: 481. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (7.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-10: before 47% (162 of 348), after 69% (103 of 149). Holds.

## Organisations
- 219 organisations in the signals, 219 found as buyers in the corpus (219 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-05: Erasmus MC, Operatiemicroscopen Erasmus MC | CPV 33162000 (TN-477743). [source](https://www.tenderned.nl/aankondigingen/overzicht/345343)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-08-05.  
  **Happened** 2024-09-02, 28 days later: Erasmus MC, Continue Nierfunctie Vervangende Therapie IC volwassenen. [ted:524711-2024](https://ted.europa.eu/en/notice/-/detail/524711-2024)
- **Saw** 2025-06-10: De Dienst voor het kadaster en de openbare registers (het Kadaster), Marktconsultatie Geodetische meetapparatuur t.b.v. het Kadaster | CPV 38296000 (TN-530739). [source](https://www.tenderned.nl/aankondigingen/overzicht/381914)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-06-10.  
  **Happened** 2026-03-02, 265 days later: De Dienst voor het kadaster en de openbare registers (het Kadaster), Geodetische meetapparatuur. [ted:143739-2026](https://ted.europa.eu/en/notice/-/detail/143739-2026)
- **Saw** 2025-09-10: Belastingdienst, IUC Belastingdienst, Voorselectie- en basistests | CPV 33156000 (TN-545510). [source](https://www.tenderned.nl/aankondigingen/overzicht/392187)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-09-10.  
  **Happened** 2026-03-05, 176 days later: Belastingdienst, IUC Belastingdienst, Narcoticatesten Douane. [ted:154795-2026](https://ted.europa.eu/en/notice/-/detail/154795-2026)
- **Saw** 2025-10-02: Gemeente Zaanstad, Marktconsultatie specialistische jeughulp segment B | CPV 85000000 85311300 (TN-549836). [source](https://www.tenderned.nl/aankondigingen/overzicht/395328)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-02.  
  **Happened** 2025-10-09, 7 days later: Gemeente Zaanstad, Wmo Maatwerk 2026 Regio Zaanstreek-Waterland. [ted:661589-2025](https://ted.europa.eu/en/notice/-/detail/661589-2025)
- **Saw** 2025-10-23: Gemeente Ede, Maatschappelijke Opvang Valleiregio | CPV 85311000 (TN-553003). [source](https://www.tenderned.nl/aankondigingen/overzicht/398170)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-23.  
  **Happened** 2026-01-29, 98 days later: Gemeente Ede, Tijdelijk intensief outreachend jongerenwerk in de gemeente Ede. [tenderned:410253](https://www.tenderned.nl/aankondigingen/overzicht/410253)

Signals with no tender (false alarms): 2021-01-25 Gemeente Utrechtse Heuvelrug (TN-298160); 2022-09-11 N.V. Nederlandse Gasunie (TN-376512); 2024-03-12 Rijkswaterstaat (TN-455627).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824805-2026](https://ted.europa.eu/en/notice/-/detail/824805-2026) 2026-11-27; [ted:825022-2026](https://ted.europa.eu/en/notice/-/detail/825022-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
