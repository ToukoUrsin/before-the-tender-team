# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in DEU

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.47 (95% interval 1.31 to 1.66) over a baseline of 30%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1389 in the file, 958 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 427 of 958 (95% interval 41% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 45%; n=958) |
| Baseline 2: matched organisations without the signal | 6.0% (1073 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.47 (95% interval 1.31 to 1.66) |
| Lift over matched organisations | 7.31 (95% interval 5.65 to 9.46) |
| Lead time (signal to tender) | median 720.0 days; middle half 340.0 to 1215.0; 96% at least 30 days ahead (n=427) |
| Real tenders in scope | 58827; caught 941 (1.6%); missed 57886 |
| Of those in Viran's dataset | 106 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 996 | 34% (343) | 1.1% (675 of 58827) | 1.42 |
| balanced | 90 | 958 | 45% (427) | 1.6% (941 of 58827) | 1.47 |
| wide | 270 | 808 | 55% (448) | 2.4% (1388 of 58827) | 1.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 958 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 41% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 1.31 to 1.66) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.31 (95% interval 5.65 to 9.46) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 720.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-21: before 44% (294 of 670), after 46% (133 of 288)

## Leakage
- Signals with any linked tender: 588. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1389.

## Out of time
- cut 2022-10-21: before 44% (294 of 670), after 46% (133 of 288). Holds.

## Organisations
- 519 organisations in the signals, 519 found as buyers in the corpus (465 exact name, 0 by name inside name, 0 by key words, 54 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-06: Abfallwirtschaftsverband Chemnitz, Stromlieferung für Restabfallbehandlungsanlage in den Jahren 2022-2023 | Estimated timing for further notices: 07/2023. | parsed window 2023-07-01..2023-07-31 (month) (338804-2021). [source](https://ted.europa.eu/en/notice/-/detail/338804-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-10-14.  
  **Happened** 2023-06-26, 720 days later: Abfallwirtschaftsverband Chemnitz, Stromlieferung RABA 2024-2025. [ted:381188-2023](https://ted.europa.eu/en/notice/-/detail/381188-2023)
- **Saw** 2022-06-03: Vergabe und Beschaffungszentrum Dortmund, Rahmenvertrag nicht brennbare Flurmöbel | Estimated timing for further notices: II. Quartal 2026 | parsed window 2026-04-01..2026-06-30 (quarter) (296789-2022). [source](https://ted.europa.eu/en/notice/-/detail/296789-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-06-03, 1461 days later: Vergabe und Beschaffungszentrum Dortmund, Rahmenvertrag Bürodrehstühle und Besucherstühle. [ted:378315-2026](https://ted.europa.eu/en/notice/-/detail/378315-2026)
- **Saw** 2023-02-17: Berliner Wasserbetriebe, SAP-Unterstützungsleistungen | Estimated timing for further notices: 3. Quartal 2026 | parsed window 2026-07-01..2026-09-30 (quarter) (102212-2023). [source](https://ted.europa.eu/en/notice/-/detail/102212-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-13.  
  **Happened** 2026-06-15, 1214 days later: Berliner Wasserbetriebe, S4 HANA. [ted:409419-2026](https://ted.europa.eu/en/notice/-/detail/409419-2026)
- **Saw** 2023-03-10: Berliner Feuerwehr, 1 Tanklöschfahrzeug TLF 4000 | Estimated timing for further notices: 1. Quartal 2024 | parsed window 2024-01-01..2024-03-31 (quarter) (147635-2023). [source](https://ted.europa.eu/en/notice/-/detail/147635-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-15.  
  **Happened** 2024-02-13, 340 days later: Berliner Feuerwehr, 2 Notarzteinsatzfahrzeug. [ted:91002-2024](https://ted.europa.eu/en/notice/-/detail/91002-2024)
- **Saw** 2023-04-28: Bürgerspitalstiftung Straubing, Rahmenvereinbarung zur Lieferung von Grundnahrungsmitteln | Estimated timing for further notices: ca. September - Oktober 2023 | parsed window 2023-10-01..2023-10-31 (month) (256104-2023). [source](https://ted.europa.eu/en/notice/-/detail/256104-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-10-13, 168 days later: Bürgerspitalstiftung Straubing, Rahmenvereinbarung zur Lieferung von Grundnahrungsmitteln und Getränken. [ted:617595-2023](https://ted.europa.eu/en/notice/-/detail/617595-2023)

Signals with no tender (false alarms): 2023-01-20 Technisches Finanzamt Berlin (41176-2023); 2021-03-26 Postbeamtenkrankenkasse (150752-2021); 2022-01-26 Freistaat Thüringen, endvertreten durch die Präsidentin des Thüringer Oberlandesgerichts (42973-2022).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
