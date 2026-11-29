# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (medical and lab only)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 243 in the file, 155 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 84 of 155 (95% interval 46% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 55%; n=141) |
| Baseline 2: matched organisations without the signal | 2.3% (54 control organisations) |
| Same organisations, same length of time just before the signal | 3.6% |
| Lift over random days | 10.27 (95% interval 5.07 to 20.78) |
| Lift over matched organisations | 20.61 (95% interval 7.84 to 54.15) |
| Lead time (signal to tender) | median 78.5 days; middle half 48.8 to 124.2; 94% at least 30 days ahead (n=84) |
| Real tenders in scope | 7557; caught 360 (4.8%); missed 7197 |
| Of those in Viran's dataset | 173 in scope, 30 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 194 | 43% (84) | 4.0% (303 of 7557) | 7.46 |
| balanced | 365 | 155 | 54% (84) | 4.8% (360 of 7557) | 10.27 |
| wide | 540 | 123 | 54% (67) | 5.1% (383 of 7557) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 155 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 46% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.27 (95% interval 5.07 to 20.78) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.61 (95% interval 7.84 to 54.15) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-21: before 52% (56 of 108), after 60% (28 of 47)

## Leakage
- Signals with any linked tender: 123. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-21: before 52% (56 of 108), after 60% (28 of 47). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 4 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-09: Region Nordjylland, HØRING Tværoffentligt Sårudbud (D40DF808-FC56-4A41-AC2D-B6211977F570). [source](https://udbud.dk/detaljevisning?noticeId=d40df808-fc56-4a41-ac2d-b6211977f570&noticeVersion=01&noticePublicationNumber=00480110-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-08-09.  
  **Happened** 2024-09-12, 34 days later: Region Nordjylland, Tværoffentligt Sårudbud. [udbuddk:362501c2-a507-40af-b6ef-24bf19b8fc2f](https://udbud.dk/detaljevisning?noticeId=362501c2-a507-40af-b6ef-24bf19b8fc2f&noticeVersion=01&noticePublicationNumber=00549630-2024)
- **Saw** 2024-10-23: Syddansk Universitet, Høring: Udbud af glasvarer (652B9C16-A862-4FDE-9F0B-55404534C2D7). [source](https://udbud.dk/detaljevisning?noticeId=652b9c16-a862-4fde-9f0b-55404534c2d7&noticeVersion=01&noticePublicationNumber=00643302-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-10-23.  
  **Happened** 2025-01-09, 78 days later: Syddansk Universitet, Udbud af glasvarer. [ted:12966-2025](https://ted.europa.eu/en/notice/-/detail/12966-2025)
- **Saw** 2025-06-25: Region Nordjylland, NPWT – Negative Pressure Wound Therapy (68C74C97-ADF3-49FB-AC9F-F788A65F5232). [source](https://udbud.dk/detaljevisning?noticeId=68c74c97-adf3-49fb-ac9f-f788a65f5232&noticeVersion=01&noticePublicationNumber=00405557-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-06-25.  
  **Happened** 2025-10-27, 124 days later: Region Nordjylland, Produkter til NPWT – Negative Pressure Wound Therapy. [ted:706603-2025](https://ted.europa.eu/en/notice/-/detail/706603-2025)
- **Saw** 2025-08-12: Region Midtjylland, Høring vedrørende udbud af procedurepakker til specialerne øre, næse, hals og øjenkirurgi (A2D57CC4-7898-45B0-8009-7F4876B9651E). [source](https://udbud.dk/detaljevisning?noticeId=a2d57cc4-7898-45b0-8009-7f4876b9651e&noticeVersion=01&noticePublicationNumber=00528069-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-08-12.  
  **Happened** 2025-09-29, 48 days later: Region Midtjylland, Udbud af procedurepakker til specialerne øre, næse, hals og øjenkirurgi til Region Midtjylland. [ted:633538-2025](https://ted.europa.eu/en/notice/-/detail/633538-2025)
- **Saw** 2025-09-30: Region Syddanmark, Markedsdialog: Indkøb af forbrugsvarer til hæmodialyse til Region Syddanmark og Region Midtjylland (B5BCD255-7842-4296-98AE-73D25B3B4D24). [source](https://udbud.dk/detaljevisning?noticeId=b5bcd255-7842-4296-98ae-73d25b3b4d24&noticeVersion=01&noticePublicationNumber=00636347-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-09-30.  
  **Happened** 2026-05-11, 223 days later: Region Syddanmark, Indkøb af forbrugsvarer til hæmodialyse for Region Syddanmark og Region Midtjylland. [ted:320557-2026](https://ted.europa.eu/en/notice/-/detail/320557-2026) (in Viran's dataset)

Signals with no tender (false alarms): 2023-11-02 Region Nordjylland (964A2174-7ADE-4132-A39A-FAA13F585F85); 2024-06-05 Region Midtjylland (9C7F9BDF-E73E-4603-B97F-F98B4C32E4AD); 2025-01-24 Danish Ministry of Defence Acquisition and Logistics Organisation (996356C8-2257-412A-82C9-60D9F60B1FCD).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
