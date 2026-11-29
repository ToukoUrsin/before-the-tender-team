# PARTIAL: The buyer publishes a change notice saying it intends to cancel a running tender

**Idea.** A change notice with the reason 'intention to cancel' comes about two weeks before the formal result notice, and the same purchase comes back as a new call.
**Rule.** If a buyer publishes a change notice with the reason 'intention to cancel' on a running call, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED change notices (eForms) on a running call with change reason 'cancellation intention'

**Verdict: PARTIAL.** fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 19.5 days (need 30))

| | |
|---|---|
| Signals | 1103 in the file, 1103 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 406 of 1103 (95% interval 34% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 37%; n=1103) |
| Baseline 2: matched organisations without the signal | 0.3% (1770 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 7.10 (95% interval 5.45 to 9.25) |
| Lift over matched organisations | 104.23 (95% interval 38.59 to 281.56) |
| Lead time (signal to tender) | median 19.5 days; middle half 7.0 to 46.8; 36% at least 30 days ahead (n=406) |
| Real tenders in scope | 63946; caught 863 (1.4%); missed 63083 |
| Of those in Viran's dataset | 694 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1103 | 33% (361) | 1.0% (639 of 63946) | 8.42 |
| balanced | 180 | 1103 | 37% (406) | 1.4% (863 of 63946) | 7.10 |
| wide | 365 | 745 | 41% (307) | 1.8% (1166 of 63946) | 5.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1103 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 34% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.10 (95% interval 5.45 to 9.25) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 104.23 (95% interval 38.59 to 281.56) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 19.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-10: before 37% (283 of 772), after 37% (123 of 331)

## Leakage
- Signals with any linked tender: 519. Tender on or before the signal (and none after): 0. Same procedure as the signal: 87. Share not ahead: 12%.
- Hits inside 7 days: 90 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1103.

## Out of time
- cut 2025-12-10: before 37% (283 of 772), after 37% (123 of 331). Holds.

## Organisations
- 623 organisations in the signals, 623 found as buyers in the corpus (623 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-07: ΔΗΜΟΤΙΚΗ ΕΠΙΧΕΙΡΗΣΗ ΥΔΡΕΥΣΗΣ ΑΠΟΧΕΤΕΥΣΗΣ ΚΟΖΑΝΗΣ, Change notice: the buyer intends to cancel the procedure: ΑΓΩΓΟΙ ΜΕΤΑΦΟΡΑΣ & ΔΙΑΣΥΝΔΕΣΗΣ ΤΗΣ ΕΓΚΑΤΑΣΤΑΣΗΣ ΤΗΛΕΘΕΡΜΑΝΣΗΣ ΚΟΖΑΝΗΣ ΜΕ ΤΟ ΕΝΙΑΙΟ ΔΙΑΣΥΝΔΕΜΕΝΟ ΔΙΚΤΥΟ ΤΗΛΕΘΕΡΜΑΝΣΕΩΝ ΔΥΤΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ - Αριθμός αναφοράς : ΤΘ. [source](https://ted.europa.eu/en/notice/-/detail/141412-2024)  
  **Predicted** If a buyer publishes a change notice with the reason 'intention to cancel' on a running call, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-09-03.  
  **Happened** 2024-04-22, 46 days later: ΔΗΜΟΤΙΚΗ ΕΠΙΧΕΙΡΗΣΗ ΥΔΡΕΥΣΗΣ ΑΠΟΧΕΤΕΥΣΗΣ ΚΟΖΑΝΗΣ, ΑΓΩΓΟΙ ΜΕΤΑΦΟΡΑΣ & ΔΙΑΣΥΝΔΕΣΗΣ ΤΗΣ ΕΓΚΑΤΑΣΤΑΣΗΣ ΤΗΛΕΘΕΡΜΑΝΣΗΣ ΚΟΖΑΝΗΣ ΜΕ ΤΟ ΕΝΙΑΙΟ ΔΙΑΣΥΝΔΕΜΕΝΟ ΔΙΚΤΥΟ ΤΗΛΕΘΕΡΜΑΝΣΕΩΝ ΔΥΤΙΚΗΣ ΜΑΚΕΔΟΝΙΑΣ - Αριθμός αναφοράς : ΤΘ 0464/2023. [ted:236585-2024](https://ted.europa.eu/en/notice/-/detail/236585-2024)
- **Saw** 2024-10-31: Energie Steiermark Business GmbH, Change notice: the buyer intends to cancel the procedure: Energy Trading Risk Management (ETRM) System. [source](https://ted.europa.eu/en/notice/-/detail/665548-2024)  
  **Predicted** If a buyer publishes a change notice with the reason 'intention to cancel' on a running call, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-04-29.  
  **Happened** 2025-02-03, 95 days later: Energie Steiermark Business GmbH, Energie Steiermark - Energy Trading Risk Management System (ETRM-System). [ted:73741-2025](https://ted.europa.eu/en/notice/-/detail/73741-2025)
- **Saw** 2026-01-26: Tailte Éireann, Change notice: the buyer intends to cancel the procedure: Consultancy Services to Support ISO 9001:2015 Certification. [source](https://ted.europa.eu/en/notice/-/detail/55146-2026)  
  **Predicted** If a buyer publishes a change notice with the reason 'intention to cancel' on a running call, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-07-25.  
  **Happened** 2026-02-02, 7 days later: Tailte Éireann, Consultancy Services to Support ISO 9001:2015 Certification for Tailte Éireann. [ted:72089-2026](https://ted.europa.eu/en/notice/-/detail/72089-2026)
- **Saw** 2026-03-18: Agència de l'Habitatge de Catalunya, Change notice: the buyer intends to cancel the procedure: Servicio de protección y estabilidad residencial (SPER), que tiene por objetivo ofrecer una intervención integral dirigida a personas y unidades de convivencia . [source](https://ted.europa.eu/en/notice/-/detail/188293-2026)  
  **Predicted** If a buyer publishes a change notice with the reason 'intention to cancel' on a running call, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-09-14.  
  **Happened** 2026-03-20, 2 days later: Agència de l'Habitatge de Catalunya, Servicio de protección y estabilidad residencial (SPER), que tiene por objetivo ofrecer una intervención integral dirigida a personas y unidades de convivencia en situación de riesgo de pérdida de su vivienda habitual o que ya han perdido la vivienda. [ted:195508-2026](https://ted.europa.eu/en/notice/-/detail/195508-2026)
- **Saw** 2026-05-07: Presidency of Migration Management, Change notice: the buyer intends to cancel the procedure: Supplies of Stationery, toys and musical instruments for removal centres. [source](https://ted.europa.eu/en/notice/-/detail/314436-2026)  
  **Predicted** If a buyer publishes a change notice with the reason 'intention to cancel' on a running call, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-11-03.  
  **Happened** 2026-05-26, 19 days later: Presidency of Migration Management, Supply of Stationery, Toys and Musical Instruments for Removal Centers (relaunch). [ted:357454-2026](https://ted.europa.eu/en/notice/-/detail/357454-2026)

Signals with no tender (false alarms): 2024-01-02 Nadleśnictwo Wipsowo; 2025-05-21 Donegal County Council_1193; 2025-11-24 ΔΗΜΟΣ ΔΡΑΜΑΣ.
Tenders with no signal (misses): [ted:824564-2026](https://ted.europa.eu/en/notice/-/detail/824564-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
