# PROVEN: TED prior notices with a planned date: medical (same title start)

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3636 in the file, 3166 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 1286 of 3166 (95% interval 39% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 41%; n=3166) |
| Baseline 2: matched organisations without the signal | 0.1% (1329 control organisations) |
| Same organisations, same length of time just before the signal | 6.2% |
| Lift over random days | 10.71 (95% interval 8.94 to 12.83) |
| Lift over matched organisations | 299.19 (95% interval 116.23 to 770.13) |
| Lead time (signal to tender) | median 37.0 days; middle half 19.2 to 64.8; 61% at least 30 days ahead (n=1286) |
| Real tenders in scope | 65620; caught 1881 (2.9%); missed 63739 |
| Of those in Viran's dataset | 1603 in scope, 41 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3329 | 30% (1008) | 1.9% (1242 of 65620) | 13.74 |
| balanced | 90 | 3166 | 41% (1286) | 2.9% (1881 of 65620) | 10.71 |
| wide | 270 | 2632 | 44% (1161) | 3.3% (2172 of 65620) | 6.75 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3166 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 39% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.71 (95% interval 8.94 to 12.83) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 299.19 (95% interval 116.23 to 770.13) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 37.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-08: before 39% (859 of 2217), after 45% (427 of 949)

## Leakage
- Signals with any linked tender: 1537. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 135 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3636.

## Out of time
- cut 2025-09-08: before 39% (859 of 2217), after 45% (427 of 949). Holds.

## Organisations
- 511 organisations in the signals, 511 found as buyers in the corpus (199 exact name, 1 by name inside name, 0 by key words, 311 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-13: SIA "Ziemeļkurzemes reģionālā slimnīca", Latvia – Medical equipments – “Endoskopu piegāde SIA ”Ziemeļkurzemes reģionālā slimnīca”” | planned date of the contract notice (BT-127): 2026-02-16 | notice type pin-rtl (21307-2026). [source](https://ted.europa.eu/en/notice/-/detail/21307-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-05-17.  
  **Happened** 2026-02-19, 37 days later: SIA "Ziemeļkurzemes reģionālā slimnīca", “Endoskopu piegāde SIA ”Ziemeļkurzemes reģionālā slimnīca””. [ted:118719-2026](https://ted.europa.eu/en/notice/-/detail/118719-2026)
- **Saw** 2026-01-15: Institut Català de la Salut (ICS), Spain – Medical consumables – Electrodos de rehabilitación y estimulación | planned date of the contract notice (BT-127): 2026-03-02 | notice type pin-rtl (27616-2026). [source](https://ted.europa.eu/en/notice/-/detail/27616-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-05-31.  
  **Happened** 2026-04-24, 99 days later: Institut Català de la Salut, ICSCC00-2026-167 /1101468216 Electrodos de rehabilitación y estimulación. [ted:281679-2026](https://ted.europa.eu/en/notice/-/detail/281679-2026)
- **Saw** 2026-03-11: SPITALUL CLINIC JUDETEAN DE URGENTA"SFANTUL IOAN CEL NOU"SUCEAVA, Romania – Medical furniture except beds and tables – Acord-cadru de achiziție publică de mobilier medical - noptieră din POLEASY | planned date of the contract notice (BT-127): 2026-03-13 | notice type pin-only (169738-2026). [source](https://ted.europa.eu/en/notice/-/detail/169738-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-06-11.  
  **Happened** 2026-03-17, 6 days later: SPITALUL CLINIC JUDETEAN DE URGENTA"SFANTUL IOAN CEL NOU"SUCEAVA, Acord-cadru de achiziție publică de mobilier medical - noptieră din POLEASY. [ted:184717-2026](https://ted.europa.eu/en/notice/-/detail/184717-2026)
- **Saw** 2026-05-12: Sabiedrība ar ierobežotu atbildību "Daugavpils reģionālā slimnīca", Latvia – Laboratory reagents – Hematoloģijas reaģentu piegāde Klīniskai laboratorijai | planned date of the contract notice (BT-127): 2026-05-26 | notice type pin-only (325475-2026). [source](https://ted.europa.eu/en/notice/-/detail/325475-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-08-24.  
  **Happened** 2026-07-15, 64 days later: Sabiedrība ar ierobežotu atbildību "Daugavpils reģionālā slimnīca", Hematoloģijas reaģentu piegāde Klīniskai laboratorijai. [ted:489926-2026](https://ted.europa.eu/en/notice/-/detail/489926-2026)
- **Saw** 2026-05-13: SYKEHUSINNKJØP HF, Norway – Medical equipments, pharmaceuticals and personal care products – Heavy weight beds for Namsos Hospital | planned date of the contract notice (BT-127): 2026-05-14 | notice type pin-only (328905-2026). [source](https://ted.europa.eu/en/notice/-/detail/328905-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-08-12.  
  **Happened** 2026-06-01, 19 days later: SYKEHUSINNKJØP HF, Heavy weight beds for Namsos Hospital. [ted:374346-2026](https://ted.europa.eu/en/notice/-/detail/374346-2026)

Signals with no tender (false alarms): 2023-10-11 Erasmus MC (615714-2023); 2024-10-08 SYKEHUSINNKJØP HF (603725-2024); 2025-06-25 Region Nordjylland (405557-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
