# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1089 in the file, 724 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 347 of 724 (95% interval 44% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 47%; n=653) |
| Baseline 2: matched organisations without the signal | 2.3% (179 control organisations) |
| Same organisations, same length of time just before the signal | 6.2% |
| Lift over random days | 7.01 (95% interval 5.20 to 9.43) |
| Lift over matched organisations | 20.09 (95% interval 12.53 to 32.19) |
| Lead time (signal to tender) | median 75.0 days; middle half 43.5 to 133.0; 89% at least 30 days ahead (n=347) |
| Real tenders in scope | 14224; caught 1384 (9.7%); missed 12840 |
| Of those in Viran's dataset | 256 in scope, 56 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 904 | 38% (344) | 7.7% (1094 of 14224) | 7.07 |
| balanced | 365 | 724 | 48% (347) | 9.7% (1384 of 14224) | 7.01 |
| wide | 540 | 577 | 51% (293) | 10% (1490 of 14224) | 5.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 724 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 44% to 52% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.01 (95% interval 5.20 to 9.43) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.09 (95% interval 12.53 to 32.19) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-04: before 48% (243 of 507), after 48% (104 of 217)

## Leakage
- Signals with any linked tender: 491. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-04: before 48% (243 of 507), after 48% (104 of 217). Holds.

## Organisations
- 185 organisations in the signals, 183 found as buyers in the corpus (110 exact name, 1 by name inside name, 0 by key words, 72 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-30: Københavns Kommune - Økonomiforvaltningen, Høring af udbudsmateriale på udbud af kommunikations- og medieydelser (C8899E9B-6746-4EA7-81E7-DD2C19A7AC47). [source](https://udbud.dk/detaljevisning?noticeId=c8899e9b-6746-4ea7-81e7-dd2c19a7ac47&noticeVersion=01&noticePublicationNumber=00660707-2023)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2024-10-29.  
  **Happened** 2024-03-11, 133 days later: Københavns Kommune - Økonomiforvaltningen, Udbud af kommunikations- og medieydelser. [ted:145516-2024](https://ted.europa.eu/en/notice/-/detail/145516-2024)
- **Saw** 2024-09-20: A/S Øresund, Markedsdialog - Udvidelse af Øresundsmotorvejen (6B53DCD8-DA96-477A-A07D-CF800F1B248C). [source](https://udbud.dk/detaljevisning?noticeId=6b53dcd8-da96-477a-a07d-cf800f1b248c&noticeVersion=01&noticePublicationNumber=00568074-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-09-20.  
  **Happened** 2025-05-05, 227 days later: A/S Øresund, Udbud af hovedentreprise vedr. jord, vej og afvanding på projekt "Udvidelse af Øresundsmotorvejen" (Etape 1). [udbuddk:fbc36699-ffa4-4fd5-9b8a-de88b303c4a7](https://udbud.dk/detaljevisning?noticeId=fbc36699-ffa4-4fd5-9b8a-de88b303c4a7&noticeVersion=01&noticePublicationNumber=00285829-2025)
- **Saw** 2024-12-03: Region Nordjylland, Høring på materiale vedr. kød, pålæg og fjerkræ (D3C017B9-A715-4372-B7EE-98F1DF014C15). [source](https://udbud.dk/detaljevisning?noticeId=d3c017b9-a715-4372-b7ee-98f1df014c15&noticeVersion=01&noticePublicationNumber=00737354-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-12-03.  
  **Happened** 2025-01-15, 43 days later: Region Nordjylland, Udbud af kød, pålæg og fjerkræ. [udbuddk:0faed64d-2ffb-4a23-9a6b-74b185af69fc](https://udbud.dk/detaljevisning?noticeId=0faed64d-2ffb-4a23-9a6b-74b185af69fc&noticeVersion=01&noticePublicationNumber=00028746-2025)
- **Saw** 2025-06-18: Odsherred Kommune, Markedsdialog vedrørende udbud af skilte og øvrigt vejudstyr (0E10B6E0-F825-4351-B3F2-65F23F5F3F0F). [source](https://udbud.dk/detaljevisning?noticeId=0e10b6e0-f825-4351-b3f2-65f23f5f3f0f&noticeVersion=01&noticePublicationNumber=00393853-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-06-18.  
  **Happened** 2025-09-01, 75 days later: Odsherred Kommune, Udbud af skilte og øvrigt vejudstyr. [udbuddk:f28c1676-79e0-4b61-b44b-578524366625](https://udbud.dk/detaljevisning?noticeId=f28c1676-79e0-4b61-b44b-578524366625&noticeVersion=01&noticePublicationNumber=00567676-2025)
- **Saw** 2025-09-19: Ringkøbing-Skjern Kommune, Høring - EU udbud af rottebekæmpelse i Ringkøbing-Skjern Kommune (1BC65991-6C5B-408A-A322-E396A18D62A8). [source](https://udbud.dk/detaljevisning?noticeId=1bc65991-6c5b-408a-a322-e396a18d62a8&noticeVersion=01&noticePublicationNumber=00612751-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-09-19.  
  **Happened** 2025-10-17, 28 days later: Ringkøbing-Skjern Kommune, EU udbud af rottebekæmpelse 2025. [ted:684897-2025](https://ted.europa.eu/en/notice/-/detail/684897-2025)

Signals with no tender (false alarms): 2023-10-30 Region Sjælland (1901F8C7-6B98-4A53-BC26-BC27160DEC69); 2024-06-26 Fællesindkøb Midt (B5EA6A46-84E7-48C0-B5A7-4965E8513FF8); 2025-03-10 Danish Ministry of Defence Acquisition and Logistics Organisation (025DCC6B-898C-46A4-BAF7-7F7E0D3291C8).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
