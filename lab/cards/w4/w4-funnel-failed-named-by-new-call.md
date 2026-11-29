# PARTIAL: Tender that failed as a whole, then a new call that formally names it

**Idea.** A tender ends with no winner at all or is withdrawn; the buyer starts again and the new call names the failed procedure.
**Rule.** If a TED procedure ends with no winner in any lot or is withdrawn, expect a new call on TED from a different procedure that formally names the failed procedure within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (1.3%, 95% interval 1.2% to 1.4% (lower end must reach 10%)); fails: lead time (median 17.0 days (need 30))

| | |
|---|---|
| Signals | 70503 in the file, 40412 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.3%: 514 of 40412 (95% interval 1.2% to 1.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 96%; n=36964) |
| Baseline 2: matched organisations without the signal | 72% (9952 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.09 (95% interval 1.08 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.34 (95% interval 1.33 to 1.34) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 878 codes ever seen in a notice |
| Lead time (signal to tender) | median 17.0 days; middle half 6.0 to 52.8; 37% at least 30 days ahead (n=514) |
| Real tenders in scope | 778188; caught 1110 (0.1%); missed 777078 |
| Of those in Viran's dataset | 8956 in scope, 27 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 62579 | 1.1% (690) | 0.1% (929 of 778188) | 1.15 |
| balanced | 365 | 40412 | 1.3% (514) | 0.1% (1110 of 778188) | 1.09 |
| wide | 540 | 26036 | 1.3% (344) | 0.1% (1116 of 778188) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40412 scoreable signals (need 30)
- FAIL **hit rate**: 1.3%, 95% interval 1.2% to 1.4% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 878 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.08 to 1.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-03: before 1.3% (363 of 28333), after 1.2% (151 of 12079)

## Leakage
- Signals with any linked tender: 878. Tender on or before the signal (and none after): 5. Same procedure as the signal: 5. Share not ahead: 1.1%.
- Hits inside 7 days: 146 (28%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 70503.
- Codes seen in any notice: 878; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-07-03: before 1.3% (363 of 28333), after 1.2% (151 of 12079). Holds.

## Organisations
- 23027 organisations in the signals, 23027 found as buyers in the corpus (4847 exact name, 0 by name inside name, 0 by key words, 18180 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-16: Gmina Olsztyn, Przebudowa Stadionu Miejskiego w Olsztynie (626189-2024). [source](https://ted.europa.eu/en/notice/-/detail/626189-2024)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a new call on TED from a different procedure that formally names the failed procedure within 365 days. Window closes 2025-10-16.  
  **Happened** 2025-02-21, 128 days later: Gmina Olsztyn, Przebudowa wschodniej trybuny stadionu miejskiego w Olsztynie.. [ted:118005-2025](https://ted.europa.eu/en/notice/-/detail/118005-2025)
- **Saw** 2024-10-28: Region Hovedstaden, Udbud af lønsystem (654800-2024). [source](https://ted.europa.eu/en/notice/-/detail/654800-2024)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a new call on TED from a different procedure that formally names the failed procedure within 365 days. Window closes 2025-10-28.  
  **Happened** 2024-10-30, 2 days later: Region Hovedstaden, Genudbud af lønsystem. [ted:659900-2024](https://ted.europa.eu/en/notice/-/detail/659900-2024)
- **Saw** 2024-11-25: Gmina Supraśl, Modernizacja infrastruktury oświetleniowej w Gminie Supraśl (715737-2024). [source](https://ted.europa.eu/en/notice/-/detail/715737-2024)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a new call on TED from a different procedure that formally names the failed procedure within 365 days. Window closes 2025-11-25.  
  **Happened** 2024-12-12, 17 days later: Gmina Supraśl, Modernizacja infrastruktury oświetleniowej w Gminie Supraśl. [ted:761969-2024](https://ted.europa.eu/en/notice/-/detail/761969-2024)
- **Saw** 2025-02-11: Nordværk I/S, Grønne madaffaldsposer til Aalborg Kommune (90854-2025). [source](https://ted.europa.eu/en/notice/-/detail/90854-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a new call on TED from a different procedure that formally names the failed procedure within 365 days. Window closes 2026-02-11.  
  **Happened** 2025-04-04, 52 days later: Nordværk I/S, Genudbud af Grønne madaffaldsposer til Aalborg Kommune. [ted:218433-2025](https://ted.europa.eu/en/notice/-/detail/218433-2025)
- **Saw** 2025-05-15: Lokale Aktionsgruppe Havelland e.V., Servicestelle und Potenzialanalyse von kommunalen Liegenschaften für die Errichtung von PV-Anlagen zur Förderung einer bürgerschaftlich getragenen Energiewende  (314622-2025). [source](https://ted.europa.eu/en/notice/-/detail/314622-2025)  
  **Predicted** If a TED procedure ends with no winner in any lot or is withdrawn, expect a new call on TED from a different procedure that formally names the failed procedure within 365 days. Window closes 2026-05-15.  
  **Happened** 2025-05-21, 6 days later: Lokale Aktionsgruppe Havelland e.V., Servicestelle und Potenzialanalyse von kommunalen Liegenschaften für die Errichtung von PV-Anlagen zur Förderung einer bürgerschaftlich getragenen Energiewende im Havelland und in Fläming-Havel. [ted:325703-2025](https://ted.europa.eu/en/notice/-/detail/325703-2025)

Signals with no tender (false alarms): 2024-07-10 1 REGIONALNA BAZA LOGISTYCZNA (410512-2024); 2025-02-07 Centrum pro regionální rozvoj České republiky (85064-2025); 2024-12-23 Statutární město Ostrava (786961-2024).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-formal-refs.jsonl (45959 tenders). Thresholds: lab/bench.py, top of file.
