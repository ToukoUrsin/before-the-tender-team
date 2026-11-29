# PROVEN: Denmark: prior notices on udbud.dk that name no dialogue or hearing, then the call for the same object (contrast group)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a prior notice on udbud.dk that names no dialogue or hearing, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 393 in the file, 266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 142 of 266 (95% interval 47% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.3% (organisation level; after the signal: 53%; n=238) |
| Baseline 2: matched organisations without the signal | 1.8% (191 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 6.22 (95% interval 4.03 to 9.58) |
| Lift over matched organisations | 26.89 (95% interval 11.49 to 62.92) |
| Lead time (signal to tender) | median 65.0 days; middle half 41.0 to 119.2; 86% at least 30 days ahead (n=142) |
| Real tenders in scope | 12217; caught 568 (4.7%); missed 11649 |
| Of those in Viran's dataset | 243 in scope, 18 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 338 | 49% (166) | 4.1% (496 of 12217) | 9.08 |
| balanced | 365 | 266 | 53% (142) | 4.7% (568 of 12217) | 6.22 |
| wide | 540 | 211 | 54% (113) | 5.0% (610 of 12217) | 11.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 266 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 47% to 59% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.22 (95% interval 4.03 to 9.58) over a baseline of 8.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.89 (95% interval 11.49 to 62.92) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-01: before 53% (98 of 186), after 55% (44 of 80)

## Leakage
- Signals with any linked tender: 198. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-01: before 53% (98 of 186), after 55% (44 of 80). Holds.

## Organisations
- 136 organisations in the signals, 136 found as buyers in the corpus (86 exact name, 0 by name inside name, 0 by key words, 50 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-27: Esbjerg Kommune, Udbud af bleer til Esbjerg Kommune (BBBC2905-81DB-42EC-9F1A-2449C3A6C84D). [source](https://udbud.dk/detaljevisning?noticeId=bbbc2905-81db-42ec-9f1a-2449c3a6c84d&noticeVersion=01&noticePublicationNumber=00183209-2024)  
  **Predicted** If a Danish buyer publishes a prior notice on udbud.dk that names no dialogue or hearing, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-03-27.  
  **Happened** 2024-05-30, 64 days later: Esbjerg Kommune, Udbud af bleer til Esbjerg Kommune. [udbuddk:eb6512e3-fa39-40fe-90e0-4cef857e3676](https://udbud.dk/detaljevisning?noticeId=eb6512e3-fa39-40fe-90e0-4cef857e3676&noticeVersion=01&noticePublicationNumber=00321035-2024)
- **Saw** 2024-06-28: Ordrupgårdsamlingen, Udbud af cafedrift på Ordrupgaard (357EF22F-AE1D-42F3-BC90-05226326F926). [source](https://udbud.dk/detaljevisning?noticeId=357ef22f-ae1d-42f3-bc90-05226326f926&noticeVersion=01&noticePublicationNumber=00384778-2024)  
  **Predicted** If a Danish buyer publishes a prior notice on udbud.dk that names no dialogue or hearing, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-06-28.  
  **Happened** 2024-08-08, 41 days later: Ordrupgårdsamlingen, Udbud af cafedrift på Ordrupgaard. [ted:476962-2024](https://ted.europa.eu/en/notice/-/detail/476962-2024)
- **Saw** 2024-08-19: Aalborg kommune, EU-udbud vedrørende levering af ortopædisk fodtøj og fodindlæg med tilhørende tilretninger og reparationer. (A50DB717-2323-4EC2-9DE9-EE80053CB5A6). [source](https://udbud.dk/detaljevisning?noticeId=a50db717-2323-4ec2-9de9-ee80053cb5a6&noticeVersion=01&noticePublicationNumber=00497163-2024)  
  **Predicted** If a Danish buyer publishes a prior notice on udbud.dk that names no dialogue or hearing, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-08-19.  
  **Happened** 2024-09-12, 24 days later: Aalborg kommune, EU-udbud vedrørende levering af ortopædisk fodtøj og fodindlæg med tilhørende tilretninger og reparationer.. [udbuddk:d873063e-2c02-4ace-9105-38321c62254b](https://udbud.dk/detaljevisning?noticeId=d873063e-2c02-4ace-9105-38321c62254b&noticeVersion=01&noticePublicationNumber=00547755-2024)
- **Saw** 2024-10-31: Region Hovedstaden, Flights CPH/RNN for patients and staff. (5A130CBD-FF9D-438A-8D68-A6435375D3F7). [source](https://udbud.dk/detaljevisning?noticeId=5a130cbd-ff9d-438a-8d68-a6435375d3f7&noticeVersion=01&noticePublicationNumber=00663255-2024)  
  **Predicted** If a Danish buyer publishes a prior notice on udbud.dk that names no dialogue or hearing, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-10-31.  
  **Happened** 2025-04-17, 168 days later: Region Hovedstaden, Flights CPH/RNN for patients and staff. [ted:252735-2025](https://ted.europa.eu/en/notice/-/detail/252735-2025)
- **Saw** 2025-01-22: Slots- og Kulturstyrelsen, KB Transformation af Danske Sal (4167F6D4-3BBA-4AD4-B508-26463FDF278F). [source](https://udbud.dk/detaljevisning?noticeId=4167f6d4-3bba-4ad4-b508-26463fdf278f&noticeVersion=01&noticePublicationNumber=00046613-2025)  
  **Predicted** If a Danish buyer publishes a prior notice on udbud.dk that names no dialogue or hearing, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-05-19, 117 days later: Slots- og Kulturstyrelsen, KB Transformation af Danske Sal. [udbuddk:0ff53869-64f8-4877-a5d8-07bc9c7f1257](https://udbud.dk/detaljevisning?noticeId=0ff53869-64f8-4877-a5d8-07bc9c7f1257&noticeVersion=01&noticePublicationNumber=00321800-2025)

Signals with no tender (false alarms): 2023-11-03 Fjernvarme Fyn Produktion A/S (E74E484A-E01B-457F-B05A-6FD75C2C9CCF); 2024-07-04 Københavns Kommune - Økonomiforvaltningen (1DB10CBD-BBEC-4607-80F9-3CB4FDBC2E75); 2025-02-24 Trekantområdets Brandvæsen I/S (E3696B4E-E8D6-4085-AE1C-3A0DE7C103D5).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
