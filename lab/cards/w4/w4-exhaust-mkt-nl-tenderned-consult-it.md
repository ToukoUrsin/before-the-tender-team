# DEAD: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (it only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.04, interval 0.93 to 1.16, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1199 in the file, 865 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 371 of 865 (95% interval 40% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 43%; n=865) |
| Baseline 2: matched organisations without the signal | 32% (374 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 1.04 (95% interval 0.93 to 1.16) |
| Lift over matched organisations | 1.36 (95% interval 1.20 to 1.53) |
| Lead time (signal to tender) | median 123.0 days; middle half 66.5 to 211.0; 87% at least 30 days ahead (n=371) |
| Real tenders in scope | 29864; caught 908 (3.0%); missed 28956 |
| Of those in Viran's dataset | 214 in scope, 8 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1020 | 32% (331) | 2.0% (594 of 29864) | 1.09 |
| balanced | 365 | 865 | 43% (371) | 3.0% (908 of 29864) | 1.04 |
| wide | 540 | 724 | 46% (336) | 3.5% (1039 of 29864) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 865 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 40% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.04 (95% interval 0.93 to 1.16) over a baseline of 41%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.36 (95% interval 1.20 to 1.53) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-18: before 33% (197 of 605), after 67% (174 of 260)

## Leakage
- Signals with any linked tender: 777. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 16 (4.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-18: before 33% (197 of 605), after 67% (174 of 260). Holds.

## Organisations
- 394 organisations in the signals, 389 found as buyers in the corpus (388 exact name, 1 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-04: Rijkswaterstaat Centrale Informatievoorziening, Marktconsultatie Enterprise Asset Management | CPV 72000000 48000000 (TN-299659). [source](https://www.tenderned.nl/aankondigingen/overzicht/218674)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2022-02-04.  
  **Happened** 2021-09-03, 211 days later: Rijkswaterstaat Centrale Informatievoorziening, Marktconsultatie analyse marktlandschap programma Industriële Automatisering Sourcing. [tenderned:237461](https://www.tenderned.nl/aankondigingen/overzicht/237461)
- **Saw** 2024-03-25: WIJ Groningen, Marktverkenning omgevingsgerichte applicatie | CPV 72000000 48900000 72262000 (TN-457751). [source](https://www.tenderned.nl/aankondigingen/overzicht/330381)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-03-25.  
  **Happened** 2025-01-16, 297 days later: WIJ Groningen, Europees openbare aanbesteding Omgevingsgerichte Oplossing. [ted:30937-2025](https://ted.europa.eu/en/notice/-/detail/30937-2025)
- **Saw** 2024-05-17: ProRail B.V., Marktconsultatie - Landelijk - Applicant Tracking System (ATS) | CPV 72260000 72000000 (TN-461421). [source](https://www.tenderned.nl/aankondigingen/overzicht/336680)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-05-17.  
  **Happened** 2024-07-22, 66 days later: ProRail B.V., Landelijk - Raamovereenkomst ProRail prestatiedashboard (RaPPd). [ted:436783-2024](https://ted.europa.eu/en/notice/-/detail/436783-2024)
- **Saw** 2025-04-10: Gemeente Amersfoort, Enterprise Management Systeem | CPV 72000000 (TN-520272). [source](https://www.tenderned.nl/aankondigingen/overzicht/374363)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-04-10.  
  **Happened** 2025-05-02, 22 days later: Gemeente Amersfoort, Diagnose en Matching applicatie. [ted:285166-2025](https://ted.europa.eu/en/notice/-/detail/285166-2025)
- **Saw** 2025-10-31: Gemeente Utrecht, Beheer en onderhoud PSIM Prismata | CPV 72212730 48730000 50700000 (TN-554539). [source](https://www.tenderned.nl/aankondigingen/overzicht/399388)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-03-03, 123 days later: Gemeente Utrecht, Leerplatform. [ted:145357-2026](https://ted.europa.eu/en/notice/-/detail/145357-2026)

Signals with no tender (false alarms): 2021-01-13 De Dienst voor het kadaster en de openbare registers (het Kadaster) (TN-296721); 2022-04-23 Gemeente Lansingerland (TN-358533); 2023-12-22 Stichting ICTU (TN-441998).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824753-2026](https://ted.europa.eu/en/notice/-/detail/824753-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
