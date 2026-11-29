# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (prior notices with the word only in the description)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 358 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 130 of 240 (95% interval 48% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.3% (organisation level; after the signal: 53%; n=212) |
| Baseline 2: matched organisations without the signal | 2.5% (140 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 7.10 (95% interval 4.36 to 11.57) |
| Lift over matched organisations | 20.08 (95% interval 9.32 to 43.24) |
| Lead time (signal to tender) | median 84.0 days; middle half 53.0 to 178.5; 92% at least 30 days ahead (n=130) |
| Real tenders in scope | 11598; caught 500 (4.3%); missed 11098 |
| Of those in Viran's dataset | 229 in scope, 13 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 299 | 39% (116) | 3.1% (365 of 11598) | 6.21 |
| balanced | 365 | 240 | 54% (130) | 4.3% (500 of 11598) | 7.10 |
| wide | 540 | 196 | 59% (115) | 4.6% (536 of 11598) | 6.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 48% to 60% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.10 (95% interval 4.36 to 11.57) over a baseline of 7.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.08 (95% interval 9.32 to 43.24) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-05: before 55% (93 of 168), after 51% (37 of 72)

## Leakage
- Signals with any linked tender: 184. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-05: before 55% (93 of 168), after 51% (37 of 72). Holds.

## Organisations
- 98 organisations in the signals, 97 found as buyers in the corpus (71 exact name, 0 by name inside name, 0 by key words, 26 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-20: Styrelsen for Grøn Arealomlægning og Vandmiljø, Udvikling af Internet Licens System (ILS) med efterfølgende drift, support og vedligeholdelse. (7D9CD7C4-C405-430B-BFD9-16E3E7DECE41). [source](https://udbud.dk/detaljevisning?noticeId=7d9cd7c4-c405-430b-bfd9-16e3e7dece41&noticeVersion=01&noticePublicationNumber=00103859-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-02-19.  
  **Happened** 2024-11-05, 259 days later: Landbrugsstyrelsen, Internet Licens System. [ted:670205-2024](https://ted.europa.eu/en/notice/-/detail/670205-2024)
- **Saw** 2024-05-29: Staten og Kommunernes Indkøbsservice A/S, Tele og data (2025) (2651448D-917B-48E7-86B5-B81FE3D5B22F). [source](https://udbud.dk/detaljevisning?noticeId=2651448d-917b-48e7-86b5-b81fe3d5b22f&noticeVersion=01&noticePublicationNumber=00318227-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-05-29.  
  **Happened** 2024-11-22, 177 days later: Staten og Kommunernes Indkøbsservice A/S, Tele og data (2025). [ted:713313-2024](https://ted.europa.eu/en/notice/-/detail/713313-2024)
- **Saw** 2024-07-11: Fællesindkøb Midt, Tolkeydelser til Horsens Kommune (0B9F5617-13AE-4D1E-BFFD-D89A49A154EE). [source](https://udbud.dk/detaljevisning?noticeId=0b9f5617-13ae-4d1e-bffd-d89a49a154ee&noticeVersion=01&noticePublicationNumber=00416228-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-07-11.  
  **Happened** 2024-09-02, 53 days later: Fællesindkøb Midt, Tolkeydelser til Horsens Kommune. [udbuddk:c096af77-58e4-43f5-9114-bf40e77ee1a6](https://udbud.dk/detaljevisning?noticeId=c096af77-58e4-43f5-9114-bf40e77ee1a6&noticeVersion=01&noticePublicationNumber=00522912-2024)
- **Saw** 2024-11-22: Staten og Kommunernes Indkøbsservice A/S, 50.55 Kontorartikler (2025) (E4C27F87-B5A6-41BE-87CC-138FAF3D6FF3). [source](https://udbud.dk/detaljevisning?noticeId=e4c27f87-b5a6-41be-87cc-138faf3d6ff3&noticeVersion=01&noticePublicationNumber=00713318-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-11-22.  
  **Happened** 2025-02-14, 84 days later: Staten og Kommunernes Indkøbsservice A/S, 50.21 Skole-, hobby- og beskæftigelsesartikler. [udbuddk:413ecb7b-1909-4764-b9b3-5e92ce8a12fa](https://udbud.dk/detaljevisning?noticeId=413ecb7b-1909-4764-b9b3-5e92ce8a12fa&noticeVersion=01&noticePublicationNumber=00102468-2025)
- **Saw** 2025-09-03: Fredensborg kommune, EU-udbud af kontrakt om levering af rengøringscontrolling til Fredensborg Kommune (A60B8668-C396-4CB0-A0FE-F2C0CE1E7F63). [source](https://udbud.dk/detaljevisning?noticeId=a60b8668-c396-4cb0-a0fe-f2c0ce1e7f63&noticeVersion=01&noticePublicationNumber=00573457-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-09-03.  
  **Happened** 2025-10-03, 30 days later: Fredensborg kommune, EU-udbud af kontrakt om levering af rengøringscontrolling til Fredensborg Kommune. [udbuddk:c67406ae-3b5d-4123-8746-1839c8543b89](https://udbud.dk/detaljevisning?noticeId=c67406ae-3b5d-4123-8746-1839c8543b89&noticeVersion=01&noticePublicationNumber=00648416-2025)

Signals with no tender (false alarms): 2023-11-10 Rigspolitiet (06D90C6E-B28D-4E48-BFD0-F223C9C50A7F); 2024-06-21 Energinet Eltransmission A/S (DD6DF5DA-004D-4A97-8E30-6FF56BB16F94); 2025-02-21 Danish Ministry of Defence Acquisition and Logistics Organisation (31060BF8-312C-48B0-8566-59D3414A357D).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
