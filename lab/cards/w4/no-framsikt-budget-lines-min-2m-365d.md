# PARTIAL: Norway: equipment, IT and vehicle lines of NOK 2 million or more in municipal investment budgets (Framsikt), 365-day window (post hoc)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.45 (95% interval 1.12 to 1.87) over a baseline of 18%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 458 in the file, 433 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 113 of 433 (95% interval 22% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 26%; n=433) |
| Baseline 2: matched organisations without the signal | 11% (167 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.45 (95% interval 1.12 to 1.87) |
| Lift over matched organisations | 2.45 (95% interval 1.79 to 3.36) |
| Lead time (signal to tender) | median 141.0 days; middle half 74.0 to 251.0; 91% at least 30 days ahead (n=113) |
| Real tenders in scope | 22384; caught 169 (0.8%); missed 22215 |
| Of those in Viran's dataset | 296 in scope, 4 caught |

## What to tune: how many days after the budget was published we still wait (180 / 365 / 540)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 458 | 16% (72) | 0.5% (103 of 22384) | 1.52 |
| balanced | 365 | 433 | 26% (113) | 0.8% (169 of 22384) | 1.45 |
| wide | 540 | 340 | 32% (108) | 0.9% (193 of 22384) | 1.43 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 433 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.45 (95% interval 1.12 to 1.87) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.45 (95% interval 1.79 to 3.36) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 141.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-22: before 26% (80 of 306), after 26% (33 of 127)

## Leakage
- Signals with any linked tender: 167. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (3.5%). Signals dated by an archive copy or an estimate: 215. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-22: before 26% (80 of 306), after 26% (33 of 127). Holds.

## Organisations
- 116 organisations in the signals, 116 found as buyers in the corpus (116 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-06: Sola kommune, Budget 2024, adgang: Adgangskontroll (NOK 2,500,000) | Adgangskontroll vann- og avløpsanlegg (NOK 1,500,000). [source](https://pub.framsikt.net/2024/sola/bm-2024-handlings-_og_%C3%B8konomiplan_2024-2027/content/data/investmentgraph/2024/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2024-12-05.  
  **Happened** 2024-08-13, 251 days later: Sola kommune, A23SU - Adgangskontroll og alarmtjenester. [doffin:2024-111522](https://doffin.no/notices/2024-111522)
- **Saw** 2024-11-01: Sandnes kommune, Budget 2025, pasientvarsling: Varslingsanlegg, skoler (NOK 2,200,000) | Oppgradering brannvarslingsanlegg, merking, tiltaksplaner for byggene (NOK 925,000). [source](https://pub.framsikt.net/2025/sandnes/bm-2025-h%C3%B8p25/content/data/investmentgraph/2025/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-11-01.  
  **Happened** 2025-03-22, 141 days later: Sandnes kommune, Rammeavtale for prosjektering, levering, montering og vedlikehold av talevarslingsanlegg. [doffin:2025-104511](https://doffin.no/notices/2025-104511)
- **Saw** 2024-11-01: Sandnes kommune, Budget 2025, nettverk: Oppgradering trådløst nett, bo- og aktivitetssentre (NOK 4,200,000). [source](https://pub.framsikt.net/2025/sandnes/bm-2025-h%C3%B8p25/content/data/investmentgraph/2025/s1/investering/0/2.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-11-01.  
  **Happened** 2025-01-14, 74 days later: Sandnes kommune, Anskaffelse av nettverk som tjeneste. [doffin:2025-100427](https://doffin.no/notices/2025-100427)
- **Saw** 2024-11-16: Steinkjer kommune, Budget 2025, pasientvarsling: Pasientvarslingsanlegg / trygghetsalarmer (NOK 3,000,000). [source](https://pub.framsikt.net/2025/steinkjerny/bm-2025-steinkjer_kommune_budsjett_2025_-_%C3%B8kplan_25-28/content/data/investmentgraph/2025/s1/investering/0/30.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-11-16.  
  **Happened** 2024-12-17, 31 days later: Værnesregionen Innkjøp ; Stjørdal kommune ; Frosta kommune ; Meråker kommune ; Selbu kommune ; Tydal kommune.no ; Holtålen kommune ; Flatanger kommune ; Frøya kommune ; Heim kommune ; Høylandet kommune ; Inderøy kommune ; Leka kommune ; Levanger kommune ; Lierne kommune ; Malvik kommune ; Namsos kommune ; Nærøysund kommune ; Oppdal kommune ; Overhalla kommune ; Osen kommune ; Rennebu kommune ; Snåsa kommune ; Steinkjer kommune ; Verdal kommune ; Grong kommune ; Namsskogan kommune ; Orkland kommune ; Røyrvik kommune ; Kongsberg kommune ; Flesberg kommune ; Sigdal kommune ; Hjartdal kommune ; Notodden kommune ; Rollag kommune ; Nore og Uvedal kommune, Anskaffelse av brukernært utstyr og pasientvarslingsanlegg. [doffin:2024-118104](https://doffin.no/notices/2024-118104)
- **Saw** 2025-10-02: Bærum kommune, Budget 2026, lekeplass: Barnehager – oppgradering av lekeapparater (NOK 3,500,000). [source](https://pub.framsikt.net/2026/baerum/bm-2026-bop2026-2029/content/data/investmentgraph/2026/s1/investering/0/20.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-10-02.  
  **Happened** 2026-08-19, 321 days later: Bærum kommune, Rammeavtale for vedlikeholdstjenester av lekeplassutstyr. [doffin:2026-113184](https://doffin.no/notices/2026-113184)

Signals with no tender (false alarms): 2025-01-24 Alver kommune; 2024-11-15 Karasjok kommune; 2021-11-25 Sandefjord kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.
