# PARTIAL: TED next-notice field, buyers in DEU (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.35 (95% interval 1.20 to 1.52) over a baseline of 33%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 965 in the file, 920 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 410 of 920 (95% interval 41% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 45%; n=920) |
| Baseline 2: matched organisations without the signal | 5.3% (1033 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.35 (95% interval 1.20 to 1.52) |
| Lift over matched organisations | 8.36 (95% interval 6.31 to 11.08) |
| Lead time (signal to tender) | median 398.0 days; middle half 280.5 to 674.0; 95% at least 30 days ahead (n=410) |
| Real tenders in scope | 61416; caught 730 (1.2%); missed 60686 |
| Of those in Viran's dataset | 90 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 922 | 35% (319) | 0.8% (509 of 61416) | 1.30 |
| balanced | 90 | 920 | 45% (410) | 1.2% (730 of 61416) | 1.35 |
| wide | 270 | 881 | 55% (482) | 2.0% (1206 of 61416) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 920 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 41% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 1.20 to 1.52) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.36 (95% interval 6.31 to 11.08) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 398.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-08: before 47% (304 of 646), after 39% (106 of 274)

## Leakage
- Signals with any linked tender: 547. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 965.

## Out of time
- cut 2023-05-08: before 47% (304 of 646), after 39% (106 of 274). Holds.

## Organisations
- 434 organisations in the signals, 434 found as buyers in the corpus (389 exact name, 0 by name inside name, 0 by key words, 45 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-06: Wasserverband Eifel-Rur, Grünflächenpflege im Unternehmensbereich Süd, Rahmenvertrag vom 01.01.2022 bis 31.12.2022, mit der Option der 3-mal einjährigen Verlängerung | Estimated timing for further notices: Juni 2022 (Optional Juni 2025) | parsed window 2022-06-01..2022-06-30 (month) (401368-2021). [source](https://ted.europa.eu/en/notice/-/detail/401368-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-13.  
  **Happened** 2022-09-07, 397 days later: Wasserverband Eifel-Rur - Zentrale Vergabe -, WVER UB Ost Grünflächenpflege Los 4: Langerwehe Los 5: Kanal. [ted:487516-2022](https://ted.europa.eu/en/notice/-/detail/487516-2022)
- **Saw** 2021-11-12: Landeshauptstadt München, Baureferat, Stadtgebiet München Nord, Unterhalt, Markierungsarbeiten, Weißmarkierung, Teil B; Vergabe-Nr.: T29c271621 | Estimated timing for further notices: 4. Quartal 2022 | parsed window 2022-10-01..2022-12-31 (quarter) (575845-2021). [source](https://ted.europa.eu/en/notice/-/detail/575845-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-08-19, 280 days later: Landeshauptstadt München, Baureferat, Elektroinstallationsarbeiten, Außenbereich. [ted:451764-2022](https://ted.europa.eu/en/notice/-/detail/451764-2022)
- **Saw** 2022-05-18: Landesbetrieb Straßenbau NRW - Betriebssitz Gelsenkirchen, Kauf von Pkw der Kompaktklasse als Kombi (Pkw Stufe II) | Estimated timing for further notices: Ende 2022 | parsed window 2022-09-01..2022-12-31 (part) (264668-2022). [source](https://ted.europa.eu/en/notice/-/detail/264668-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-01-29.  
  **Happened** 2022-09-13, 118 days later: Landesbetrieb Straßenbau NRW - Betriebssitz Gelsenkirchen, Anmietung von Lkw-Hubarbeitsbühnen und selbstfahrende Arbeitsbühnen für den Landesbetrieb Straßenbau NRW. [ted:497742-2022](https://ted.europa.eu/en/notice/-/detail/497742-2022)
- **Saw** 2022-11-08: Kreis Steinfurt, Energieliefervertrag für Strom für die Haushaltsjahre 2023 und 2024 für die Liegenschaften des Kreises Steinfurt und der Gemeinde Neuenkirchen | Estimated timing for further notices: Herbst 2024 | parsed window 2024-09-01..2024-11-30 (season) (616557-2022). [source](https://ted.europa.eu/en/notice/-/detail/616557-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-01-14.  
  **Happened** 2024-09-12, 674 days later: Kreis Steinfurt, Stromliefervertrag für die Haushaltsjahre 2026 und 2027. [ted:546804-2024](https://ted.europa.eu/en/notice/-/detail/546804-2024)
- **Saw** 2022-11-14: Kreisstadt Unna - Zentrale Vergabestelle, Schulbücher für zwei Schuljahre | Estimated timing for further notices: November 2024 | parsed window 2024-11-01..2024-11-30 (month) (630555-2022). [source](https://ted.europa.eu/en/notice/-/detail/630555-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-11-21, 738 days later: Kreisstadt Unna - Zentrale Vergabestelle, Schulbücher für zwei Schuljahre. [ted:712371-2024](https://ted.europa.eu/en/notice/-/detail/712371-2024)

Signals with no tender (false alarms): 2023-01-25 Die Autobahn GmbH des Bundes, Niederlassung Westfalen AS Bochum (51075-2023); 2023-10-04 Autobahn GmbH des Bundes - NL Westfalen (598674-2023); 2021-11-24 Vergabe und Beschaffungszentrum Dortmund (599596-2021).
Tenders with no signal (misses): [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27; [ted:824769-2026](https://ted.europa.eu/en/notice/-/detail/824769-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
