# PARTIAL: TED tender that failed as a whole, then a call under the same buyer reference number

**Idea.** A buyer publishes a tender that failed as a whole on TED; the call that follows from the same buyer carries the same buyer reference number (TED field BT-22) as that notice.
**Rule.** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (3.0%, 95% interval 2.8% to 3.1% (lower end must reach 10%)); fails: lead time (median 18.0 days (need 30))

| | |
|---|---|
| Signals | 70503 in the file, 40412 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.0%: 1196 of 40412 (95% interval 2.8% to 3.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 96%; n=37033) |
| Baseline 2: matched organisations without the signal | 72% (9952 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.09 (95% interval 1.08 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.34 (95% interval 1.33 to 1.34) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 1751 codes ever seen in a notice |
| Lead time (signal to tender) | median 18.0 days; middle half 6.0 to 47.0; 36% at least 30 days ahead (n=1196) |
| Real tenders in scope | 778188; caught 2409 (0.3%); missed 775779 |
| Of those in Viran's dataset | 8956 in scope, 40 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 62579 | 2.3% (1438) | 0.2% (1976 of 778188) | 1.15 |
| balanced | 365 | 40412 | 3.0% (1196) | 0.3% (2409 of 778188) | 1.09 |
| wide | 540 | 26036 | 3.0% (783) | 0.3% (2419 of 778188) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40412 scoreable signals (need 30)
- FAIL **hit rate**: 3.0%, 95% interval 2.8% to 3.1% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1751 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.08 to 1.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-03: before 3.0% (859 of 28333), after 2.8% (337 of 12079)

## Leakage
- Signals with any linked tender: 1751. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 312 (26%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 70503.
- Codes seen in any notice: 1751; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-07-03: before 3.0% (859 of 28333), after 2.8% (337 of 12079). Holds.

## Organisations
- 23027 organisations in the signals, 23027 found as buyers in the corpus (4847 exact name, 0 by name inside name, 0 by key words, 18180 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-07: Universitatea Stefan cel Mare Suceava, Furnizare de echipamente pentru dotarea Laboratorului de tehnologii digitale pentru neuroștiințe cognitive (679822-2024). [source](https://ted.europa.eu/en/notice/-/detail/679822-2024)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2025-11-07.  
  **Happened** 2025-02-24, 109 days later: Universitatea Stefan cel Mare Suceava, Furnizare echipamente de laborator PC21 Stand 3. [ted:121282-2025](https://ted.europa.eu/en/notice/-/detail/121282-2025)
- **Saw** 2024-12-10: Energinet Gastransmission A/S, Cancellation - Procurement of Service for Gas Compressors (753046-2024). [source](https://ted.europa.eu/en/notice/-/detail/753046-2024)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2025-12-10.  
  **Happened** 2024-12-16, 6 days later: Energinet Gastransmission A/S, Procurement of Service for Gas Compressors (retendering). [ted:769753-2024](https://ted.europa.eu/en/notice/-/detail/769753-2024)
- **Saw** 2025-04-02: Lunds kommun, Lek- och hobbymaterial (212193-2025). [source](https://ted.europa.eu/en/notice/-/detail/212193-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-04-02.  
  **Happened** 2025-05-19, 47 days later: Lunds kommun, Lek- och hobbymaterial. [ted:322031-2025](https://ted.europa.eu/en/notice/-/detail/322031-2025)
- **Saw** 2025-06-20: SYKEHUSINNKJØP HF, High capacity sequencing instrument for Helse Stavanger HF (401419-2025). [source](https://ted.europa.eu/en/notice/-/detail/401419-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-06-20.  
  **Happened** 2025-07-08, 18 days later: SYKEHUSINNKJØP HF, High capacity sequencing instrument for Helse Stavanger HF - New notice. [ted:441440-2025](https://ted.europa.eu/en/notice/-/detail/441440-2025)
- **Saw** 2025-07-22: Judetul Covasna, Achiziția dotărilor și materialelor didactice specifice pentru cabinete școlare (478150-2025). [source](https://ted.europa.eu/en/notice/-/detail/478150-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-07-22.  
  **Happened** 2025-07-24, 2 days later: Judetul Covasna, Achiziția dotărilor și materialelor didactice specifice pentru cabinete școlare. [ted:485924-2025](https://ted.europa.eu/en/notice/-/detail/485924-2025)

Signals with no tender (false alarms): 2024-07-10 1 REGIONALNA BAZA LOGISTYCZNA (410512-2024); 2025-02-03 SCOALA GIMNAZIALA " ION BANCILA " (71581-2025); 2024-12-04 ОБЩИНА РАЗГРАД (741668-2024).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-same-reference.jsonl (12535 tenders). Thresholds: lab/bench.py, top of file.
