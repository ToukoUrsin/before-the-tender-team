# PARTIAL: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first five CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.31 to 1.49) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 5182 in the file, 3755 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 1531 of 3755 (95% interval 39% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 41%; n=3755) |
| Baseline 2: matched organisations without the signal | 17% (333 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.40 (95% interval 1.31 to 1.49) |
| Lift over matched organisations | 2.45 (95% interval 2.25 to 2.65) |
| Lead time (signal to tender) | median 122.0 days; middle half 60.0 to 201.0; 85% at least 30 days ahead (n=1531) |
| Real tenders in scope | 39979; caught 3751 (9.4%); missed 36228 |
| Of those in Viran's dataset | 284 in scope, 42 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4423 | 30% (1307) | 6.2% (2490 of 39979) | 1.41 |
| balanced | 365 | 3755 | 41% (1531) | 9.4% (3751 of 39979) | 1.40 |
| wide | 540 | 3186 | 44% (1408) | 11% (4259 of 39979) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3755 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 39% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.31 to 1.49) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.45 (95% interval 2.25 to 2.65) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 122.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-06: before 34% (895 of 2632), after 57% (636 of 1123)

## Leakage
- Signals with any linked tender: 2751. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 73 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-06: before 34% (895 of 2632), after 57% (636 of 1123). Holds.

## Organisations
- 732 organisations in the signals, 718 found as buyers in the corpus (716 exact name, 2 by name inside name, 0 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-21: Ministerie van Landbouw, Natuur en Voedselkwaliteit, Cateringdienstverlening t.b.v. CDV Dienst Justitiële Inrichtingen (DJI) | CPV 55500000 55520000 (TN-392148). [source](https://www.tenderned.nl/aankondigingen/overzicht/283551)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first five CPV digits (on TenderNed or TED) within 365 days. Window closes 2023-12-21.  
  **Happened** 2023-10-06, 289 days later: Ministerie van Landbouw, Natuur en Voedselkwaliteit, Cateringdienstverlening ten behoeve van Concerndienstverlener Facilitair Bedrijf Dienst Justitiële Inrichtingen. [ted:605404-2023](https://ted.europa.eu/en/notice/-/detail/605404-2023)
- **Saw** 2023-07-14: N.V. Nederlandse Gasunie, Temporary H2 Compression | CPV 42120000 (TN-421069). [source](https://www.tenderned.nl/aankondigingen/overzicht/303864)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first five CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-07-13.  
  **Happened** 2024-01-31, 201 days later: N.V. Nederlandse Gasunie, Hydrogen Compressor H2CAST. [ted:65528-2024](https://ted.europa.eu/en/notice/-/detail/65528-2024)
- **Saw** 2023-09-28: Belastingdienst, Oplossing ter vervanging van het huidige Rijksbrede LMS | CPV 48000000 (TN-431409). [source](https://www.tenderned.nl/aankondigingen/overzicht/311276)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first five CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-09-27.  
  **Happened** 2023-10-17, 19 days later: Belastingdienst, PKI Public Certificaten. [ted:629244-2023](https://ted.europa.eu/en/notice/-/detail/629244-2023)
- **Saw** 2024-06-16: Provincie Noord-Brabant, Marktconsultatie Raamovereenkomsten ingenieurs- en adviesdiensten 2025 | CPV 71300000 45111250 71332000 72300000 73000000 (TN-471067). [source](https://www.tenderned.nl/aankondigingen/overzicht/339687)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first five CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-06-16.  
  **Happened** 2024-10-16, 122 days later: Provincie Noord-Brabant, Raamovereenkomsten ingenieurs- en adviesdiensten 2025 - 2028. [ted:625080-2024](https://ted.europa.eu/en/notice/-/detail/625080-2024)
- **Saw** 2025-03-28: Naturalis Biodiversity Center, Marktconsultatie server- en werkplekhardware met bijbehorende dienstverlening | CPV 30200000 30211000 30213100 30213300 30214000 (TN-514781). [source](https://www.tenderned.nl/aankondigingen/overzicht/372722)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first five CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-03-28.  
  **Happened** 2025-05-27, 60 days later: Naturalis Biodiversity Center, Server- en werkplekhardware met bijbehorende dienstverlening. [ted:341582-2025](https://ted.europa.eu/en/notice/-/detail/341582-2025)

Signals with no tender (false alarms): 2021-01-07 Fontys Hogescholen (TN-295893); 2022-08-11 Gemeente Utrecht (TN-372968); 2024-04-24 Rijkswaterstaat Programma's, Projecten en Onderhoud (TN-464326).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824699-2026](https://ted.europa.eu/en/notice/-/detail/824699-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
