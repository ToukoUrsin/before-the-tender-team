# PARTIAL: Sweden: requests for information on e-Avrop, then any call of the buyer on TED in the same CPV group

**Idea.** A Swedish buyer that publishes a request for information (RFI) on e-Avrop is preparing a call; the call above the EU threshold shows up on TED.
**Rule.** If a Swedish buyer publishes a request for information on e-Avrop, expect a call of the same buyer on TED in the same CPV group (first three digits) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** e-Avrop (Sweden) public RFI pages, no login

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.49 (95% interval 1.40 to 1.58) over a baseline of 45%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1789 in the file, 1699 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 1139 of 1699 (95% interval 65% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 67%; n=1699) |
| Baseline 2: matched organisations without the signal | 37% (370 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 1.49 (95% interval 1.40 to 1.58) |
| Lift over matched organisations | 1.81 (95% interval 1.69 to 1.94) |
| Lead time (signal to tender) | median 71.0 days; middle half 26.5 to 147.5; 73% at least 30 days ahead (n=1139) |
| Real tenders in scope | 13049; caught 2489 (19%); missed 10560 |
| Of those in Viran's dataset | 463 in scope, 177 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1743 | 54% (941) | 12% (1619 of 13049) | 1.56 |
| balanced | 365 | 1699 | 67% (1139) | 19% (2489 of 13049) | 1.49 |
| wide | 540 | 1442 | 71% (1023) | 22% (2860 of 13049) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1699 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 65% to 69% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.49 (95% interval 1.40 to 1.58) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.81 (95% interval 1.69 to 1.94) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-12: before 64% (760 of 1190), after 74% (379 of 509)

## Leakage
- Signals with any linked tender: 1341. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 78 (6.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-12: before 64% (760 of 1190), after 74% (379 of 509). Holds.

## Organisations
- 167 organisations in the signals, 150 found as buyers in the corpus (147 exact name, 2 by name inside name, 1 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-04: Ängelholms kommun, Presentation inför arkitekt- och entreprenadstävling för nytt Stadshus i Ängelholms kommun. (EAVROP-RFI-2205). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2205)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect a call of the same buyer on TED in the same CPV group (first three digits) within 365 days. Window closes 2023-11-04.  
  **Happened** 2023-07-07, 245 days later: Ängelholms kommun, Hyreslägenheter Lundvivan, Munka Ljungby. [ted:411383-2023](https://ted.europa.eu/en/notice/-/detail/411383-2023)
- **Saw** 2023-12-11: Ellevio AB, Ellevio söker dialog med potentiella samarbetspartners för att stärka elnätet på Västkusten (EAVROP-RFI-2698). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2698)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect a call of the same buyer on TED in the same CPV group (first three digits) within 365 days. Window closes 2024-12-10.  
  **Happened** 2023-12-20, 9 days later: Ellevio AB, Anslutning 33kV Bredäng & Stensätravägen. [ted:773949-2023](https://ted.europa.eu/en/notice/-/detail/773949-2023)
- **Saw** 2024-04-11: Länstrafiken i Västerbotten AB, Region Västerbotten Linje 22 (EAVROP-RFI-2834). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=2834)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect a call of the same buyer on TED in the same CPV group (first three digits) within 365 days. Window closes 2025-04-11.  
  **Happened** 2024-06-21, 71 days later: Länstrafiken i Västerbotten AB, Region Västerbotten Linje 22. [ted:367632-2024](https://ted.europa.eu/en/notice/-/detail/367632-2024)
- **Saw** 2025-05-16: Västerås stad, Externremiss IT-infrastruktur (ITSOS, ITA, ITD) (EAVROP-RFI-3414). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=3414)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect a call of the same buyer on TED in the same CPV group (first three digits) within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-10-10, 147 days later: Västerås stad, Systemintegration för fastighetsautomation. [ted:667070-2025](https://ted.europa.eu/en/notice/-/detail/667070-2025)
- **Saw** 2025-11-12: Vattenfall Eldistribution AB, PL12 S4 Bastusel-Slagnäs (EAVROP-RFI-3500). [source](https://www.e-avrop.com/e-Upphandling/leverantor/RFI/rfi.aspx?id=3500)  
  **Predicted** If a Swedish buyer publishes a request for information on e-Avrop, expect a call of the same buyer on TED in the same CPV group (first three digits) within 365 days. Window closes 2026-11-12.  
  **Happened** 2025-12-08, 26 days later: Vattenfall Eldistribution AB, Annonserat förhandlat inköpssystem (AFIS) - Regionnät Kabel och Ledning. [ted:813795-2025](https://ted.europa.eu/en/notice/-/detail/813795-2025)

Signals with no tender (false alarms): 2021-09-22 Upphandlingsenheten Mora, Orsa, Älvdalen (EAVROP-RFI-1767); 2022-11-18 Sundsvalls kommun (EAVROP-RFI-2200); 2024-06-12 Kemikalieinspektionen (EAVROP-RFI-2954).
Tenders with no signal (misses): [ted:824955-2026](https://ted.europa.eu/en/notice/-/detail/824955-2026) 2026-11-27; [ted:824984-2026](https://ted.europa.eu/en/notice/-/detail/824984-2026) 2026-11-27; [ted:825375-2026](https://ted.europa.eu/en/notice/-/detail/825375-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
