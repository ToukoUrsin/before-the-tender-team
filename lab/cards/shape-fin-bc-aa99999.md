# PARTIAL: FIN: codes of prefix BC (shape AA99999) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of FIN, prefix BC (shape AA99999)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (18 of 46 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.24 (95% interval 1.07 to 1.43) over a baseline of 81%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 48 in the file, 47 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 24 of 47 (95% interval 37% to 65%) |
| Baseline 1: same organisations, random days | 81% (organisation level; after the signal: 100%; n=47) |
| Baseline 2: matched organisations without the signal | 94% (15 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.24 (95% interval 1.07 to 1.43) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 0.98 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 18 of 46 codes ever seen in a notice |
| Lead time (signal to tender) | median 139.0 days; middle half 16.0 to 231.0; 71% at least 30 days ahead (n=24) |
| Real tenders in scope | 1314; caught 9 (0.7%); missed 1305 |
| Of those in Viran's dataset | 51 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 48 | 35% (17) | 0.5% (7 of 1314) | 1.25 |
| balanced | 365 | 47 | 51% (24) | 0.7% (9 of 1314) | 1.24 |
| wide | 730 | 29 | 45% (13) | 0.7% (9 of 1314) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 47 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 37% to 65% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 18 of 46 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.24 (95% interval 1.07 to 1.43) over a baseline of 81%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 139.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-23: before 45% (13 of 29), after 61% (11 of 18)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 6 (25%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 48.
- Codes seen in any notice: 46; already in a notice on or before the signal date: 18; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-08-23: before 45% (13 of 29), after 61% (11 of 18). Holds.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-19: Servica Oy, KUTSU MARKKINAVUOROPUHELUUN/ INKONTINENSSITARVIKKEET (BC12005). [source](https://ted.europa.eu/en/notice/-/detail/162843-2024)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2025-03-19.  
  **Happened** 2024-07-01, 104 days later: Servica Oy, Inkontinenssitarvikkeet. [ted:390088-2024](https://ted.europa.eu/en/notice/-/detail/390088-2024)
- **Saw** 2024-08-23: Servica Oy, Tietopyyntö / markkinavuoropuhelu: Terveydenhuollon neulat ja ruiskut (BC01001). [source](https://ted.europa.eu/en/notice/-/detail/505899-2024)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2025-08-23.  
  **Happened** 2025-04-11, 231 days later: Servica Oy, Terveydenhuollon neulat ja ruiskut. [ted:235507-2025](https://ted.europa.eu/en/notice/-/detail/235507-2025)
- **Saw** 2024-08-23: Servica Oy, Tietopyyntö / markkinavuoropuhelu: Terveydenhuollon neulat ja ruiskut (BC02001). [source](https://ted.europa.eu/en/notice/-/detail/505899-2024)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2025-08-23.  
  **Happened** 2025-04-11, 231 days later: Servica Oy, Terveydenhuollon neulat ja ruiskut. [ted:235507-2025](https://ted.europa.eu/en/notice/-/detail/235507-2025)
- **Saw** 2025-09-04: Sansia Oy, KESKEYTYSILMOITUS Perussairaanhoidon tarvikkeet 2 (BC18007). [source](https://ted.europa.eu/en/notice/-/detail/577941-2025)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2026-09-04.  
  **Happened** 2025-09-05, 1 days later: Sansia Oy, Perussairaanhoidon tarvikkeet 2. [ted:582352-2025](https://ted.europa.eu/en/notice/-/detail/582352-2025)
- **Saw** 2025-09-04: Sansia Oy, KESKEYTYSILMOITUS Perussairaanhoidon tarvikkeet 2 (BC09005). [source](https://ted.europa.eu/en/notice/-/detail/577941-2025)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2026-09-04.  
  **Happened** 2025-09-05, 1 days later: Sansia Oy, Perussairaanhoidon tarvikkeet 2. [ted:582352-2025](https://ted.europa.eu/en/notice/-/detail/582352-2025)

Signals with no tender (false alarms): 2022-01-26 Etelä-Pohjanmaan Sairaanhoitopiirin kuntayhtymä (BC11002); 2022-01-26 Etelä-Pohjanmaan Sairaanhoitopiirin kuntayhtymä (BC11013); 2022-01-26 Etelä-Pohjanmaan Sairaanhoitopiirin kuntayhtymä (BC11024).
Tenders with no signal (misses): [ted:827994-2026](https://ted.europa.eu/en/notice/-/detail/827994-2026) 2026-11-27; [ted:823634-2026](https://ted.europa.eu/en/notice/-/detail/823634-2026) 2026-11-26; [ted:819461-2026](https://ted.europa.eu/en/notice/-/detail/819461-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
