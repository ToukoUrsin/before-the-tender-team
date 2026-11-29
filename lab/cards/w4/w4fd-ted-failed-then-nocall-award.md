# DEAD: A tender ends with no winner, and the buyer then buys the same thing without a call

**Idea.** After a failed tender the law lets the buyer negotiate directly with a supplier of its choice; the award notice without a call is where that shows.
**Rule.** If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call

**Verdict: DEAD.** almost never followed by a tender: 2.8% of 6000, interval tops out at 3.2%

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.8%: 166 of 6000 (95% interval 2.4% to 3.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.2% (organisation level; after the signal: 2.8%; n=6000) |
| Baseline 2: matched organisations without the signal | 0% (3135 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 13.75 (95% interval 7.68 to 24.61) |
| Lift over matched organisations | 237.86 (95% interval 22.75 to 2487.32) |
| Lead time (signal to tender) | median 69.0 days; middle half 38.0 to 109.8; 81% at least 30 days ahead (n=166) |
| Real tenders in scope | 33768; caught 229 (0.7%); missed 33539 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 1.8% (106) | 0.5% (154 of 33768) | 12.80 |
| balanced | 180 | 6000 | 2.8% (166) | 0.7% (229 of 33768) | 13.75 |
| wide | 365 | 4687 | 3.2% (148) | 0.9% (286 of 33768) | 10.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 2.8%, 95% interval 2.4% to 3.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.75 (95% interval 7.68 to 24.61) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 237.86 (95% interval 22.75 to 2487.32) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-24: before 2.8% (118 of 4206), after 2.7% (48 of 1794)

## Leakage
- Signals with any linked tender: 198. Tender on or before the signal (and none after): 0. Same procedure as the signal: 3. Share not ahead: 1.0%.
- Hits inside 7 days: 9 (5.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-09-24: before 2.8% (118 of 4206), after 2.7% (48 of 1794). Holds.

## Organisations
- 4106 organisations in the signals, 4106 found as buyers in the corpus (4106 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-30: Brněnské komunikace a.s., Result notice, no winner in any lot (no tenders received): Běžný servis nákladních vozidel Scania. [source](https://ted.europa.eu/en/notice/-/detail/319263-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-11-26.  
  **Happened** 2024-08-06, 68 days later: Brněnské komunikace a.s., Běžný servis nákladních vozidel Scania. [tednc:471923-2024](https://ted.europa.eu/en/notice/-/detail/471923-2024)
- **Saw** 2025-04-15: Universitätsklinikum Düsseldorf, Result notice, no winner in any lot (no tenders received): Beschaffung und Einführung eines Single Sign On Systems ("SSO"). [source](https://ted.europa.eu/en/notice/-/detail/246394-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-10-12.  
  **Happened** 2025-09-04, 142 days later: Universitätsklinikum Düsseldorf, Beschaffung und Einführung eines Single Sign On Systems ("SSO"). [tednc:576661-2025](https://ted.europa.eu/en/notice/-/detail/576661-2025)
- **Saw** 2025-07-18: Instytut Hodowli i Aklimatyzacji Roślin - Państwowy Instytut Badawczy, Result notice, no winner in any lot (all tenders rejected): Dostawa urządzenia do fenotypowania plonu bulw do IHAR-PIB, Oddział w Młochowie. [source](https://ted.europa.eu/en/notice/-/detail/471838-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-01-14.  
  **Happened** 2025-08-25, 38 days later: Instytut Hodowli i Aklimatyzacji Roślin - Państwowy Instytut Badawczy, Dostawa urządzenia do fenotypowania plonu bulw do IHAR-PIB, Oddział w Młochowie. [tednc:553032-2025](https://ted.europa.eu/en/notice/-/detail/553032-2025)
- **Saw** 2025-08-01: Handwerkskammer Ostmecklenburg-Vorpommern, Result notice, no winner in any lot (all tenders rejected): Bauvorhaben Umstrukturierung, Modernisierung im Bestand und Teilneubau des Bildungszentrums Rostock/ Los 458 - Farbspritzkabine. [source](https://ted.europa.eu/en/notice/-/detail/503596-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-01-28.  
  **Happened** 2025-11-18, 109 days later: Handwerkskammer Ostmecklenburg-Vorpommern, Bauvorhaben Umstrukturierung, Modernisierung im Bestand und Teilneubau des Bildungszentrums Rostock/ Los 458 - Farbspritzkabine - Verhandlungsverfahren II. [tednc:765243-2025](https://ted.europa.eu/en/notice/-/detail/765243-2025)
- **Saw** 2025-09-05: Gemeinde Teuschenthal, Result notice, no winner in any lot (all tenders rejected): Neubau Kita Angersdorf - Los 7 Außenfenster und Türen. [source](https://ted.europa.eu/en/notice/-/detail/579783-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-03-04.  
  **Happened** 2025-09-25, 20 days later: Gemeinde Teuschenthal, Neubau Kita Angersdorf - Los 7 Außenfenster und Türen (Verhandlungsverfahren ohne Teilnahmewettbewerb). [tednc:626206-2025](https://ted.europa.eu/en/notice/-/detail/626206-2025)

Signals with no tender (false alarms): 2024-01-02 Alcaldía del Ayuntamiento de Azuqueca de Henares; 2024-11-15 Uniwersyteckie Centrum Kliniczne; 2025-08-27 Bundesamt für Bauwesen und Raumordnung, in Vertretung der Stiftung Preußischer Kulturbesitz.
Tenders with no signal (misses): [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824779-2026](https://ted.europa.eu/en/notice/-/detail/824779-2026) 2026-11-27; [tednc:824858-2026](https://ted.europa.eu/en/notice/-/detail/824858-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
