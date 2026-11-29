# PROVEN: TED next-notice field (day, month or quarter stated), buyers in DEU (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1370 in the file, 943 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 154 of 943 (95% interval 14% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.2% (organisation level; after the signal: 16%; n=943) |
| Baseline 2: matched organisations without the signal | 0.0% (1066 control organisations) |
| Same organisations, same length of time just before the signal | 9.9% |
| Lift over random days | 2.26 (95% interval 1.72 to 2.96) |
| Lift over matched organisations | 220.71 (95% interval 21.13 to 2305.57) |
| Lead time (signal to tender) | median 689.5 days; middle half 337.0 to 1149.5; 95% at least 30 days ahead (n=154) |
| Real tenders in scope | 58434; caught 200 (0.3%); missed 58234 |
| Of those in Viran's dataset | 105 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 980 | 12% (117) | 0.2% (145 of 58434) | 2.39 |
| balanced | 90 | 943 | 16% (154) | 0.3% (200 of 58434) | 2.26 |
| wide | 270 | 797 | 23% (180) | 0.4% (265 of 58434) | 1.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 943 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 14% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.26 (95% interval 1.72 to 2.96) over a baseline of 7.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 220.71 (95% interval 21.13 to 2305.57) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 689.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-21: before 16% (105 of 660), after 17% (49 of 283)

## Leakage
- Signals with any linked tender: 239. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1370.

## Out of time
- cut 2022-10-21: before 16% (105 of 660), after 17% (49 of 283). Holds.

## Organisations
- 511 organisations in the signals, 511 found as buyers in the corpus (457 exact name, 0 by name inside name, 0 by key words, 54 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-26: Stadt Korschenbroich – Der Bürgermeister, Lieferung von Erdgas für öffentliche Einrichtungen der Stadt Korschenbroich 2022-2024 | Estimated timing for further notices: Juli 2024 | parsed window 2024-07-01..2024-07-31 (month) (377354-2021). [source](https://ted.europa.eu/en/notice/-/detail/377354-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-10-14.  
  **Happened** 2024-09-13, 1145 days later: Stadt Korschenbroich, K ST 24026 Lieferantenrahmenvertrag zur Lieferung von Erdgas für öffentliche Einrichtungen der Stadt Korschenbroich. [ted:551670-2024](https://ted.europa.eu/en/notice/-/detail/551670-2024)
- **Saw** 2022-03-01: AOK Rheinland/Hamburg - Die Gesundheitskasse, Hygiene- und Reinigungsartikel, Hygienepapiere | Estimated timing for further notices: Dezember 2025 | parsed window 2025-12-01..2025-12-31 (month) (108535-2022). [source](https://ted.europa.eu/en/notice/-/detail/108535-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-03-16.  
  **Happened** 2026-02-25, 1457 days later: AOK Rheinland/Hamburg - Die Gesundheitskasse, Kauf und Lieferung  von Hygiene- und Reinigungsprodukten" für die AOK Rheinland/Hamburg - Die Gesundheitskasse. [ted:133916-2026](https://ted.europa.eu/en/notice/-/detail/133916-2026)
- **Saw** 2022-05-27: Vermessungs- und Katasteramt, Lieferung von Recyclingkopierpapier für die Gesamtverwaltung, Hausdruckerei und Schulen der Stadt Hamm | Estimated timing for further notices: August 2022 | parsed window 2022-08-01..2022-08-31 (month) (282731-2022). [source](https://ted.europa.eu/en/notice/-/detail/282731-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2022-11-14.  
  **Happened** 2022-07-15, 49 days later: Vermessungs- und Katasteramt, Lieferung von Recyclingkopierpapier für die Gesamtverwaltung, Hausdruckerei und Schulen der Stadt Hamm. [ted:383028-2022](https://ted.europa.eu/en/notice/-/detail/383028-2022)
- **Saw** 2023-08-14: Dataport AöR, Betonfertigteile | Estimated timing for further notices: August 2025 | parsed window 2025-08-01..2025-08-31 (month) (495476-2023). [source](https://ted.europa.eu/en/notice/-/detail/495476-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-11-14.  
  **Happened** 2025-06-24, 680 days later: Dataport AöR, Betonfertigteile. [ted:402922-2025](https://ted.europa.eu/en/notice/-/detail/402922-2025)
- **Saw** 2023-09-20: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Sachkundeprüfung elektrischer Anlagen der Stadt Münster 2024 - 4 Lose | Estimated timing for further notices: September 2024 | parsed window 2024-09-01..2024-09-30 (month) (566250-2023). [source](https://ted.europa.eu/en/notice/-/detail/566250-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-08-21, 336 days later: Stadt Münster, Sachkundeprüfung elektrischer Anlagen an 112 Standorten - 4 Lose. [ted:501967-2024](https://ted.europa.eu/en/notice/-/detail/501967-2024)

Signals with no tender (false alarms): 2023-01-09 GELSENDIENSTE (13327-2023); 2021-04-06 Vergabe und Beschaffungszentrum Dortmund (171741-2021); 2022-01-21 Verwaltungs-Berufsgenossenschaft (VBG) - Hauptverwaltung Hamburg (34093-2022).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
