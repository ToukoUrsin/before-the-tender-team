# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (notices with a dialogue word but not hearing in the title, plus the consultation notices)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 431 in the file, 292 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 93 of 292 (95% interval 27% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.9% (organisation level; after the signal: 33%; n=260) |
| Baseline 2: matched organisations without the signal | 2.5% (183 control organisations) |
| Same organisations, same length of time just before the signal | 6.0% |
| Lift over random days | 4.67 (95% interval 2.91 to 7.49) |
| Lift over matched organisations | 12.14 (95% interval 5.93 to 24.87) |
| Lead time (signal to tender) | median 110.0 days; middle half 69.0 to 197.0; 89% at least 30 days ahead (n=93) |
| Real tenders in scope | 10799; caught 377 (3.5%); missed 10422 |
| Of those in Viran's dataset | 218 in scope, 23 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 358 | 22% (78) | 2.0% (215 of 10799) | 3.46 |
| balanced | 365 | 292 | 32% (93) | 3.5% (377 of 10799) | 4.67 |
| wide | 540 | 233 | 36% (83) | 4.0% (430 of 10799) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 292 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 27% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.67 (95% interval 2.91 to 7.49) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.14 (95% interval 5.93 to 24.87) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-15: before 31% (64 of 204), after 33% (29 of 88)

## Leakage
- Signals with any linked tender: 126. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-15: before 31% (64 of 204), after 33% (29 of 88). Holds.

## Organisations
- 112 organisations in the signals, 111 found as buyers in the corpus (69 exact name, 1 by name inside name, 0 by key words, 41 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-29: BIOFOS A/S, Markedsdialog vedr. udbud af kemikalier (jernklorid, aktivt kul, skumdæmper, kalk, ammoniakopløsning, lud, bikarbonat og salt) (1C26B246-A3BA-4CA7-B73E-8F3A7AAF55DE). [source](https://udbud.dk/detaljevisning?noticeId=1c26b246-a3ba-4ca7-b73e-8f3a7aaf55de&noticeVersion=01&noticePublicationNumber=00518399-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-08-29.  
  **Happened** 2024-11-06, 69 days later: BIOFOS A/S, Udbud af kemikalier 2024 (jernklorid, aktivt kul, skumdæmper, anti scale, kalk, ammoniakopløsning, lud, bikarbonat, salt). [udbuddk:fe550d84-e3ca-4ff1-b168-d577aa5d432d](https://udbud.dk/detaljevisning?noticeId=fe550d84-e3ca-4ff1-b168-d577aa5d432d&noticeVersion=01&noticePublicationNumber=00676653-2024)
- **Saw** 2025-01-28: Aarhus Kommune, Markedsdialog: Børne- og babyudstyr - KomUdbud (F94A7B28-775A-44B9-BAA9-855F71D9CFBE). [source](https://udbud.dk/detaljevisning?noticeId=f94a7b28-775a-44b9-baa9-855f71d9cfbe&noticeVersion=01&noticePublicationNumber=00059695-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-09-26, 241 days later: Aarhus Kommune, Udbud af børne- og babyartikler - KomUdbud. [ted:632396-2025](https://ted.europa.eu/en/notice/-/detail/632396-2025)
- **Saw** 2025-01-31: A/S Øresund, Markedsdialog vedr. etablering af Overhalingsspor ved Kalvebod, Delprojekt 1 (anlæg og konstruktioner) (B1BE8D3C-0589-44E5-80C2-1C09049A09D3). [source](https://udbud.dk/detaljevisning?noticeId=b1be8d3c-0589-44e5-80c2-1c09049a09d3&noticeVersion=01&noticePublicationNumber=00069117-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-01-31.  
  **Happened** 2025-05-21, 110 days later: A/S Øresund, Tender for a Design & Built contract regarding structures and civil works for the Kalvebod Passing Track (Sub-project 1). [ted:329023-2025](https://ted.europa.eu/en/notice/-/detail/329023-2025)
- **Saw** 2025-03-26: Kolding Kommune, Markedsundersøgelse vedr. behandling og afsætning af beton, tegl og murbrokker for Redux - Affald og Genbrug (57A63853-C153-4B0A-80B6-630534726117). [source](https://udbud.dk/detaljevisning?noticeId=57a63853-c153-4b0a-80b6-630534726117&noticeVersion=01&noticePublicationNumber=00192813-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-03-26.  
  **Happened** 2025-04-24, 29 days later: Kolding Kommune, Offentligt udbud vedr. sortering, behandling og afsætning af beton, tegl og murbrokker for Redux - Affald og Genbrug. [udbuddk:2f2c3a0f-3e5e-486c-9cc5-9dbcabb64df7](https://udbud.dk/detaljevisning?noticeId=2f2c3a0f-3e5e-486c-9cc5-9dbcabb64df7&noticeVersion=01&noticePublicationNumber=00265723-2025)
- **Saw** 2025-05-19: Region Sjælland, Markedsdialog vedr. udbud af indledende undersøgelser (C9361E58-9E19-490A-BBCD-B89384036CDD). [source](https://udbud.dk/detaljevisning?noticeId=c9361e58-9e19-490a-bbcd-b89384036cdd&noticeVersion=01&noticePublicationNumber=00319671-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-05-19.  
  **Happened** 2025-12-02, 197 days later: Region Sjælland, Udbud af rammeaftaler om tekniske rådgiverydelser og bistand i forbindelse med jordforureningsundersøgelser efter jordforureningsloven i Region Sjælland. [udbuddk:2abf0acb-e615-430c-b578-cb5d16ac9f66](https://udbud.dk/detaljevisning?noticeId=2abf0acb-e615-430c-b578-cb5d16ac9f66&noticeVersion=01&noticePublicationNumber=00799558-2025)

Signals with no tender (false alarms): 2023-10-30 Region Sjælland (1901F8C7-6B98-4A53-BC26-BC27160DEC69); 2024-07-12 Rigspolitiet (58113AD3-0FFA-4158-819A-B1835AB1A220); 2025-04-01 De Nationale Geologiske Undersøgelser for Danmark og Grønland (E4D1C99C-E98E-4BB5-AE9C-26482F5357C8).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
