# DEAD: A construction works tender ends with no winner, and the works are then awarded without a call

**Idea.** A failed works tender leaves the building need; some buyers negotiate directly with a contractor instead of calling again.
**Rule.** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (construction works, CPV 45)

**Verdict: DEAD.** almost never followed by a tender: 2.8% of 6000, interval tops out at 3.2%

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.8%: 167 of 6000 (95% interval 2.4% to 3.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.1% (organisation level; after the signal: 2.8%; n=6000) |
| Baseline 2: matched organisations without the signal | 0% (2780 control organisations) |
| Same organisations, same length of time just before the signal | 0.2% |
| Lift over random days | 45.57 (95% interval 16.22 to 128.01) |
| Lift over matched organisations | 335.00 (95% interval 20.87 to 5376.99) |
| Lead time (signal to tender) | median 87.0 days; middle half 53.5 to 118.0; 90% at least 30 days ahead (n=167) |
| Real tenders in scope | 17432; caught 176 (1.0%); missed 17256 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 1.5% (89) | 0.6% (98 of 17432) | 19.17 |
| balanced | 180 | 6000 | 2.8% (167) | 1.0% (176 of 17432) | 45.57 |
| wide | 365 | 4873 | 3.5% (170) | 1.2% (203 of 17432) | 98.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 2.8%, 95% interval 2.4% to 3.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 45.57 (95% interval 16.22 to 128.01) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 335.00 (95% interval 20.87 to 5376.99) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-22: before 2.9% (123 of 4204), after 2.5% (44 of 1796)

## Leakage
- Signals with any linked tender: 203. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 1.0%.
- Hits inside 7 days: 5 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-08-22: before 2.9% (123 of 4204), after 2.5% (44 of 1796). Holds.

## Organisations
- 3138 organisations in the signals, 3138 found as buyers in the corpus (3138 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-03: Stadt Münster, Result notice, no winner in any lot (other reason): Lüftungstechnik - Erweiterung der Bodelschwinghschule zur 3-Zügigkeit. [source](https://ted.europa.eu/en/notice/-/detail/394213-2024)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-12-30.  
  **Happened** 2024-08-05, 33 days later: Stadt Münster, Lüftungstechnik - Erweiterung der Bodelschwinghschule zur 3-Zügigkeit. [tednc:469024-2024](https://ted.europa.eu/en/notice/-/detail/469024-2024)
- **Saw** 2024-11-22: Hamburgische Immobiliengesellschaft für Polizei- und Feuerwehrgebäude mbH & Co. KG, Result notice, no winner in any lot (no tenders received): Dachdeckungsarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/715373-2024)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-05-21.  
  **Happened** 2025-02-17, 87 days later: Hamburgische Immobiliengesellschaft für Polizei- und Feuerwehrgebäude mbH & Co. KG, Dachdeckungsarbeiten. [tednc:105654-2025](https://ted.europa.eu/en/notice/-/detail/105654-2025)
- **Saw** 2025-08-01: Thüringer Landesamt für Bau und Verkehr, Result notice, no winner in any lot (other reason): Maler-und Tapezierarbeiten 3.BA. [source](https://ted.europa.eu/en/notice/-/detail/504759-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-01-28.  
  **Happened** 2025-09-23, 53 days later: Thüringer Landesamt für Bau und Verkehr, Maler-und Tapezierarbeiten 3.BA. [tednc:621016-2025](https://ted.europa.eu/en/notice/-/detail/621016-2025)
- **Saw** 2026-05-27: Landkreis Oder-Spree - Der Landrat, Result notice, no winner in any lot (all tenders rejected): Neubau Spree-Grundschule mit Sporthalle Fürstenwalde,  Los 1.42 - Heizung. [source](https://ted.europa.eu/en/notice/-/detail/359539-2026)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-11-23.  
  **Happened** 2026-10-15, 141 days later: Landkreis Oder-Spree, Der Landrat, Neubau Spree-Grundschule mit Sporthalle Fürstenwalde, Los 1.42 - Heizung. [tednc:714800-2026](https://ted.europa.eu/en/notice/-/detail/714800-2026)
- **Saw** 2026-05-29: Stadt Essen- Immobilienwirtschaft, Result notice, no winner in any lot (all tenders rejected): Frida-Levy-Gesamtschule, Varnhorstraße 2, 45127 Essen, Interim in Containerbauweise. [source](https://ted.europa.eu/en/notice/-/detail/367307-2026)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-11-25.  
  **Happened** 2026-09-23, 117 days later: Stadt Essen- Immobilienwirtschaft, Frida-Levy-Gesamtschule, Varnhorstraße 2, 45127 Essen, Interim in Containerbauweise. [tednc:653810-2026](https://ted.europa.eu/en/notice/-/detail/653810-2026)

Signals with no tender (false alarms): 2024-01-02 Gulbenes novada pašvaldība; 2024-10-16 Gemeinde Ohlstadt; 2025-07-25 Consejo de Administración de la Sociedad Mercantil Estatal de Gestión Inmobiliaria de Patrimonio, M.P.S.A. (Segipsa).
Tenders with no signal (misses): [tednc:824676-2026](https://ted.europa.eu/en/notice/-/detail/824676-2026) 2026-11-27; [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824873-2026](https://ted.europa.eu/en/notice/-/detail/824873-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
