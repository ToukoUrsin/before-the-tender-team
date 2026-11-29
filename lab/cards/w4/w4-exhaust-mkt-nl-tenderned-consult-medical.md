# DEAD: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (medical and lab only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.09, interval 0.92 to 1.30, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 304 in the file, 208 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 119 of 208 (95% interval 50% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 57%; n=208) |
| Baseline 2: matched organisations without the signal | 12% (203 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.09 (95% interval 0.92 to 1.30) |
| Lift over matched organisations | 4.88 (95% interval 3.30 to 7.20) |
| Lead time (signal to tender) | median 85.0 days; middle half 24.5 to 180.5; 65% at least 30 days ahead (n=119) |
| Real tenders in scope | 9896; caught 275 (2.8%); missed 9621 |
| Of those in Viran's dataset | 112 in scope, 38 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 254 | 49% (124) | 2.2% (219 of 9896) | 1.02 |
| balanced | 365 | 208 | 57% (119) | 2.8% (275 of 9896) | 1.09 |
| wide | 540 | 178 | 60% (106) | 3.0% (298 of 9896) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 208 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 50% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.92 to 1.30) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.88 (95% interval 3.30 to 7.20) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 48% (70 of 145), after 78% (49 of 63)

## Leakage
- Signals with any linked tender: 224. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (7.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-19: before 48% (70 of 145), after 78% (49 of 63). Holds.

## Organisations
- 73 organisations in the signals, 73 found as buyers in the corpus (73 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-30: Hogeschool Inholland, Marktconsultatie EA Buckykamer Hogeschool Inholland | CPV 33100000 50400000 (TN-449694). [source](https://www.tenderned.nl/aankondigingen/overzicht/324399)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-01-29.  
  **Happened** 2024-04-24, 85 days later: Hogeschool Inholland, De levering en het onderhoud van Buckykamers Hogeschool Inholland. [ted:243592-2024](https://ted.europa.eu/en/notice/-/detail/243592-2024)
- **Saw** 2024-05-14: Erasmus MC, TAVI Erasmus MC | CPV 33182220 (TN-467347). [source](https://www.tenderned.nl/aankondigingen/overzicht/336227)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-05-14.  
  **Happened** 2024-06-07, 24 days later: Erasmus MC, Rugsystemen, beeldvorming- en navigatieapparatuur. [ted:337340-2024](https://ted.europa.eu/en/notice/-/detail/337340-2024)
- **Saw** 2025-04-24: gemeente Nijmegen, Vooraankondiging Marktconsultatie WMO Hulpmiddelen Rijk van Nijmegen | CPV 33196000 (TN-524084). [source](https://www.tenderned.nl/aankondigingen/overzicht/376408)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-04-24.  
  **Happened** 2025-10-20, 179 days later: Gemeente Nijmegen, Wmo Hulpmiddelen Regio Rijk van Nijmegen. [ted:689619-2025](https://ted.europa.eu/en/notice/-/detail/689619-2025)
- **Saw** 2025-06-10: De Dienst voor het kadaster en de openbare registers (het Kadaster), Marktconsultatie Geodetische meetapparatuur t.b.v. het Kadaster | CPV 38296000 (TN-530739). [source](https://www.tenderned.nl/aankondigingen/overzicht/381914)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-06-10.  
  **Happened** 2026-03-02, 265 days later: De Dienst voor het kadaster en de openbare registers (het Kadaster), Geodetische meetapparatuur. [ted:143739-2026](https://ted.europa.eu/en/notice/-/detail/143739-2026)
- **Saw** 2025-10-02: Academisch Ziekenhuis Maastricht, Marktconsultatie levering van AED's & Defibrillatoren | CPV 33182000 33182100 (TN-544400). [source](https://www.tenderned.nl/aankondigingen/overzicht/395271)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-02.  
  **Happened** 2025-10-09, 7 days later: Academisch Ziekenhuis Maastricht, Europese aanbesteding Cardio Interventiematerialen Maastricht UMC+. [ted:662793-2025](https://ted.europa.eu/en/notice/-/detail/662793-2025)

Signals with no tender (false alarms): 2021-01-26 Erasmus MC (TN-298338); 2022-06-22 Gemeente Land van Cuijk (TN-366335); 2023-11-21 Vrije Universiteit Amsterdam (TN-439913).
Tenders with no signal (misses): [ted:825022-2026](https://ted.europa.eu/en/notice/-/detail/825022-2026) 2026-11-27; [ted:826737-2026](https://ted.europa.eu/en/notice/-/detail/826737-2026) 2026-11-27; [ted:826915-2026](https://ted.europa.eu/en/notice/-/detail/826915-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
