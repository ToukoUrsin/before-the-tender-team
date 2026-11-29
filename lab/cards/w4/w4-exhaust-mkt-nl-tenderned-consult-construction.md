# DEAD: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (construction only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.93 to 1.07, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 71% of random days are followed by one inside the window, so the best possible lift is 1.41 and the measured one is 1.00

| | |
|---|---|
| Signals | 864 in the file, 627 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 446 of 627 (95% interval 67% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 71% (organisation level; after the signal: 71%; n=627) |
| Baseline 2: matched organisations without the signal | 49% (330 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.00 (95% interval 0.93 to 1.07) |
| Lift over matched organisations | 1.44 (95% interval 1.32 to 1.59) |
| Lead time (signal to tender) | median 64.5 days; middle half 22.0 to 142.5; 69% at least 30 days ahead (n=446) |
| Real tenders in scope | 24754; caught 1983 (8.0%); missed 22771 |
| Of those in Viran's dataset | 192 in scope, 16 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 735 | 58% (427) | 5.8% (1439 of 24754) | 0.95 |
| balanced | 365 | 627 | 71% (446) | 8.0% (1983 of 24754) | 1.00 |
| wide | 540 | 548 | 76% (417) | 9.2% (2275 of 24754) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 627 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 67% to 75% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.93 to 1.07) over a baseline of 71%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.44 (95% interval 1.32 to 1.59) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-22: before 64% (282 of 439), after 87% (164 of 188)

## Leakage
- Signals with any linked tender: 691. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 51 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-22: before 64% (282 of 439), after 87% (164 of 188). Holds.

## Organisations
- 254 organisations in the signals, 250 found as buyers in the corpus (250 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-05: Rijksvastgoedbedrijf, 23600 PPS Kamp Nieuw-Milligen te Uddel (marktconsultatie) | CPV 45000000 45216200 45300000 55500000 71000000 (TN-405297). [source](https://www.tenderned.nl/aankondigingen/overzicht/293488)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-04-04.  
  **Happened** 2023-04-11, 6 days later: Rijksvastgoedbedrijf, 22426 | Onderhoud buiten de celvlakken Penitentiaire Inrichting te Dordrecht. [tenderned:294586](https://www.tenderned.nl/aankondigingen/overzicht/294586)
- **Saw** 2023-11-23: Gemeente Venlo, Aanleg collectorveld | CPV 45212200 39293300 44622000 45212221 (TN-440410). [source](https://www.tenderned.nl/aankondigingen/overzicht/317724)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-11-22.  
  **Happened** 2024-04-12, 141 days later: Gemeente Venlo, MFC Hout-Blerick. [ted:217056-2024](https://ted.europa.eu/en/notice/-/detail/217056-2024)
- **Saw** 2024-05-02: Gemeente Utrecht, Samenwerking en Innovatie van Verkeers en VervoersModellen door Overheden (SIVMO) | CPV 71300000 34972000 48460000 72300000 73100000 (TN-465608). [source](https://www.tenderned.nl/aankondigingen/overzicht/335143)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-05-02.  
  **Happened** 2024-05-24, 22 days later: Gemeente Utrecht, Verificatie en uitbreidingsontwerp De Meernbrug te Utrecht. [ted:307414-2024](https://ted.europa.eu/en/notice/-/detail/307414-2024)
- **Saw** 2025-04-15: Gemeente Groningen, Afdeling Stadsingenieurs, Markconsultatie Groot onderhoud Vismarkt | CPV 45200000 (TN-519939). [source](https://www.tenderned.nl/aankondigingen/overzicht/374887)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-04-15.  
  **Happened** 2025-06-18, 64 days later: Gemeente Groningen, Nieuwbouw IKC Meeroevers. [ted:395376-2025](https://ted.europa.eu/en/notice/-/detail/395376-2025)
- **Saw** 2025-11-26: Gemeente Utrecht, Marktconsultatie Onderhoud Elementenverharding | CPV 45000000 45233210 45233220 45233250 45233260 (TN-559364). [source](https://www.tenderned.nl/aankondigingen/overzicht/402785)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-11-26.  
  **Happened** 2026-07-15, 231 days later: Gemeente Utrecht, Renovatie schoolgebouw Nobeldwarsstraat 9 – Aannemer Bouwteam. [ted:488202-2026](https://ted.europa.eu/en/notice/-/detail/488202-2026)

Signals with no tender (false alarms): 2021-01-08 Gemeente Amstelveen (TN-295493); 2022-02-25 Provincie Noord-Brabant (TN-350075); 2023-04-01 Gemeente Noordoostpolder (TN-405265).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:825162-2026](https://ted.europa.eu/en/notice/-/detail/825162-2026) 2026-11-27; [ted:825456-2026](https://ted.europa.eu/en/notice/-/detail/825456-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
