# DEAD: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (IT only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.10, interval 0.99 to 1.22, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1295 in the file, 943 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 408 of 943 (95% interval 40% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 43%; n=943) |
| Baseline 2: matched organisations without the signal | 30% (376 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.10 (95% interval 0.99 to 1.22) |
| Lift over matched organisations | 1.43 (95% interval 1.26 to 1.61) |
| Lead time (signal to tender) | median 125.5 days; middle half 68.8 to 210.0; 88% at least 30 days ahead (n=408) |
| Real tenders in scope | 30510; caught 987 (3.2%); missed 29523 |
| Of those in Viran's dataset | 215 in scope, 11 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1108 | 32% (358) | 2.1% (630 of 30510) | 1.14 |
| balanced | 365 | 943 | 43% (408) | 3.2% (987 of 30510) | 1.10 |
| wide | 540 | 789 | 47% (369) | 3.7% (1131 of 30510) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 943 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 40% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 0.99 to 1.22) over a baseline of 39%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.43 (95% interval 1.26 to 1.61) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-18: before 33% (217 of 660), after 67% (191 of 283)

## Leakage
- Signals with any linked tender: 833. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 16 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-18: before 33% (217 of 660), after 67% (191 of 283). Holds.

## Organisations
- 415 organisations in the signals, 410 found as buyers in the corpus (409 exact name, 1 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-21: Ministerie van Infrastructuur en Waterstaat, MARKTCONSULTATIE Raamovereenkomst Security Diensten | CPV 72000000 48000000 79212000 (TN-333054). [source](https://www.tenderned.nl/aankondigingen/overzicht/241685)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2022-10-21.  
  **Happened** 2022-08-11, 294 days later: Ministerie van Infrastructuur en Waterstaat, Raamovereenkomst Securitydiensten. [tenderned:269466](https://www.tenderned.nl/aankondigingen/overzicht/269466)
- **Saw** 2021-11-11: UWV, Dienstverlening applicatie RINA (EESSI) | CPV 72200000 48200000 48400000 (TN-336479). [source](https://www.tenderned.nl/aankondigingen/overzicht/243870)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2022-11-11.  
  **Happened** 2021-12-08, 27 days later: UWV, Dienstverlening applicatie RINA (EESSI). [tenderned:246327](https://www.tenderned.nl/aankondigingen/overzicht/246327)
- **Saw** 2025-01-20: gemeente 's-Hertogenbosch, Vervanging applicatie Bewindvoering | CPV 48000000 48400000 (TN-506978). [source](https://www.tenderned.nl/aankondigingen/overzicht/364353)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-01-20.  
  **Happened** 2025-08-18, 210 days later: gemeente 's-Hertogenbosch, CRM-applicatie. [ted:535887-2025](https://ted.europa.eu/en/notice/-/detail/535887-2025)
- **Saw** 2025-01-22: Avans Hogeschool te Tilburg, Services voor Business continuity management (BCM) and Disaster Recovery Program (DRP) | CPV 72000000 72315000 (TN-507272). [source](https://www.tenderned.nl/aankondigingen/overzicht/364718)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-05-27, 125 days later: Avans Hogeschool te Tilburg, Services voor Business continuity management (BCM) and Disaster Recovery Program (DRP). [ted:342677-2025](https://ted.europa.eu/en/notice/-/detail/342677-2025)
- **Saw** 2025-06-11: gemeente 's-Hertogenbosch, Vacature, matching & monitoring Mens & Werk | CPV 48000000 48400000 (TN-531800). [source](https://www.tenderned.nl/aankondigingen/overzicht/382112)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-06-11.  
  **Happened** 2025-08-18, 68 days later: gemeente 's-Hertogenbosch, Vacature, matching & monitoring Mens & Werk. [ted:535938-2025](https://ted.europa.eu/en/notice/-/detail/535938-2025)

Signals with no tender (false alarms): 2021-01-13 De Dienst voor het kadaster en de openbare registers (het Kadaster) (TN-296721); 2022-04-24 Gemeente Delft (TN-359233); 2024-01-04 CAK (TN-446328).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824753-2026](https://ted.europa.eu/en/notice/-/detail/824753-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
