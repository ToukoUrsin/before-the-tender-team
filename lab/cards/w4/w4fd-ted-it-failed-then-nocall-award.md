# DEAD: An IT tender ends with no winner, and the buyer then buys without a call

**Idea.** After a failed IT tender some buyers go straight to one vendor.
**Rule.** If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (IT: CPV 48, 72, 302)

**Verdict: DEAD.** almost never followed by a tender: 2.9% of 6000, interval tops out at 3.3%

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.9%: 171 of 6000 (95% interval 2.5% to 3.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.1% (organisation level; after the signal: 2.9%; n=6000) |
| Baseline 2: matched organisations without the signal | 0% (2831 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 25.46 (95% interval 11.80 to 54.92) |
| Lift over matched organisations | 343.00 (95% interval 21.37 to 5504.89) |
| Lead time (signal to tender) | median 54.0 days; middle half 23.0 to 87.5; 66% at least 30 days ahead (n=171) |
| Real tenders in scope | 28982; caught 217 (0.8%); missed 28765 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 2.1% (129) | 0.6% (166 of 28982) | 25.21 |
| balanced | 180 | 6000 | 2.9% (171) | 0.8% (217 of 28982) | 25.46 |
| wide | 365 | 4495 | 3.1% (140) | 0.8% (240 of 28982) | 14.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 2.9%, 95% interval 2.5% to 3.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 25.46 (95% interval 11.80 to 54.92) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 343.00 (95% interval 21.37 to 5504.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-22: before 2.7% (113 of 4205), after 3.2% (58 of 1795)

## Leakage
- Signals with any linked tender: 201. Tender on or before the signal (and none after): 0. Same procedure as the signal: 3. Share not ahead: 1.0%.
- Hits inside 7 days: 9 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-10-22: before 2.7% (113 of 4205), after 3.2% (58 of 1795). Holds.

## Organisations
- 3269 organisations in the signals, 3269 found as buyers in the corpus (3269 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-25: Miasto Stołeczne Warszawa, Result notice, no winner in any lot (no tenders received): Przedłużenie wsparcia i zakup licencji ManageEngine. [source](https://ted.europa.eu/en/notice/-/detail/576134-2024)  
  **Predicted** If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-03-24.  
  **Happened** 2024-10-18, 23 days later: Miasto Stołeczne Warszawa, Przedłużenie wsparcia i zakup licencji ManageEngine. [tednc:632605-2024](https://ted.europa.eu/en/notice/-/detail/632605-2024)
- **Saw** 2025-01-15: Navarra Impulsa Cultura, Deporte y Ocio, S.L., Result notice, no winner in any lot (all tenders rejected): Suministro, instalación, configuración y puesta en marcha de un sistema integral para la gestión, emisión y venta de entradas y CRM.. [source](https://ted.europa.eu/en/notice/-/detail/27254-2025)  
  **Predicted** If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-07-14.  
  **Happened** 2025-04-11, 86 days later: Navarra Impulsa Cultura, Deporte y Ocio, S.L., Suministro, instalación, configuración y puesta en marcha de un sistema integral para la gestión, emisión y venta de entradas y CRM.. [tednc:235388-2025](https://ted.europa.eu/en/notice/-/detail/235388-2025)
- **Saw** 2025-03-21: Kraftfahrt-Bundesamt, Result notice, no winner in any lot (all tenders rejected): Vertragsverlängerung Jira und Confluence. [source](https://ted.europa.eu/en/notice/-/detail/183587-2025)  
  **Predicted** If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-09-17.  
  **Happened** 2025-05-14, 54 days later: Kraftfahrt-Bundesamt, Vertragsverlängerung Jira und Confluence. [tednc:310051-2025](https://ted.europa.eu/en/notice/-/detail/310051-2025)
- **Saw** 2025-10-28: AB Via Lietuva, Result notice, no winner in any lot (all tenders rejected): Atstuminės kelių rinkliavos sistemos, paremtos GNSS ar lygiaverte technologija, nuomos pirkimas. [source](https://ted.europa.eu/en/notice/-/detail/710590-2025)  
  **Predicted** If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-04-26.  
  **Happened** 2026-03-10, 133 days later: AB Via Lietuva, Atstuminės kelių rinkliavos sistemos, paremtos GNSS ar lygiaverte technologija, nuomos pirkimas.. [tednc:164979-2026](https://ted.europa.eu/en/notice/-/detail/164979-2026)
- **Saw** 2026-04-29: SIEĆ BADAWCZA ŁUKASIEWICZ - INSTYTUT MIKROELEKTRONIKI I FOTONIKI, Result notice, no winner in any lot (no tenders received): Dostawa kompletu narzędzi projektowych ASIC EDA-CAD Cadence Design Systems. [source](https://ted.europa.eu/en/notice/-/detail/292208-2026)  
  **Predicted** If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-10-26.  
  **Happened** 2026-05-11, 12 days later: Sieć Badawcza Łukasiewicz - Instytut Mikroelektroniki i Fotoniki, Dostawa kompletu narzędzi projektowych ASIC EDA-CAD Cadence Design Systems lub równoważnych i kompatybilnych z nimi.. [tednc:319958-2026](https://ted.europa.eu/en/notice/-/detail/319958-2026)

Signals with no tender (false alarms): 2024-01-02 Universitätsmedizin der Johannes Gutenberg-Universität Mainz; 2024-11-28 Česká národní banka; 2025-09-26 Τμήμα Υπηρεσιών Πληροφορικής.
Tenders with no signal (misses): [tednc:824653-2026](https://ted.europa.eu/en/notice/-/detail/824653-2026) 2026-11-27; [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824779-2026](https://ted.europa.eu/en/notice/-/detail/824779-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
