# DEAD: Netherlands: an outside organisation's name first appears in a buyer's tender documents

**Idea.** The file properties of tender documents name the organisation whose software wrote them. When an adviser or purchasing bureau shows up at a buyer for the first time, the buyer may be starting a run of tenders with that adviser.
**Rule.** If an outside organisation's name first appears in the file properties of a Dutch buyer's tender documents, expect another contract notice from the same buyer (TenderNed or TED) 15 to 180 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API: Office files (docx, xlsx) attached to contract notices, market consultations and prior notices; field Company in docProps/app.xml. No personal fields are read.

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.88, interval 0.84 to 0.92, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 71% of random days are followed by one inside the window, so the best possible lift is 1.40 and the measured one is 0.88

| | |
|---|---|
| Signals | 2026 in the file, 1819 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 1142 of 1819 (95% interval 61% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 71% (organisation level; after the signal: 63%; n=1819) |
| Baseline 2: matched organisations without the signal | 71% (339 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 0.88 (95% interval 0.84 to 0.92) |
| Lift over matched organisations | 0.89 (95% interval 0.85 to 0.93) |
| Lead time (signal to tender) | median 36.0 days; middle half 23.0 to 75.0; 62% at least 30 days ahead (n=1142) |
| Real tenders in scope | 36098; caught 8068 (22%); missed 28030 |
| Of those in Viran's dataset | 265 in scope, 78 caught |

## What to tune: how long we wait for the next contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1923 | 52% (1005) | 12% (4292 of 36098) | 0.89 |
| balanced | 180 | 1819 | 63% (1142) | 22% (8068 of 36098) | 0.88 |
| wide | 365 | 1631 | 74% (1209) | 36% (13141 of 36098) | 0.92 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1819 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 61% to 65% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.88 (95% interval 0.84 to 0.92) over a baseline of 71%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.89 (95% interval 0.85 to 0.93) over a baseline of 71%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-11: before 53% (680 of 1273), after 85% (462 of 546)

## Leakage
- Signals with any linked tender: 1792. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-11: before 53% (680 of 1273), after 85% (462 of 546). Holds.

## Organisations
- 1023 organisations in the signals, 1022 found as buyers in the corpus (1022 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-10: Gemeente Meerssen, Groen onderhouds gemeente Meerssen | notice type VAK | tender documents carry the organisation name: Kragten | file created 2013-01-11, notice published 2023-09-10 (TN-309482). [source](https://www.tenderned.nl/aankondigingen/overzicht/309482)  
  **Predicted** If an outside organisation's name first appears in the file properties of a Dutch buyer's tender documents, expect another contract notice from the same buyer (TenderNed or TED) 15 to 180 days later. Window closes 2024-03-08.  
  **Happened** 2023-11-24, 75 days later: Gemeente Meerssen, Groen onderhouds gemeente Meerssen. [ted:715902-2023](https://ted.europa.eu/en/notice/-/detail/715902-2023)
- **Saw** 2024-01-24: Gemeente Berkelland, Bouwteam Neede Noord Oost | notice type AAO | tender documents carry the organisation name: (name in the file; shown only for organisations seen at 3 or more buyers) | file created 2024-02-08, notice published 2024-01-24 (TN-323580). [source](https://www.tenderned.nl/aankondigingen/overzicht/323580)  
  **Predicted** If an outside organisation's name first appears in the file properties of a Dutch buyer's tender documents, expect another contract notice from the same buyer (TenderNed or TED) 15 to 180 days later. Window closes 2024-07-22.  
  **Happened** 2024-05-29, 126 days later: Gemeente Berkelland, Onderhoud watergangen 2024 - 2027, gemeente Berkelland. [ted:316813-2024](https://ted.europa.eu/en/notice/-/detail/316813-2024)
- **Saw** 2024-03-03: Spaarnelanden N.V., Levering veiligheids- en signaalkleding inclusief aanverwante diensten | notice type AAO | tender documents carry the organisation name: CloudedHosting | file created 2020-01-14, notice published 2024-03-03 (TN-327822). [source](https://www.tenderned.nl/aankondigingen/overzicht/327822)  
  **Predicted** If an outside organisation's name first appears in the file properties of a Dutch buyer's tender documents, expect another contract notice from the same buyer (TenderNed or TED) 15 to 180 days later. Window closes 2024-08-30.  
  **Happened** 2024-04-08, 36 days later: Spaarnelanden N.V., Levering veiligheids- en signaalkleding inclusief aanverwante diensten. [ted:205287-2024](https://ted.europa.eu/en/notice/-/detail/205287-2024)
- **Saw** 2025-01-07: MBO Amersfoort, Inhuur personeel | notice type AAO | tender documents carry the organisation name: Damsté advocaten | file created 2024-07-30, notice published 2025-01-07 (TN-362908). [source](https://www.tenderned.nl/aankondigingen/overzicht/362908)  
  **Predicted** If an outside organisation's name first appears in the file properties of a Dutch buyer's tender documents, expect another contract notice from the same buyer (TenderNed or TED) 15 to 180 days later. Window closes 2025-07-06.  
  **Happened** 2025-01-30, 23 days later: MBO Amersfoort, Student Informatie Systeem 2024. [ted:64632-2025](https://ted.europa.eu/en/notice/-/detail/64632-2025)
- **Saw** 2025-06-19: Ministerie van Economische Zaken, Rijksdienst voor Ondernemend Nederland (RVO), Supporting the development of a common vision and a strategic plan within the “Vallée du Niger” program on the sustainable management of natural resources in the Niger Valley in Niger | notice type AAO | tender documents carry the organisation name: ARCADIS | file created 2014-03-12, notice publishe (TN-382851). [source](https://www.tenderned.nl/aankondigingen/overzicht/382851)  
  **Predicted** If an outside organisation's name first appears in the file properties of a Dutch buyer's tender documents, expect another contract notice from the same buyer (TenderNed or TED) 15 to 180 days later. Window closes 2025-12-16.  
  **Happened** 2025-07-07, 18 days later: Ministerie van Economische Zaken, Rijksdienst voor Ondernemend Nederland (RVO), IWR2025|Werkplekhardware|Laptops en Vaste ICT-werkplekken. [ted:440636-2025](https://ted.europa.eu/en/notice/-/detail/440636-2025)

Signals with no tender (false alarms): 2022-01-05 Campus Deltion College (TN-248613); 2022-08-17 GGD Hart voor Brabant - vestiging 's-Hertogenbosch (TN-269720); 2023-04-21 Gemeente Stein (TN-295750).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824699-2026](https://ted.europa.eu/en/notice/-/detail/824699-2026) 2026-11-27; [ted:824991-2026](https://ted.europa.eu/en/notice/-/detail/824991-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-docmeta-nl-national-aao.jsonl (3867 tenders). Thresholds: lab/bench.py, top of file.
