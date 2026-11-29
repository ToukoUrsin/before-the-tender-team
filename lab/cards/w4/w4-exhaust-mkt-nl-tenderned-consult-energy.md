# PARTIAL: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (energy only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PARTIAL.** fails: enough signals (28 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.15 (95% interval 0.42 to 3.13) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.76 (95% interval 0.55 to 5.65) over a baseline of 11%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 41 in the file, 28 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 6 of 28 (95% interval 10% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 21%; n=28) |
| Baseline 2: matched organisations without the signal | 11% (90 control organisations) |
| Same organisations, same length of time just before the signal | 4.5% |
| Lift over random days | 1.15 (95% interval 0.42 to 3.13) |
| Lift over matched organisations | 1.76 (95% interval 0.55 to 5.65) |
| Lead time (signal to tender) | median 151.5 days; middle half 115.0 to 226.2; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 5878; caught 13 (0.2%); missed 5865 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 33 | 12% (4) | 0.1% (9 of 5878) | 1.07 |
| balanced | 365 | 28 | 21% (6) | 0.2% (13 of 5878) | 1.15 |
| wide | 540 | 26 | 27% (7) | 0.3% (16 of 5878) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 28 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 10% to 40% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.42 to 3.13) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.76 (95% interval 0.55 to 5.65) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-01: before 11% (2 of 18), after 40% (4 of 10)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-01: before 11% (2 of 18), after 40% (4 of 10). Holds.

## Organisations
- 28 organisations in the signals, 28 found as buyers in the corpus (28 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-01: Centraal Orgaan opvang asielzoekers (COA), Marktconsultatie aanbesteding Elektriciteit | CPV 09310000 (TN-449947). [source](https://www.tenderned.nl/aankondigingen/overzicht/324684)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-01-31.  
  **Happened** 2024-05-22, 111 days later: Centraal Orgaan opvang asielzoekers (COA), Duurzame Elektriciteit en Gas. [ted:300309-2024](https://ted.europa.eu/en/notice/-/detail/300309-2024)
- **Saw** 2024-03-12: Gemeente Eindhoven, Marktconsultatie: Meetdiensten, gemeente Eindhoven | CPV 65500000 71314200 71334000 (TN-456541). [source](https://www.tenderned.nl/aankondigingen/overzicht/329004)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-03-12.  
  **Happened** 2024-07-17, 127 days later: Gemeente Eindhoven, Meetdiensten. [ted:430170-2024](https://ted.europa.eu/en/notice/-/detail/430170-2024)
- **Saw** 2024-12-17: Gemeente Eindhoven, Dienstverlening warmtenet Meerhoven te Eindhoven | CPV 65400000 (TN-500013). [source](https://www.tenderned.nl/aankondigingen/overzicht/361508)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-12-17.  
  **Happened** 2025-06-11, 176 days later: Gemeente Eindhoven, Dienstverlening Warmtenet Meerhoven. [ted:374318-2025](https://ted.europa.eu/en/notice/-/detail/374318-2025)
- **Saw** 2025-01-13: Avans Hogeschool te Tilburg, Marktconsultatie Duurzame Energie (elektriciteit + aardgas) | CPV 09000000 (TN-505698). [source](https://www.tenderned.nl/aankondigingen/overzicht/363595)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-01-13.  
  **Happened** 2025-03-03, 49 days later: Avans Hogeschool te Tilburg, Duurzame Elektriciteit en Verduurzaamd Aardgas 2026 - 2029. [ted:138287-2025](https://ted.europa.eu/en/notice/-/detail/138287-2025)
- **Saw** 2025-02-13: Waterschap Drents Overijsselse Delta, Elektriciteitscontract locatie RWZI Kampen inclusief productie-installaties (Zon en Wind) | CPV 09310000 (TN-511530). [source](https://www.tenderned.nl/aankondigingen/overzicht/367655)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-02-13.  
  **Happened** 2025-10-14, 243 days later: Waterschap Drents Overijsselse Delta, Levering en teruglevering van elektriciteit ten behoeve van  Waterschap Drents Overijsselse Delta. [ted:674184-2025](https://ted.europa.eu/en/notice/-/detail/674184-2025)

Signals with no tender (false alarms): 2021-02-02 Gemeente Venlo (TN-299356); 2022-03-03 Gemeente Tilburg (TN-350425); 2023-03-01 Maastricht Aachen Airport Beheer & Infrastructuur B.V. (TN-398906).
Tenders with no signal (misses): [ted:826047-2026](https://ted.europa.eu/en/notice/-/detail/826047-2026) 2026-11-27; [ted:827070-2026](https://ted.europa.eu/en/notice/-/detail/827070-2026) 2026-11-27; [ted:827184-2026](https://ted.europa.eu/en/notice/-/detail/827184-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
