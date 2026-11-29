# PROVEN: TED prior notices with a planned date: NLD

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2776 in the file, 2341 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 1328 of 2341 (95% interval 55% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 57%; n=2341) |
| Baseline 2: matched organisations without the signal | 5.9% (301 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 2.33 (95% interval 2.15 to 2.53) |
| Lift over matched organisations | 9.55 (95% interval 8.10 to 11.26) |
| Lead time (signal to tender) | median 57.5 days; middle half 26.0 to 104.0; 72% at least 30 days ahead (n=1328) |
| Real tenders in scope | 25435; caught 2495 (9.8%); missed 22940 |
| Of those in Viran's dataset | 338 in scope, 57 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2476 | 43% (1074) | 6.6% (1673 of 25435) | 2.45 |
| balanced | 90 | 2341 | 57% (1328) | 9.8% (2495 of 25435) | 2.33 |
| wide | 270 | 2088 | 72% (1497) | 15% (3727 of 25435) | 2.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2341 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 55% to 59% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.33 (95% interval 2.15 to 2.53) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.55 (95% interval 8.10 to 11.26) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-10: before 54% (885 of 1644), after 64% (443 of 697)

## Leakage
- Signals with any linked tender: 1902. Tender on or before the signal (and none after): 24. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 80 (6.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2776.

## Out of time
- cut 2025-03-10: before 54% (885 of 1644), after 64% (443 of 697). Holds.

## Organisations
- 577 organisations in the signals, 576 found as buyers in the corpus (123 exact name, 0 by name inside name, 0 by key words, 453 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-21: Gemeente Hengelo, Netherlands – Canteen and catering services – Marktconsultatie Catering Gemeente Hengelo | planned date of the contract notice (BT-127): 2025-03-13 | notice type pin-only (116842-2025). [source](https://ted.europa.eu/en/notice/-/detail/116842-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-06-11.  
  **Happened** 2025-06-05, 104 days later: Gemeente Hengelo, Realiseren van de invulling Eten en drinken gemeente Hengelo. [ted:362156-2025](https://ted.europa.eu/en/notice/-/detail/362156-2025)
- **Saw** 2025-06-06: Gemeente Rotterdam, Netherlands – IT services: consulting, software development, Internet and support – Marktconsultatie vastgoed beheer systeem | planned date of the contract notice (BT-127): 2025-07-18 | notice type pin-only (367075-2025). [source](https://ted.europa.eu/en/notice/-/detail/367075-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-10-16.  
  **Happened** 2025-06-16, 10 days later: Gemeente Rotterdam, Vernieuwing Salarisadministratiesysteem en Werving en en Selectiesysteem gemeente Rotterdam. [ted:387591-2025](https://ted.europa.eu/en/notice/-/detail/387591-2025)
- **Saw** 2025-08-14: Ministerie van Defensie, Netherlands – Ships – Market consultation - ISR USV | planned date of the contract notice (BT-127): 2025-12-31 | notice type pin-only (532320-2025). [source](https://ted.europa.eu/en/notice/-/detail/532320-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-03-31.  
  **Happened** 2026-02-09, 179 days later: Ministerie van Defensie, Replacement of the hatches on board of the OPV's V3. [ted:91713-2026](https://ted.europa.eu/en/notice/-/detail/91713-2026)
- **Saw** 2025-09-16: Rijkswaterstaat Programma's, Projecten en Onderhoud, Netherlands – Engineering works and construction works – 31199919 Groot Onderhoud Noord-Nederland 27-28 Drenthe | planned date of the contract notice (BT-127): 2026-02-02 | notice type pin-only (604110-2025). [source](https://ted.europa.eu/en/notice/-/detail/604110-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-03.  
  **Happened** 2025-11-12, 57 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31199925 Groot Onderhoud Noord-Nederland 27-28 Groningen en Friesland. [ted:749354-2025](https://ted.europa.eu/en/notice/-/detail/749354-2025)
- **Saw** 2026-02-06: Waterschap Limburg, Netherlands – Engineering works and construction works – Gebiedsontwikkeling Baarlo - Hout-Blerick | planned date of the contract notice (BT-127): 2026-02-12 | notice type pin-only (86659-2026). [source](https://ted.europa.eu/en/notice/-/detail/86659-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-13.  
  **Happened** 2026-03-04, 26 days later: Waterschap Limburg, Gebiedsontwikkeling Baarlo - Hout-Blerick. [ted:151472-2026](https://ted.europa.eu/en/notice/-/detail/151472-2026)

Signals with no tender (false alarms): 2023-10-02 Ministerie van Infrastructuur en Waterstaat (593118-2023); 2024-05-16 Gemeente Rotterdam (290657-2024); 2025-01-08 Gemeente Leiden (10060-2025).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824699-2026](https://ted.europa.eu/en/notice/-/detail/824699-2026) 2026-11-27; [ted:824805-2026](https://ted.europa.eu/en/notice/-/detail/824805-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
