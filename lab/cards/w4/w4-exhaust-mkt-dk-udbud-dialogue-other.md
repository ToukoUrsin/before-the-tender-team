# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (other only)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 534 in the file, 352 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 182 of 352 (95% interval 46% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.8% (organisation level; after the signal: 51%; n=318) |
| Baseline 2: matched organisations without the signal | 2.4% (153 control organisations) |
| Same organisations, same length of time just before the signal | 6.8% |
| Lift over random days | 8.57 (95% interval 5.47 to 13.41) |
| Lift over matched organisations | 20.05 (95% interval 10.48 to 38.38) |
| Lead time (signal to tender) | median 70.0 days; middle half 41.2 to 116.8; 88% at least 30 days ahead (n=182) |
| Real tenders in scope | 11683; caught 693 (5.9%); missed 10990 |
| Of those in Viran's dataset | 238 in scope, 24 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 445 | 42% (189) | 4.8% (563 of 11683) | 9.52 |
| balanced | 365 | 352 | 52% (182) | 5.9% (693 of 11683) | 8.57 |
| wide | 540 | 277 | 54% (150) | 6.3% (734 of 11683) | 7.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 352 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 46% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.57 (95% interval 5.47 to 13.41) over a baseline of 5.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.05 (95% interval 10.48 to 38.38) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-07: before 50% (124 of 246), after 55% (58 of 106)

## Leakage
- Signals with any linked tender: 255. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-07: before 50% (124 of 246), after 55% (58 of 106). Holds.

## Organisations
- 129 organisations in the signals, 127 found as buyers in the corpus (87 exact name, 1 by name inside name, 0 by key words, 39 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-25: Fællesindkøb Fyn, Markedshøring - Sort fiber (CD9C0C25-9CBE-41B4-A3F7-3AF3192A63B3). [source](https://udbud.dk/detaljevisning?noticeId=cd9c0c25-9cbe-41b4-a3f7-3af3192a63b3&noticeVersion=01&noticePublicationNumber=00650057-2023)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2024-10-24.  
  **Happened** 2024-05-23, 211 days later: Fællesindkøb Fyn, Udbud af fiberforbindelser til Faaborg-Midtfyn Kommune. [udbuddk:0cdb017b-28f2-4037-b17d-a08ad0747a50](https://udbud.dk/detaljevisning?noticeId=0cdb017b-28f2-4037-b17d-a08ad0747a50&noticeVersion=01&noticePublicationNumber=00303492-2024)
- **Saw** 2024-11-15: Rudersdal Kommune, Udbud af forbrændingsegnet affald for AHR-kommunerne (2AB21446-CF3E-4715-ACA1-3921BEE8B81C). [source](https://udbud.dk/detaljevisning?noticeId=2ab21446-cf3e-4715-aca1-3921bee8b81c&noticeVersion=01&noticePublicationNumber=00696867-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-11-15.  
  **Happened** 2025-03-11, 116 days later: Rudersdal Kommune, Udbud af forbrændingsegnet affald for AHR-kommunerne. [udbuddk:9db8d1de-4b04-47a3-94f5-1b2f19eeea9c](https://udbud.dk/detaljevisning?noticeId=9db8d1de-4b04-47a3-94f5-1b2f19eeea9c&noticeVersion=01&noticePublicationNumber=00157990-2025)
- **Saw** 2025-03-06: Nordværk I/S, Genudbud, offentlig høring Grønne madaffaldsposer til Aalborg Kommune (009562A7-10FF-4F75-B1BD-729177C42834). [source](https://udbud.dk/detaljevisning?noticeId=009562a7-10ff-4f75-b1bd-729177c42834&noticeVersion=01&noticePublicationNumber=00145988-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-03-06.  
  **Happened** 2025-04-04, 29 days later: Nordværk I/S, Genudbud af Grønne madaffaldsposer til Aalborg Kommune. [ted:218433-2025](https://ted.europa.eu/en/notice/-/detail/218433-2025)
- **Saw** 2025-03-10: Region Midtjylland, Markedsdialog - Udbud af pleje af grønne arealer Aarhus Universitetshospital, Skejby. (EEFF94BD-2C61-41A0-9878-09B46089DAD1). [source](https://udbud.dk/detaljevisning?noticeId=eeff94bd-2c61-41a0-9878-09b46089dad1&noticeVersion=01&noticePublicationNumber=00154337-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-05-19, 70 days later: Region Midtjylland, Renhold & Service - AUH Psykiatrien. [ted:321455-2025](https://ted.europa.eu/en/notice/-/detail/321455-2025)
- **Saw** 2025-08-13: Københavns Kommune - Økonomiforvaltningen, Høring af materiale vedr. kommende udbud af flytteydelser for Københavns Kommune (31502956-2629-406D-B02D-279A1B37C962). [source](https://udbud.dk/detaljevisning?noticeId=31502956-2629-406d-b02d-279a1b37c962&noticeVersion=01&noticePublicationNumber=00531481-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-08-13.  
  **Happened** 2025-09-23, 41 days later: Københavns Kommune - Økonomiforvaltningen, Flytteydelser. [udbuddk:baf07a8f-4cd3-432e-b14c-3a4371645959](https://udbud.dk/detaljevisning?noticeId=baf07a8f-4cd3-432e-b14c-3a4371645959&noticeVersion=01&noticePublicationNumber=00620131-2025)

Signals with no tender (false alarms): 2023-10-30 Skatteforvaltningen (ECA86B5F-62ED-470C-A9E0-A6F90913EC9D); 2024-06-27 Aalborg Service A/S (3508EBA0-39C2-44E7-BC76-9A4F8797132B); 2025-02-20 Region Nordjylland (E7A420E3-9B92-4B49-8BDA-52BCD55D3001).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
