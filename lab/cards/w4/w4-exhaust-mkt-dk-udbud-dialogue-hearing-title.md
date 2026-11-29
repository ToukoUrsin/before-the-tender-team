# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (prior notices with the word hearing (høring) in the title)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 300 in the file, 192 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 124 of 192 (95% interval 58% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.4% (organisation level; after the signal: 66%; n=177) |
| Baseline 2: matched organisations without the signal | 2.1% (89 control organisations) |
| Same organisations, same length of time just before the signal | 8.2% |
| Lift over random days | 11.66 (95% interval 6.32 to 21.50) |
| Lift over matched organisations | 27.67 (95% interval 11.04 to 69.36) |
| Lead time (signal to tender) | median 55.5 days; middle half 34.0 to 89.2; 85% at least 30 days ahead (n=124) |
| Real tenders in scope | 8265; caught 577 (7.0%); missed 7688 |
| Of those in Viran's dataset | 170 in scope, 29 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 247 | 61% (150) | 6.5% (533 of 8265) | 15.59 |
| balanced | 365 | 192 | 65% (124) | 7.0% (577 of 8265) | 11.66 |
| wide | 540 | 148 | 64% (95) | 7.3% (605 of 8265) | 17.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 192 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 58% to 71% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 11.66 (95% interval 6.32 to 21.50) over a baseline of 5.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.67 (95% interval 11.04 to 69.36) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-24: before 63% (84 of 134), after 69% (40 of 58)

## Leakage
- Signals with any linked tender: 181. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-24: before 63% (84 of 134), after 69% (40 of 58). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (42 exact name, 0 by name inside name, 0 by key words, 14 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-12: Indkøbsfællesskabet IFIRS, Høring - Tekniske Luftarter (D4EB62F9-FAA3-4877-A87D-D4F1C021AEDF). [source](https://udbud.dk/detaljevisning?noticeId=d4eb62f9-faa3-4877-a87d-d4f1c021aedf&noticeVersion=01&noticePublicationNumber=00347492-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-06-12.  
  **Happened** 2024-09-09, 89 days later: Indkøbsfællesskabet IFIRS, Tekniske Luftarter. [ted:538405-2024](https://ted.europa.eu/en/notice/-/detail/538405-2024)
- **Saw** 2025-03-18: Fødevarestyrelsen, Høring ifb. med kommende udbud af Medie-, Kreative- og Adfærdskommunikationsydelser 2025 (8A43652B-88B3-4677-AA26-9BF4F3D57D97). [source](https://udbud.dk/detaljevisning?noticeId=8a43652b-88b3-4677-aa26-9bf4f3d57d97&noticeVersion=01&noticePublicationNumber=00174582-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-03-18.  
  **Happened** 2025-04-14, 27 days later: Fødevarestyrelsen, Udbud af Medie-, Kreative- og Adfærdskommunikationsydelser. [udbuddk:97411625-7f7b-4e0e-a55a-5ab2b900123b](https://udbud.dk/detaljevisning?noticeId=97411625-7f7b-4e0e-a55a-5ab2b900123b&noticeVersion=01&noticePublicationNumber=00238866-2025)
- **Saw** 2025-04-23: Region Nordjylland, Høring - Klinisk Ernæring (8631A436-029B-411E-9B5C-5E0BE2CF5B63). [source](https://udbud.dk/detaljevisning?noticeId=8631a436-029b-411e-9b5c-5e0be2cf5b63&noticeVersion=01&noticePublicationNumber=00260825-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-04-23.  
  **Happened** 2025-05-27, 34 days later: Region Nordjylland, Udbud af Klinisk Ernæring og tilhørende utensilier. [udbuddk:fd1313df-a191-40e3-8a56-34e911a9fdd3](https://udbud.dk/detaljevisning?noticeId=fd1313df-a191-40e3-8a56-34e911a9fdd3&noticeVersion=01&noticePublicationNumber=00339827-2025)
- **Saw** 2025-08-14: Region Syddanmark, Høring for "Ilt samt udstyr og tilbehør  til patienter i eget hjem" til Region Syddanmark (2B96F51D-9E8D-4C96-A9D0-107CDECF5B7D). [source](https://udbud.dk/detaljevisning?noticeId=2b96f51d-9e8d-4c96-a9d0-107cdecf5b7d&noticeVersion=01&noticePublicationNumber=00532505-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-08-14.  
  **Happened** 2025-10-08, 55 days later: Region Syddanmark, "Ilt samt udstyr og tilbehør  til patienter i eget hjem" til Region Syddanmark. [udbuddk:63d4219e-4a6e-4f23-950c-397a64e8363d](https://udbud.dk/detaljevisning?noticeId=63d4219e-4a6e-4f23-950c-397a64e8363d&noticeVersion=01&noticePublicationNumber=00660860-2025)
- **Saw** 2025-10-24: Høje-Taastrup Kommune, Høring vedr. udbud af leasing af AV udstyr og devices til skoleområdet i Høje-Taastrup Kommune (927D89A6-8765-44C0-8639-354B7AAF6AA3). [source](https://udbud.dk/detaljevisning?noticeId=927d89a6-8765-44c0-8639-354b7aaf6aa3&noticeVersion=01&noticePublicationNumber=00704517-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-10-24.  
  **Happened** 2026-02-09, 108 days later: Høje-Taastrup Kommune, Udbud af operationel leasing af devices til skoleområdet i Høje-Taastrup Kommune. [udbuddk:1497cbb5-2a81-480d-86aa-76a0bb462686](https://udbud.dk/detaljevisning?noticeId=1497cbb5-2a81-480d-86aa-76a0bb462686&noticeVersion=01&noticePublicationNumber=00092239-2026)

Signals with no tender (false alarms): 2023-11-02 Region Nordjylland (964A2174-7ADE-4132-A39A-FAA13F585F85); 2024-05-22 Region Hovedstaden (67653F14-99FF-451B-934B-9F8B5159D02E); 2024-12-10 Region Sjælland (8B26277E-FD97-4524-892B-093D3BFB43FA).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
