# PARTIAL: TED prior notices with a planned date 60 days or more ahead: lab

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.36 (95% interval 1.14 to 1.63) over a baseline of 45%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 297 in the file, 223 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 137 of 223 (95% interval 55% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 61%; n=223) |
| Baseline 2: matched organisations without the signal | 16% (465 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.36 (95% interval 1.14 to 1.63) |
| Lift over matched organisations | 3.92 (95% interval 2.84 to 5.40) |
| Lead time (signal to tender) | median 78.0 days; middle half 27.0 to 128.0; 71% at least 30 days ahead (n=137) |
| Real tenders in scope | 21310; caught 561 (2.6%); missed 20749 |
| Of those in Viran's dataset | 635 in scope, 34 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 248 | 50% (125) | 2.2% (470 of 21310) | 1.26 |
| balanced | 90 | 223 | 61% (137) | 2.6% (561 of 21310) | 1.36 |
| wide | 270 | 192 | 72% (138) | 3.6% (761 of 21310) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 223 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 55% to 68% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 1.14 to 1.63) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.92 (95% interval 2.84 to 5.40) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-16: before 63% (98 of 156), after 58% (39 of 67)

## Leakage
- Signals with any linked tender: 189. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 297.

## Out of time
- cut 2025-05-16: before 63% (98 of 156), after 58% (39 of 67). Holds.

## Organisations
- 118 organisations in the signals, 118 found as buyers in the corpus (50 exact name, 0 by name inside name, 0 by key words, 68 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-25: Karolinska Universitetssjukhuset, Sweden – Laboratory, optical and precision equipments (excl. glasses) – RFI- Dehydreringsinstrument | planned date of the contract notice (BT-127): 2024-09-02 | notice type pin-only (176396-2024). [source](https://ted.europa.eu/en/notice/-/detail/176396-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-01.  
  **Happened** 2024-06-11, 78 days later: Karolinska Universitetssjukhuset, Autoklav för vätskesterilisering. [ted:342851-2024](https://ted.europa.eu/en/notice/-/detail/342851-2024)
- **Saw** 2024-08-16: STATSBYGG, Norway – Transmission electron microscope – RFI - Market dialogue 1105601 UiO Life Science user equipment K934.02 Transmission electrode microscopy. | planned date of the contract notice (BT-127): 2025-04-01 | notice type pin-only (491999-2024). [source](https://ted.europa.eu/en/notice/-/detail/491999-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-06-30.  
  **Happened** 2025-02-18, 186 days later: STATSBYGG, 1105601 UiO Life Science user equipment K935 Optical microscopy. [ted:108958-2025](https://ted.europa.eu/en/notice/-/detail/108958-2025)
- **Saw** 2024-11-19: SYKEHUSINNKJØP HF, Norway – Laboratory, optical and precision equipments (excl. glasses) – Invitation to market dialogue: Cell harvester for Helse Bergen HF | planned date of the contract notice (BT-127): 2025-03-12 | notice type pin-only (704446-2024). [source](https://ted.europa.eu/en/notice/-/detail/704446-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-06-10.  
  **Happened** 2024-12-16, 27 days later: SYKEHUSINNKJØP HF, Electronic witness system (IVF), microscope and sterile benches for Helse Bergen HF. [ted:768584-2024](https://ted.europa.eu/en/notice/-/detail/768584-2024)
- **Saw** 2025-03-28: STATSBYGG, Norway – Laboratory, optical and precision equipments (excl. glasses) – RFI - Market survey - 1105601 UiO Life Science user equipment K932 X-ray differenttometers. | planned date of the contract notice (BT-127): 2025-06-02 | notice type pin-only (202113-2025). [source](https://ted.europa.eu/en/notice/-/detail/202113-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-31.  
  **Happened** 2025-04-03, 6 days later: STATSBYGG, 1105601 UiO Life Science user equipment K941 gas generator. [ted:215498-2025](https://ted.europa.eu/en/notice/-/detail/215498-2025)
- **Saw** 2025-11-24: Region Norrbotten, Sweden – Laboratory, optical and precision equipments (excl. glasses) – 2025 RFI Serologiinstrument Region Norrbotten | planned date of the contract notice (BT-127): 2026-04-30 | notice type pin-only (779219-2025). [source](https://ted.europa.eu/en/notice/-/detail/779219-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-29.  
  **Happened** 2026-04-01, 128 days later: Region Norrbotten, Mikrotomer, cryostat, dehydreringsinstrument och kasettskrivare till klinisk patologi. [ted:225542-2026](https://ted.europa.eu/en/notice/-/detail/225542-2026)

Signals with no tender (false alarms): 2023-11-10 Rigspolitiet (684604-2023); 2024-10-24 Alliander N.V. (644926-2024); 2025-04-10 Radboud Universitair Medisch Centrum/Radboudumc (234879-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27; [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
