# PARTIAL: TED prior notices with a planned date: medical, same 8-digit CPV

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: lead time (median 25.0 days (need 30))

| | |
|---|---|
| Signals | 3755 in the file, 3266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 2553 of 3266 (95% interval 77% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 51% (organisation level; after the signal: 78%; n=3266) |
| Baseline 2: matched organisations without the signal | 11% (1343 control organisations) |
| Same organisations, same length of time just before the signal | 61% |
| Lift over random days | 1.54 (95% interval 1.48 to 1.60) |
| Lift over matched organisations | 7.42 (95% interval 6.70 to 8.21) |
| Lead time (signal to tender) | median 25.0 days; middle half 7.0 to 54.0; 45% at least 30 days ahead (n=2553) |
| Real tenders in scope | 66143; caught 5764 (8.7%); missed 60379 |
| Of those in Viran's dataset | 1612 in scope, 207 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3439 | 68% (2351) | 6.9% (4590 of 66143) | 1.62 |
| balanced | 90 | 3266 | 78% (2553) | 8.7% (5764 of 66143) | 1.54 |
| wide | 270 | 2709 | 85% (2296) | 10% (6804 of 66143) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3266 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 77% to 80% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.54 (95% interval 1.48 to 1.60) over a baseline of 51%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.42 (95% interval 6.70 to 8.21) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-09: before 78% (1776 of 2288), after 79% (777 of 978)

## Leakage
- Signals with any linked tender: 3066. Tender on or before the signal (and none after): 41. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 572 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3755.

## Out of time
- cut 2025-09-09: before 78% (1776 of 2288), after 79% (777 of 978). Holds.

## Organisations
- 516 organisations in the signals, 516 found as buyers in the corpus (200 exact name, 1 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-14: SPITALUL CLINIC JUDETEAN DE URGENTA"SFANTUL IOAN CEL NOU"SUCEAVA, Romania – X-ray devices – Contract de achizitie publica de furnizare aparatura medicala - RX digital | planned date of the contract notice (BT-127): 2024-05-30 | notice type pin-only (282960-2024). [source](https://ted.europa.eu/en/notice/-/detail/282960-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-08-28.  
  **Happened** 2024-05-17, 3 days later: SPITALUL JUDETEAN DE URGENTA"SFANTUL IOAN CEL NOU"SUCEAVA, Contract de achizitie publica de furnizare aparatura medicala  - RX digital. [ted:293449-2024](https://ted.europa.eu/en/notice/-/detail/293449-2024)
- **Saw** 2024-07-25: Latvijas Biozinātņu un tehnoloģiju universitāte, Latvia – Pharmaceutical products – Dažādu reaģentu un materiālu piegāde LBTU vajadzībām studiju un zinātniskam darbam | planned date of the contract notice (BT-127): 2024-08-09 | notice type pin-only (447906-2024). [source](https://ted.europa.eu/en/notice/-/detail/447906-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-11-07.  
  **Happened** 2024-08-19, 25 days later: Latvijas Biozinātņu un tehnoloģiju universitāte, Stimufola piegāde Latvijas Biozinātņu un tehnoloģiju universitātes vajadzībām. [ted:495015-2024](https://ted.europa.eu/en/notice/-/detail/495015-2024)
- **Saw** 2025-05-23: Jēkabpils reģionālā slimnīca, Latvia – Medical equipments, pharmaceuticals and personal care products – Operāciju galdu iegāde, piegāde un uzstādīšana | planned date of the contract notice (BT-127): 2025-06-06 | notice type pin-only (334229-2025). [source](https://ted.europa.eu/en/notice/-/detail/334229-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2025-09-04.  
  **Happened** 2025-07-16, 54 days later: Jēkabpils reģionālā slimnīca, Centrālās sterilizācijas nodaļas aprīkojuma iegāde, piegāde un uzstādīšana. [ted:463112-2025](https://ted.europa.eu/en/notice/-/detail/463112-2025)
- **Saw** 2025-09-05: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Krakowie, Poland – Blood-testing reagents – Dzierżawa analizatorów hematologicznych i biochemicznego wraz z dostawą materiałów zużywalnych | planned date of the contract notice (BT-127): 2025-10-13 | notice type pin-rtl (580262-2025). [source](https://ted.europa.eu/en/notice/-/detail/580262-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-01-11.  
  **Happened** 2025-09-12, 7 days later: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Krakowie, Dostawa testów do wykrywania markerów wirusologicznych i kiłowych: antygenu HBs z testem potwierdzenia, przeciwciał anty-HCV, HIV Ag/Ab i przeciwciał anty-Treponema pallidum wraz z dzierżawą aparatury. [ted:597517-2025](https://ted.europa.eu/en/notice/-/detail/597517-2025)
- **Saw** 2026-02-04: SYKEHUSINNKJØP HF, Norway – Medical consumables – Vascular and thorax surgery - consumables for the health authorities in Norway | planned date of the contract notice (BT-127): 2026-08-17 | notice type pin-only (81229-2026). [source](https://ted.europa.eu/en/notice/-/detail/81229-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-11-15.  
  **Happened** 2026-05-20, 105 days later: SYKEHUSINNKJØP HF, Procedure packages operation to Helse Stavanger HF. [ted:343603-2026](https://ted.europa.eu/en/notice/-/detail/343603-2026)

Signals with no tender (false alarms): 2023-10-11 Erasmus MC (615714-2023); 2024-09-16 AZIENDA PROVINCIALE PER I SERVIZI SANITARI DI TRENTO (553664-2024); 2025-06-26 SYKEHUSINNKJØP HF (411674-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824643-2026](https://ted.europa.eu/en/notice/-/detail/824643-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
