# PROVEN: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (transport only)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 69 in the file, 54 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 26 of 54 (95% interval 35% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.5% (organisation level; after the signal: 49%; n=49) |
| Baseline 2: matched organisations without the signal | 1.5% (80 control organisations) |
| Same organisations, same length of time just before the signal | 3.7% |
| Lift over random days | 5.25 (95% interval 2.12 to 13.03) |
| Lift over matched organisations | 20.38 (95% interval 3.65 to 113.90) |
| Lead time (signal to tender) | median 113.0 days; middle half 68.5 to 215.0; 85% at least 30 days ahead (n=26) |
| Real tenders in scope | 6637; caught 90 (1.4%); missed 6547 |
| Of those in Viran's dataset | 144 in scope, 1 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 60 | 28% (17) | 0.9% (60 of 6637) | 2.74 |
| balanced | 365 | 54 | 48% (26) | 1.4% (90 of 6637) | 5.25 |
| wide | 540 | 45 | 56% (25) | 1.5% (97 of 6637) | 5.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 54 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 35% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.25 (95% interval 2.12 to 13.03) over a baseline of 8.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.38 (95% interval 3.65 to 113.90) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-05: before 50% (19 of 38), after 44% (7 of 16)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-05: before 50% (19 of 38), after 44% (7 of 16). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (25 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-31: Sydvestjysk Brandvæsen I/S, Indkøb af specialkøretøj, der er særligt egnet til brande i store og komplekse bygninger herunder kemikalievirksomheder (16D25BD4-992D-422E-8350-6854FA267CB3). [source](https://udbud.dk/detaljevisning?noticeId=16d25bd4-992d-422e-8350-6854fa267cb3&noticeVersion=01&noticePublicationNumber=00663856-2024)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2025-10-31.  
  **Happened** 2025-05-28, 209 days later: Sydvestjysk Brandvæsen I/S, Udbud af turbinesprøjte til Sydvestjysk Brandvæsen. [ted:345824-2025](https://ted.europa.eu/en/notice/-/detail/345824-2025)
- **Saw** 2025-02-06: Struer Kommune, Høring af udbudsmateriale på elektrificering af Venø Færgen (F8BD2C18-321E-415C-87CD-35BB96D2813C). [source](https://udbud.dk/detaljevisning?noticeId=f8bd2c18-321e-415c-87cd-35bb96d2813c&noticeVersion=01&noticePublicationNumber=00081027-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-02-06.  
  **Happened** 2025-04-15, 68 days later: Struer Kommune, Udbud på elektrificering af Venø Færgen. [udbuddk:1f17c6c0-ed1d-47a9-a0af-485370db7a6f](https://udbud.dk/detaljevisning?noticeId=1f17c6c0-ed1d-47a9-a0af-485370db7a6f&noticeVersion=01&noticePublicationNumber=00244835-2025)
- **Saw** 2025-06-02: Silkeborg Kommune, Forhåndsmeddelelse om markedsdialog vedrørende drift og vedligehold af Silkeborg Kommunes flåde af køretøjer (751B5C07-F26C-45D0-B747-41987945BBD7). [source](https://udbud.dk/detaljevisning?noticeId=751b5c07-f26c-45d0-b747-41987945bbd7&noticeVersion=01&noticePublicationNumber=00351378-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-06-02.  
  **Happened** 2025-09-10, 100 days later: Silkeborg Kommune, Udbud vedrørende håndtering af dæk- og hjulskift samt dækopbevaring og udskiftning af dæk på  Silkeborg Kommunes sundhed og omsorgsbiler under Flådestyringsorganisationen.. [udbuddk:cd7cb59a-c627-4782-bcf8-4e62f52b436a](https://udbud.dk/detaljevisning?noticeId=cd7cb59a-c627-4782-bcf8-4e62f52b436a&noticeVersion=01&noticePublicationNumber=00590829-2025)
- **Saw** 2025-06-04: Rigspolitiet, Markedsdialog for kommende udbud af flytteydelser (1C4A34FC-284F-431A-ADC6-D6EC71718EBD). [source](https://udbud.dk/detaljevisning?noticeId=1c4a34fc-284f-431a-adc6-d6ec71718ebd&noticeVersion=01&noticePublicationNumber=00360644-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-06-04.  
  **Happened** 2026-02-06, 247 days later: Rigspolitiet, Udbud af flytteydelser i Region Hovedstaden. [udbuddk:4cc91230-be6a-491e-92d3-60d553c35f88](https://udbud.dk/detaljevisning?noticeId=4cc91230-be6a-491e-92d3-60d553c35f88&noticeVersion=01&noticePublicationNumber=00088733-2026)
- **Saw** 2025-10-29: Region Nordjylland, Udbud af Buskørsel mellem Aalborg Universitetshospital og Thisted Sygehus (6ABA1CB1-AB2B-4E53-9BC9-6B5C6B03DAA9). [source](https://udbud.dk/detaljevisning?noticeId=6aba1cb1-ab2b-4e53-9bc9-6b5c6b03daa9&noticeVersion=01&noticePublicationNumber=00714230-2025)  
  **Predicted** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days. Window closes 2026-10-29.  
  **Happened** 2025-11-20, 22 days later: Region Nordjylland, Udbud af Buskørsel mellem Aalborg Universitetshospital og Thisted Sygehus. [udbuddk:cc82b25a-289d-409f-a1d0-e1edd786ec0e](https://udbud.dk/detaljevisning?noticeId=cc82b25a-289d-409f-a1d0-e1edd786ec0e&noticeVersion=01&noticePublicationNumber=00769254-2025)

Signals with no tender (false alarms): 2023-11-08 Ringkøbing-Skjern Kommune (E3A30584-7B09-400D-AA3F-4AB9E9BF2187); 2024-03-12 Aarhus Universitet (CAF52E38-2541-47FF-9128-713772A93BB6); 2025-03-03 Aalborg Service A/S (D3D74C80-20C9-44D9-9D65-A322E6EC393E).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825077-2026](https://ted.europa.eu/en/notice/-/detail/825077-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.
