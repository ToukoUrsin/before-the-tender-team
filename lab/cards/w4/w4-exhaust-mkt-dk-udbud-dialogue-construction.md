# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (construction only)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 85 in the file, 58 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 26 of 58 (95% interval 33% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 43%; n=53) |
| Baseline 2: matched organisations without the signal | 3.1% (129 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 3.18 (95% interval 1.52 to 6.64) |
| Lift over matched organisations | 11.52 (95% interval 3.15 to 42.20) |
| Lead time (signal to tender) | median 115.0 days; middle half 50.8 to 162.5; 85% at least 30 days ahead (n=26) |
| Real tenders in scope | 5429; caught 124 (2.3%); missed 5305 |
| Of those in Viran's dataset | 120 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 72 | 40% (29) | 1.7% (91 of 5429) | 4.09 |
| balanced | 365 | 58 | 45% (26) | 2.3% (124 of 5429) | 3.18 |
| wide | 540 | 49 | 47% (23) | 2.4% (131 of 5429) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 58 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 33% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.18 (95% interval 1.52 to 6.64) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.52 (95% interval 3.15 to 42.20) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-02: before 48% (19 of 40), after 39% (7 of 18)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-02: before 48% (19 of 40), after 39% (7 of 18). Holds.

## Organisations
- 48 organisations in the signals, 48 found as buyers in the corpus (34 exact name, 0 by name inside name, 0 by key words, 14 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-17: BIOFOS A/S, Markedsdialog Analyseopgaver vedr. spildevand, slam, aske, kedelvand og røggas (2957FBBB-1AAB-48C8-9B5C-C62E81918585). [source](https://udbud.dk/detaljevisning?noticeId=2957fbbb-1aab-48c8-9b5c-c62e81918585&noticeVersion=01&noticePublicationNumber=00356173-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-06-17.  
  **Happened** 2024-07-10, 23 days later: BIOFOS A/S, Udbud af analyseopgaver vedr. spildevand, slam, aske, kedelvand og røggas. [udbuddk:9b03ed9e-9dda-459b-bb62-abebbee4a78c](https://udbud.dk/detaljevisning?noticeId=9b03ed9e-9dda-459b-bb62-abebbee4a78c&noticeVersion=01&noticePublicationNumber=00411571-2024)
- **Saw** 2024-09-20: A/S Øresund, Markedsdialog - Udvidelse af Øresundsmotorvejen (6B53DCD8-DA96-477A-A07D-CF800F1B248C). [source](https://udbud.dk/detaljevisning?noticeId=6b53dcd8-da96-477a-a07d-cf800f1b248c&noticeVersion=01&noticePublicationNumber=00568074-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-09-20.  
  **Happened** 2025-05-05, 227 days later: A/S Øresund, Udbud af hovedentreprise vedr. jord, vej og afvanding på projekt "Udvidelse af Øresundsmotorvejen" (Etape 1). [ted:285829-2025](https://ted.europa.eu/en/notice/-/detail/285829-2025)
- **Saw** 2025-01-31: A/S Øresund, Markedsdialog vedr. etablering af Overhalingsspor ved Kalvebod, Delprojekt 1 (anlæg og konstruktioner) (B1BE8D3C-0589-44E5-80C2-1C09049A09D3). [source](https://udbud.dk/detaljevisning?noticeId=b1be8d3c-0589-44e5-80c2-1c09049a09d3&noticeVersion=01&noticePublicationNumber=00069117-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-01-31.  
  **Happened** 2025-05-21, 110 days later: A/S Øresund, Tender for a Design & Built contract regarding structures and civil works for the Kalvebod Passing Track (Sub-project 1). [ted:329023-2025](https://ted.europa.eu/en/notice/-/detail/329023-2025)
- **Saw** 2025-03-05: Ikast-Brande Kommune, Serviceaftale på ventilationsanlæg (C8995E5B-B1D5-4F59-B06D-7363A5303415). [source](https://udbud.dk/detaljevisning?noticeId=c8995e5b-b1d5-4f59-b06d-7363a5303415&noticeVersion=01&noticePublicationNumber=00143788-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-03-05.  
  **Happened** 2025-04-24, 50 days later: Ikast-Brande Kommune, Serviceaftale på ventilationsanlæg. [udbuddk:55634950-ff27-4d3e-a0e2-a09177f66bf2](https://udbud.dk/detaljevisning?noticeId=55634950-ff27-4d3e-a0e2-a09177f66bf2&noticeVersion=01&noticePublicationNumber=00263258-2025)
- **Saw** 2025-10-09: Vejdirektoratet, 80170 Ny Midtjysk Motorvej vest om Viborg, Klode Mølle – Løvel. Markedsdialog om rådgiverudbud (99CD1CFA-7F88-437B-B873-13AE31C619E6). [source](https://udbud.dk/detaljevisning?noticeId=99cd1cfa-7f88-437b-b873-13ae31c619e6&noticeVersion=01&noticePublicationNumber=00663526-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-10-09.  
  **Happened** 2026-03-10, 152 days later: Vejdirektoratet, 80170.R02 Rådgivning vedr. bygværker, baneteknik, natur, geoteknik mv., Ny Midtjysk Motorvej vest om Viborg, Klode Mølle – Løvel. [ted:166337-2026](https://ted.europa.eu/en/notice/-/detail/166337-2026)

Signals with no tender (false alarms): 2024-01-26 Region Sjælland (347F4CD8-B622-4452-9547-4064C463BAD9); 2024-08-01 Naturstyrelsen (FA449060-E8B0-4918-B099-04E3F19B79C0); 2025-04-02 Trafikstyrelsen (5D1D6E69-B317-42D6-AB07-7942E697B316).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825077-2026](https://ted.europa.eu/en/notice/-/detail/825077-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
