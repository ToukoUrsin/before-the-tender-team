# PARTIAL: TED tender that failed as a whole, then a call that names it or carries the same buyer reference number

**Idea.** A buyer publishes a tender that failed as a whole on TED; the call that follows from the same buyer formally names that notice or carries the same buyer reference number (TED field BT-22).
**Rule.** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (4.1%, 95% interval 3.9% to 4.3% (lower end must reach 10%)); fails: lead time (median 18.0 days (need 30))

| | |
|---|---|
| Signals | 70503 in the file, 40412 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.1%: 1651 of 40412 (95% interval 3.9% to 4.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 96%; n=36959) |
| Baseline 2: matched organisations without the signal | 72% (9952 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.09 (95% interval 1.08 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.34 (95% interval 1.33 to 1.34) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 2536 codes ever seen in a notice |
| Lead time (signal to tender) | median 18.0 days; middle half 6.0 to 48.0; 36% at least 30 days ahead (n=1651) |
| Real tenders in scope | 778188; caught 3401 (0.4%); missed 774787 |
| Of those in Viran's dataset | 8956 in scope, 58 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 62579 | 3.3% (2048) | 0.4% (2802 of 778188) | 1.15 |
| balanced | 365 | 40412 | 4.1% (1651) | 0.4% (3401 of 778188) | 1.09 |
| wide | 540 | 26036 | 4.2% (1085) | 0.4% (3417 of 778188) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40412 scoreable signals (need 30)
- FAIL **hit rate**: 4.1%, 95% interval 3.9% to 4.3% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 2536 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.08 to 1.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-03: before 4.2% (1175 of 28333), after 3.9% (476 of 12079)

## Leakage
- Signals with any linked tender: 2536. Tender on or before the signal (and none after): 5. Same procedure as the signal: 5. Share not ahead: 0.4%.
- Hits inside 7 days: 441 (27%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 70503.
- Codes seen in any notice: 2536; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-07-03: before 4.2% (1175 of 28333), after 3.9% (476 of 12079). Holds.

## Organisations
- 23027 organisations in the signals, 23027 found as buyers in the corpus (4847 exact name, 0 by name inside name, 0 by key words, 18180 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-28: Region Hovedstaden, Udbud af lønsystem (654800-2024). [source](https://ted.europa.eu/en/notice/-/detail/654800-2024)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2025-10-28.  
  **Happened** 2024-10-30, 2 days later: Region Hovedstaden, Genudbud af lønsystem. [ted:659900-2024](https://ted.europa.eu/en/notice/-/detail/659900-2024)
- **Saw** 2025-03-18: Ålesund kommune, Procurement - Network equipment, server and storage equipment 2025 (173076-2025). [source](https://ted.europa.eu/en/notice/-/detail/173076-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-03-18.  
  **Happened** 2025-03-24, 6 days later: Ålesund kommune, Procurement - Network equipment, server and storage equipment, 2025 (2). [ted:185686-2025](https://ted.europa.eu/en/notice/-/detail/185686-2025)
- **Saw** 2025-06-12: Tampereen kaupunki, Tullikamarin kulttuurikeskuksen käyttöoikeussopimus (378206-2025). [source](https://ted.europa.eu/en/notice/-/detail/378206-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-06-12.  
  **Happened** 2025-06-30, 18 days later: Tampereen kaupunki, Tullikamarin kulttuurikeskuksen käyttöoikeussopimus. [ted:421037-2025](https://ted.europa.eu/en/notice/-/detail/421037-2025)
- **Saw** 2025-08-07: CONSILIUL JUDETEAN BRAILA, Servicii de intretinere pe timp de iarna a drumurilor judetene din administrarea Consiliului Judetean Braila, in perioada de iarna 01.11.2025 - 30.04.2027 (519519-2025). [source](https://ted.europa.eu/en/notice/-/detail/519519-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-08-07.  
  **Happened** 2025-09-24, 48 days later: CONSILIUL JUDETEAN BRAILA, Servicii de intretinere pe timp de iarna a drumurilor judetene din administrarea Consiliului Judetean Braila, in perioada de iarna 01.11.2025 - 30.04.2027. [ted:625667-2025](https://ted.europa.eu/en/notice/-/detail/625667-2025)
- **Saw** 2025-09-16: Samtgemeinde Brookmerland, Lüftungsarbeiten (602448-2025). [source](https://ted.europa.eu/en/notice/-/detail/602448-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-09-16.  
  **Happened** 2026-01-09, 115 days later: Samtgemeinde Brookmerland, Lüftungsarbeiten. [ted:14512-2026](https://ted.europa.eu/en/notice/-/detail/14512-2026)

Signals with no tender (false alarms): 2024-07-10 1 REGIONALNA BAZA LOGISTYCZNA (410512-2024); 2025-02-18 Organic technology Moravia, s.r.o. (107530-2025); 2024-12-05 Υπουργείο Υγείας (743973-2024).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-named-or-same-reference.jsonl (52539 tenders). Thresholds: lab/bench.py, top of file.
