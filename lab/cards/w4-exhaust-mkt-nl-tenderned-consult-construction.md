# DEAD: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (construction only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.03, interval 0.96 to 1.10, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 68% of random days are followed by one inside the window, so the best possible lift is 1.47 and the measured one is 1.03

| | |
|---|---|
| Signals | 925 in the file, 669 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 469 of 669 (95% interval 67% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 68% (organisation level; after the signal: 70%; n=669) |
| Baseline 2: matched organisations without the signal | 50% (334 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.03 (95% interval 0.96 to 1.10) |
| Lift over matched organisations | 1.39 (95% interval 1.27 to 1.52) |
| Lead time (signal to tender) | median 67.0 days; middle half 24.0 to 144.0; 70% at least 30 days ahead (n=469) |
| Real tenders in scope | 25663; caught 2034 (7.9%); missed 23629 |
| Of those in Viran's dataset | 198 in scope, 16 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 787 | 57% (450) | 5.8% (1480 of 25663) | 0.99 |
| balanced | 365 | 669 | 70% (469) | 7.9% (2034 of 25663) | 1.03 |
| wide | 540 | 581 | 75% (434) | 9.1% (2327 of 25663) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 669 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 67% to 73% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.03 (95% interval 0.96 to 1.10) over a baseline of 68%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.39 (95% interval 1.27 to 1.52) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 67.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-27: before 63% (295 of 470), after 87% (174 of 199)

## Leakage
- Signals with any linked tender: 734. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 52 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-27: before 63% (295 of 470), after 87% (174 of 199). Holds.

## Organisations
- 267 organisations in the signals, 263 found as buyers in the corpus (263 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-08: Gemeente Zaanstad, Mede Opdrachtgeverschap 38 woningen de Vrije Watering – Poelenburg Oost | CPV 45211300 (TN-390266). [source](https://www.tenderned.nl/aankondigingen/overzicht/282089)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2023-12-08.  
  **Happened** 2023-05-01, 144 days later: Gemeente Zaanstad, Herinrichting Noorderhoofdstraat e.o. in Krommenie. [tenderned:296539](https://www.tenderned.nl/aankondigingen/overzicht/296539)
- **Saw** 2023-04-07: Gemeente Haarlemmermeer, Realisatie gemeentehuis Haarlemmermeer | CPV 45000000 50700000 (TN-405134). [source](https://www.tenderned.nl/aankondigingen/overzicht/294099)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-04-06.  
  **Happened** 2023-12-08, 245 days later: Gemeente Haarlemmermeer, PARK21 - De Parkkamer. [ted:746903-2023](https://ted.europa.eu/en/notice/-/detail/746903-2023)
- **Saw** 2023-05-26: Hoogheemraadschap van Rijnland, Project AWZI Haarlem Waarderpolder (DIG-14187) | CPV 45220000 45252210 (TN-413115). [source](https://www.tenderned.nl/aankondigingen/overzicht/299047)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-05-25.  
  **Happened** 2023-06-01, 6 days later: Hoogheemraadschap van Rijnland, Kadeverbetering Schinkelpolder (DIG-14081). [tenderned:299555](https://www.tenderned.nl/aankondigingen/overzicht/299555)
- **Saw** 2024-10-03: Gemeente Utrecht, Installatietechnisch energieneutraal maken brandweerkazerne Belcampostraat 10 | CPV 45300000 (TN-488931). [source](https://www.tenderned.nl/aankondigingen/overzicht/351836)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-10-03.  
  **Happened** 2024-12-09, 67 days later: Gemeente Utrecht, Leveren, aanbrengen, reparatie en onderhoud hekwerken. [ted:751166-2024](https://ted.europa.eu/en/notice/-/detail/751166-2024)
- **Saw** 2025-10-27: Rijkswaterstaat Grote Projecten en Onderhoud, AT-2025-19 Markconsultatie Experiment Irenesluis | CPV 45240000 (TN-553770). [source](https://www.tenderned.nl/aankondigingen/overzicht/398613)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-27.  
  **Happened** 2025-11-20, 24 days later: Rijkswaterstaat Grote Projecten en Onderhoud, 31209394 Zandsuppletie Galgeplaat en Slikken van den Dortsman. [ted:769715-2025](https://ted.europa.eu/en/notice/-/detail/769715-2025)

Signals with no tender (false alarms): 2021-01-08 Gemeente Amstelveen (TN-295493); 2022-02-25 Provincie Noord-Brabant (TN-350075); 2023-04-05 Gemeente Hoeksche Waard (TN-405321).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824805-2026](https://ted.europa.eu/en/notice/-/detail/824805-2026) 2026-11-27; [ted:825162-2026](https://ted.europa.eu/en/notice/-/detail/825162-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
