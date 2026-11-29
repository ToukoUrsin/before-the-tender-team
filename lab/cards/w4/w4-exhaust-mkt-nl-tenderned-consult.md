# PARTIAL: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.19 (95% interval 1.13 to 1.25) over a baseline of 42%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 5182 in the file, 3755 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 1896 of 3755 (95% interval 49% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 50%; n=3755) |
| Baseline 2: matched organisations without the signal | 29% (333 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 1.19 (95% interval 1.13 to 1.25) |
| Lift over matched organisations | 1.77 (95% interval 1.66 to 1.87) |
| Lead time (signal to tender) | median 107.0 days; middle half 44.8 to 187.0; 81% at least 30 days ahead (n=1896) |
| Real tenders in scope | 39979; caught 5372 (13%); missed 34607 |
| Of those in Viran's dataset | 284 in scope, 76 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4423 | 39% (1729) | 9.2% (3682 of 39979) | 1.21 |
| balanced | 365 | 3755 | 50% (1896) | 13% (5372 of 39979) | 1.19 |
| wide | 540 | 3186 | 55% (1737) | 15% (6091 of 39979) | 1.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3755 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 49% to 52% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.19 (95% interval 1.13 to 1.25) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.77 (95% interval 1.66 to 1.87) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 107.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-06: before 43% (1123 of 2632), after 69% (773 of 1123)

## Leakage
- Signals with any linked tender: 3430. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 119 (6.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-06: before 43% (1123 of 2632), after 69% (773 of 1123). Holds.

## Organisations
- 732 organisations in the signals, 718 found as buyers in the corpus (716 exact name, 2 by name inside name, 0 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-06: Stichting Pantar Amsterdam, LeerManagementSysteem en CliëntVolgSysteem | CPV 72000000 72200000 (TN-397206). [source](https://www.tenderned.nl/aankondigingen/overzicht/287875)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-02-06.  
  **Happened** 2023-11-07, 274 days later: Stichting Pantar Amsterdam, eHRM- en Payrollsysteem inclusief payroll dienstverlening. [ted:676300-2023](https://ted.europa.eu/en/notice/-/detail/676300-2023)
- **Saw** 2023-04-05: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31152620: Project GROCO5 | CPV 45000000 (TN-404896). [source](https://www.tenderned.nl/aankondigingen/overzicht/293790)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2024-04-04.  
  **Happened** 2023-10-09, 187 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31189019: Realisatie Geluidsschermen V&R A10 Noord. [ted:608846-2023](https://ted.europa.eu/en/notice/-/detail/608846-2023)
- **Saw** 2024-10-25: ProRail B.V., Marktconsultatie - Leveren en beheersen GRS Laagfrequent Spoorstroomlopen componenten | CPV 71311230 34632200 (TN-493347). [source](https://www.tenderned.nl/aankondigingen/overzicht/354829)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-10-25.  
  **Happened** 2024-11-07, 13 days later: ProRail B.V., Landelijk - Telecom en tekeningen SAP. [ted:677333-2024](https://ted.europa.eu/en/notice/-/detail/677333-2024)
- **Saw** 2025-06-04: Provincie Noord-Holland, Marktconsultatie Bedrijfsvoeringssysteem voor Inkoop en Financiën | CPV 72260000 72261000 72263000 (TN-529008). [source](https://www.tenderned.nl/aankondigingen/overzicht/381489)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-06-04.  
  **Happened** 2025-09-19, 107 days later: Provincie Noord-Holland, SaaS-oplossing voor capaciteitsplanning (“Monitor Plancapaciteit”). [ted:613104-2025](https://ted.europa.eu/en/notice/-/detail/613104-2025)
- **Saw** 2025-11-05: Ministerie van Volksgezondheid, Welzijn en Sport, Marktconsultatie Adaptief Zaakmanagementsysteem | CPV 48000000 (TN-554451). [source](https://www.tenderned.nl/aankondigingen/overzicht/400005)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-11-05.  
  **Happened** 2025-12-19, 44 days later: Ministerie van Volksgezondheid, Welzijn en Sport, Customer Service Platform CIBG. [ted:847034-2025](https://ted.europa.eu/en/notice/-/detail/847034-2025)

Signals with no tender (false alarms): 2021-01-07 Fontys Hogescholen (TN-295893); 2022-06-11 Belastingdienst, IUC Belastingdienst (TN-364731); 2024-02-13 Gemeente Amstelveen (TN-448822).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824699-2026](https://ted.europa.eu/en/notice/-/detail/824699-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
