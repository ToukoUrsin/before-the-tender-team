# PARTIAL: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (it only)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2025-04-15: before 34% (24 of 71), after 16% (5 of 31))

| | |
|---|---|
| Signals | 152 in the file, 102 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 29 of 102 (95% interval 21% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.1% (organisation level; after the signal: 29%; n=101) |
| Baseline 2: matched organisations without the signal | 3.9% (111 control organisations) |
| Same organisations, same length of time just before the signal | 3.7% |
| Lift over random days | 3.39 (95% interval 1.67 to 6.84) |
| Lift over matched organisations | 6.56 (95% interval 2.53 to 17.01) |
| Lead time (signal to tender) | median 91.0 days; middle half 35.0 to 173.0; 83% at least 30 days ahead (n=29) |
| Real tenders in scope | 7658; caught 119 (1.6%); missed 7539 |
| Of those in Viran's dataset | 172 in scope, 3 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 127 | 18% (23) | 0.9% (70 of 7658) | 3.32 |
| balanced | 365 | 102 | 28% (29) | 1.6% (119 of 7658) | 3.39 |
| wide | 540 | 80 | 35% (28) | 1.9% (149 of 7658) | 2.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 102 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 21% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.39 (95% interval 1.67 to 6.84) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.56 (95% interval 2.53 to 17.01) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 91.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-15: before 34% (24 of 71), after 16% (5 of 31)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-15: before 34% (24 of 71), after 16% (5 of 31). Does not hold.

## Organisations
- 51 organisations in the signals, 51 found as buyers in the corpus (36 exact name, 0 by name inside name, 0 by key words, 15 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-30: Københavns Kommune - Økonomiforvaltningen, Teknisk høring - Service Management System (FC914218-2106-4383-A08A-249103EBBA02). [source](https://udbud.dk/detaljevisning?noticeId=fc914218-2106-4383-a08a-249103ebba02&noticeVersion=01&noticePublicationNumber=00660415-2023)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2024-10-29.  
  **Happened** 2023-12-04, 35 days later: Københavns Kommune - Økonomiforvaltningen, Prækvalifikation til udbud af kontrakt om Service Management System. [ted:733977-2023](https://ted.europa.eu/en/notice/-/detail/733977-2023)
- **Saw** 2024-02-13: Styrelsen for Grøn Arealomlægning og Vandmiljø, Udvikling af Internet Licens System (ILS) med efterfølgende drift, support og vedligeholdelse. (93B5B279-D7E1-44F3-862E-580A72044BB4). [source](https://udbud.dk/detaljevisning?noticeId=93b5b279-d7e1-44f3-862e-580a72044bb4&noticeVersion=01&noticePublicationNumber=00091876-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-02-12.  
  **Happened** 2024-11-05, 266 days later: Styrelsen for Grøn Arealomlægning og Vandmiljø, Internet Licens System. [udbuddk:88b83d5f-1b0c-40a4-ba48-92d96b21a7f3](https://udbud.dk/detaljevisning?noticeId=88b83d5f-1b0c-40a4-ba48-92d96b21a7f3&noticeVersion=01&noticePublicationNumber=00670205-2024)
- **Saw** 2024-03-07: Region Syddanmark, Market dialogue regarding the procurement, implementation, and maintenance of a new dose planning system at the Region of Southern Denmark. (0F6F2755-6DD1-4736-B265-48DC7D352AE5). [source](https://udbud.dk/detaljevisning?noticeId=0f6f2755-6dd1-4736-b265-48dc7d352ae5&noticeVersion=01&noticePublicationNumber=00139036-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-03-07.  
  **Happened** 2024-08-27, 173 days later: Region Syddanmark, Delivery, maintenance and operation of a new Treatment Planning System.. [udbuddk:c36f2ffc-7fd4-4722-afbd-7b397255648f](https://udbud.dk/detaljevisning?noticeId=c36f2ffc-7fd4-4722-afbd-7b397255648f&noticeVersion=01&noticePublicationNumber=00511942-2024)
- **Saw** 2024-04-16: Øresundsbro Konsortiet, RFI Procure to pay / E-handelssystem (8593D0F0-9082-4AD9-B7C9-D99BD3A10D75). [source](https://udbud.dk/detaljevisning?noticeId=8593d0f0-9082-4ad9-b7c9-d99bd3a10d75&noticeVersion=01&noticePublicationNumber=00223851-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-04-16.  
  **Happened** 2024-04-24, 8 days later: Øresundsbro Konsortiet, Procure to pay / E-handelssystem. [ted:241959-2024](https://ted.europa.eu/en/notice/-/detail/241959-2024)
- **Saw** 2024-12-23: Region Hovedstaden, Høring vedr. udbud om bortskaffelse af brugt it-udstyr og andet elektronisk udstyr (93DC4B2F-D64F-4C13-A6F5-1B3CBB6ADE40). [source](https://udbud.dk/detaljevisning?noticeId=93dc4b2f-d64f-4c13-a6f5-1b3cbb6ade40&noticeVersion=01&noticePublicationNumber=00787635-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-12-23.  
  **Happened** 2025-03-24, 91 days later: Region Hovedstaden, Bortskaffelse og genbrug af brugt it-udstyr. [ted:186694-2025](https://ted.europa.eu/en/notice/-/detail/186694-2025)

Signals with no tender (false alarms): 2023-10-30 Region Sjælland (1901F8C7-6B98-4A53-BC26-BC27160DEC69); 2024-08-29 Banedanmark (2C6BF949-5C7F-4188-BFDF-A66AA0AA8C84); 2025-04-25 Fællesindkøb Midt (BF68E5A6-FF4B-4F8F-B57B-61943D0C86A3).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825077-2026](https://ted.europa.eu/en/notice/-/detail/825077-2026) 2026-11-27; [ted:825165-2026](https://ted.europa.eu/en/notice/-/detail/825165-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
