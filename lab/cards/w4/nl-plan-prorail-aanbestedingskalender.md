# PARTIAL: Netherlands: ProRail tender calendar

**Idea.** ProRail publishes every half year a spreadsheet of the tenders it plans to publish, with project number, scope, size class and planned quarter.
**Rule.** If ProRail's tender calendar lists a contract, expect a ProRail call for competition on TenderNed with the same project number (or, failing that, all the scope words) within 365 days of the calendar edition.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** ProRail aanbestedingskalender (spreadsheet on prorail.nl, old editions only in the Wayback Machine)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (9.7%, 95% interval 6.2% to 15% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: the code is not in tenders before the signal (9 of 26 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (23% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2024-04-23: before 13% (12 of 91), after 5.9% (5 of 84))

| | |
|---|---|
| Signals | 175 in the file, 175 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 9.7%: 17 of 175 (95% interval 6.2% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=175) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 9 of 26 codes ever seen in a notice |
| Lead time (signal to tender) | median 88.0 days; middle half 35.0 to 174.0; 76% at least 30 days ahead (n=17) |
| Real tenders in scope | 495; caught 15 (3.0%); missed 480 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 175 | 7.4% (13) | 2.4% (12 of 495) | 1.00 |
| balanced | 365 | 175 | 9.7% (17) | 3.0% (15 of 495) | 1.00 |
| wide | 540 | 91 | 13% (12) | 3.2% (16 of 495) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 175 scoreable signals (need 30)
- FAIL **hit rate**: 9.7%, 95% interval 6.2% to 15% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **the code is not in tenders before the signal**: 9 of 26 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 23% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-23: before 13% (12 of 91), after 5.9% (5 of 84)

## Leakage
- Signals with any linked tender: 26. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 23%.
- Hits inside 7 days: 3 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 26; already in a notice on or before the signal date: 9; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-04-23: before 13% (12 of 91), after 5.9% (5 of 84). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-23: ProRail B.V., CTK TTI Best 2025 | Realisatie Vervangen tunneltechnische installaties spoortunnel Best | Werken | Installaties | € 5.000 - € 10.000 | planned 2024-Q2 | Zeker (PRORAIL-2024-04-23-027). [source](https://web.archive.org/web/20240524064151/https://www.prorail.nl/siteassets/homepage/samenwerken/leveranciers/documenten/aanbestedingskalender-2024-q2-2024-q3---publicatieversie-1.0-d.d.-2024-04-23.xlsx)  
  **Predicted** If ProRail's tender calendar lists a contract, expect a ProRail call for competition on TenderNed with the same project number (or, failing that, all the scope words) within 365 days of the calendar edition. Window closes 2025-04-23.  
  **Happened** 2024-07-20, 88 days later: ProRail B.V., Gebied Zuid-West - Best Spoortunnel: realiseren vervanging TTI-besturing, BMI en OAI 2025 M-004899. [tenderned:343936](https://www.tenderned.nl/aankondigingen/overzicht/343936)
- **Saw** 2024-04-23: ProRail B.V., Den Haag (Stichthage) RWS | Realisatie Den Haag (Stichthage) RWS | Werken | Facilities | € 1.000 - € 5.000 | planned 2024-Q2 | Zeker (PRORAIL-2024-04-23-019). [source](https://web.archive.org/web/20240524064151/https://www.prorail.nl/siteassets/homepage/samenwerken/leveranciers/documenten/aanbestedingskalender-2024-q2-2024-q3---publicatieversie-1.0-d.d.-2024-04-23.xlsx)  
  **Predicted** If ProRail's tender calendar lists a contract, expect a ProRail call for competition on TenderNed with the same project number (or, failing that, all the scope words) within 365 days of the calendar edition. Window closes 2025-04-23.  
  **Happened** 2024-05-28, 35 days later: ProRail B.V., Stations - Den Haag - fietsenstalling Stichthage. [tenderned:337686](https://www.tenderned.nl/aankondigingen/overzicht/337686)
- **Saw** 2024-04-23: ProRail B.V., Dieren, plaatsen geluidschermen | Realisatie Geluidschermen | Werken | Geluidwering | € 500 - € 1.000 | planned 2024-Q2 | Onzeker (PRORAIL-2024-04-23-020). [source](https://web.archive.org/web/20240524064151/https://www.prorail.nl/siteassets/homepage/samenwerken/leveranciers/documenten/aanbestedingskalender-2024-q2-2024-q3---publicatieversie-1.0-d.d.-2024-04-23.xlsx)  
  **Predicted** If ProRail's tender calendar lists a contract, expect a ProRail call for competition on TenderNed with the same project number (or, failing that, all the scope words) within 365 days of the calendar edition. Window closes 2025-04-23.  
  **Happened** 2024-10-14, 174 days later: ProRail B.V., Gebied Oost - Realisatie geluidsschermen Dieren R-504800. [tenderned:353149](https://www.tenderned.nl/aankondigingen/overzicht/353149)
- **Saw** 2024-04-23: ProRail B.V., Herstellen baanlichaam Hlm-Ass 2024 | Realisatie scopedeel 1b Herstellen baanlichaam Hlm-Ass 2024 | Werken | Onderhoud | € 1.000 - € 5.000 | planned 2024-Q2 | Zeker (PRORAIL-2024-04-23-036). [source](https://web.archive.org/web/20240524064151/https://www.prorail.nl/siteassets/homepage/samenwerken/leveranciers/documenten/aanbestedingskalender-2024-q2-2024-q3---publicatieversie-1.0-d.d.-2024-04-23.xlsx)  
  **Predicted** If ProRail's tender calendar lists a contract, expect a ProRail call for competition on TenderNed with the same project number (or, failing that, all the scope words) within 365 days of the calendar edition. Window closes 2025-04-23.  
  **Happened** 2024-04-29, 6 days later: ProRail B.V., Gebied Noord-West - Herstellen baanlichaam Haarlem-Amsterdam Sloterdijk (L-005415) Deel 2. [tenderned:334639](https://www.tenderned.nl/aankondigingen/overzicht/334639)
- **Saw** 2024-04-23: ProRail B.V., Vervangen tunnel technische installaties ZZ | Realisatie TTI werkzaamheden scope 4&5 | Werken | Installaties | € 10.000 - € 20.000 | planned 2024-Q2 | Onzeker (PRORAIL-2024-04-23-022). [source](https://web.archive.org/web/20240524064151/https://www.prorail.nl/siteassets/homepage/samenwerken/leveranciers/documenten/aanbestedingskalender-2024-q2-2024-q3---publicatieversie-1.0-d.d.-2024-04-23.xlsx)  
  **Predicted** If ProRail's tender calendar lists a contract, expect a ProRail call for competition on TenderNed with the same project number (or, failing that, all the scope words) within 365 days of the calendar edition. Window closes 2025-04-23.  
  **Happened** 2025-02-16, 299 days later: ProRail B.V., Gebied Zee-Zevenaar - Vervanging Tunnel Technische Installaties Betuweroute - verlichting en gasdetectie. [tenderned:367859](https://www.tenderned.nl/aankondigingen/overzicht/367859)

Signals with no tender (false alarms): 2024-04-23 ProRail B.V. (PRORAIL-2024-04-23-007); 2024-04-23 ProRail B.V. (PRORAIL-2024-04-23-073); 2025-07-15 ProRail B.V. (PRORAIL-2025-07-15-036).
Tenders with no signal (misses): [tenderned:450373](https://www.tenderned.nl/aankondigingen/overzicht/450373) 2026-11-22; [tenderned:450300](https://www.tenderned.nl/aankondigingen/overzicht/450300) 2026-11-21; [ted:809533-2026](https://ted.europa.eu/en/notice/-/detail/809533-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-20 to 2026-11-22; plus lab/corpus_extra/w4pe-nl-prorail-ted.jsonl (305 tenders). Thresholds: lab/bench.py, top of file.
