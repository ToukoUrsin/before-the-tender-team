# PROVEN: TED prior notices with a planned date: SWE

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1293 in the file, 1118 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 733 of 1118 (95% interval 63% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 66%; n=1118) |
| Baseline 2: matched organisations without the signal | 24% (372 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.70 (95% interval 1.56 to 1.85) |
| Lift over matched organisations | 2.77 (95% interval 2.48 to 3.11) |
| Lead time (signal to tender) | median 50.0 days; middle half 21.0 to 104.0; 66% at least 30 days ahead (n=733) |
| Real tenders in scope | 25026; caught 2088 (8.3%); missed 22938 |
| Of those in Viran's dataset | 569 in scope, 59 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1191 | 55% (654) | 5.9% (1473 of 25026) | 1.76 |
| balanced | 90 | 1118 | 66% (733) | 8.3% (2088 of 25026) | 1.70 |
| wide | 270 | 978 | 76% (746) | 12% (3084 of 25026) | 1.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1118 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 63% to 68% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.70 (95% interval 1.56 to 1.85) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.77 (95% interval 2.48 to 3.11) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-18: before 66% (513 of 783), after 66% (220 of 335)

## Leakage
- Signals with any linked tender: 967. Tender on or before the signal (and none after): 13. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 69 (9.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1293.

## Out of time
- cut 2025-06-18: before 66% (513 of 783), after 66% (220 of 335). Holds.

## Organisations
- 270 organisations in the signals, 270 found as buyers in the corpus (37 exact name, 0 by name inside name, 0 by key words, 233 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-02: Region Skåne, Koncernstab inköp och ekonomistyrning, Sweden – Pharmacy services – Extern remiss Expedierings- och sampackningstjänst för dialys och parenteral nutrition i hemmet | planned date of the contract notice (BT-127): 2024-06-19 | notice type pin-only (262175-2024). [source](https://ted.europa.eu/en/notice/-/detail/262175-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-09-17.  
  **Happened** 2024-06-21, 50 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Expedierings- och sampackningstjänst för dialys och parenteral nutrition i hemmet. [ted:369607-2024](https://ted.europa.eu/en/notice/-/detail/369607-2024)
- **Saw** 2024-06-21: Region Östergötland, Sweden – Medical equipments, pharmaceuticals and personal care products – RFI - Drogtester urin och saliv. Inbjudan till leverantörspresentation. | planned date of the contract notice (BT-127): 2024-09-02 | notice type pin-only (368727-2024). [source](https://ted.europa.eu/en/notice/-/detail/368727-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-01.  
  **Happened** 2024-06-28, 7 days later: Folktandvården Skåne AB, Dental förbrukning Avtrycksmaterial. [ted:383700-2024](https://ted.europa.eu/en/notice/-/detail/383700-2024)
- **Saw** 2024-10-29: Region Norrbotten, Sweden – Medical equipments, pharmaceuticals and personal care products – RFI – Optical Coherence Tomography(OCT) utrustning, Region Norrbotten | planned date of the contract notice (BT-127): 2024-12-02 | notice type pin-only (656302-2024). [source](https://ted.europa.eu/en/notice/-/detail/656302-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-02.  
  **Happened** 2024-11-19, 21 days later: Region Norrbotten, Maldi-TOF utrustning. [ted:704918-2024](https://ted.europa.eu/en/notice/-/detail/704918-2024)
- **Saw** 2024-12-03: Sydskånes avfallsaktiebolag, SYSAV, Sweden – Software package and information systems – HRM System | planned date of the contract notice (BT-127): 2025-06-03 | notice type pin-only (736783-2024). [source](https://ted.europa.eu/en/notice/-/detail/736783-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-01.  
  **Happened** 2025-05-13, 161 days later: Sydskånes avfallsaktiebolag, SYSAV, Mediabevakningstjänster. [ted:302908-2025](https://ted.europa.eu/en/notice/-/detail/302908-2025)
- **Saw** 2025-05-02: Karolinska Universitetssjukhuset, Sweden – Medical equipments, pharmaceuticals and personal care products – RFI Helautomatiserad instrumentlösning för flödescytometrisk diagnostik av immunologiska sjukdomar | planned date of the contract notice (BT-127): 2025-10-31 | notice type pin-only (282093-2025). [source](https://ted.europa.eu/en/notice/-/detail/282093-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-01-29.  
  **Happened** 2025-08-14, 104 days later: Karolinska Universitetssjukhuset, HbA1c. [ted:534535-2025](https://ted.europa.eu/en/notice/-/detail/534535-2025)

Signals with no tender (false alarms): 2023-11-08 Region Dalarna (678352-2023); 2024-07-09 Skatteverket (410135-2024); 2025-05-27 Enköpings kommun (341581-2025).
Tenders with no signal (misses): [ted:824591-2026](https://ted.europa.eu/en/notice/-/detail/824591-2026) 2026-11-27; [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27; [ted:824657-2026](https://ted.europa.eu/en/notice/-/detail/824657-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
