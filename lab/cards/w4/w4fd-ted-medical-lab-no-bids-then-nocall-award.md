# PARTIAL: Nobody bid on a medical or laboratory tender, and the buyer then buys without a call

**Idea.** A hospital or laboratory that got no bids still needs the goods; it may buy directly on the same terms.
**Rule.** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (reason: no tenders received; medical CPV 33, laboratory CPV 38)

**Verdict: PARTIAL.** fails: hit rate (4.5%, 95% interval 3.8% to 5.3% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2656 in the file, 2656 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.5%: 119 of 2656 (95% interval 3.8% to 5.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 4.5%; n=2656) |
| Baseline 2: matched organisations without the signal | 0% (1461 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 8.52 (95% interval 4.91 to 14.77) |
| Lift over matched organisations | 239.00 (95% interval 14.87 to 3841.41) |
| Lead time (signal to tender) | median 36.0 days; middle half 19.0 to 85.5; 57% at least 30 days ahead (n=119) |
| Real tenders in scope | 11382; caught 166 (1.5%); missed 11216 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2656 | 3.4% (91) | 1.1% (121 of 11382) | 9.92 |
| balanced | 180 | 2656 | 4.5% (119) | 1.5% (166 of 11382) | 8.52 |
| wide | 365 | 2063 | 4.9% (101) | 1.6% (180 of 11382) | 6.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2656 scoreable signals (need 30)
- FAIL **hit rate**: 4.5%, 95% interval 3.8% to 5.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.52 (95% interval 4.91 to 14.77) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 239.00 (95% interval 14.87 to 3841.41) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-30: before 4.8% (89 of 1861), after 3.8% (30 of 795)

## Leakage
- Signals with any linked tender: 142. Tender on or before the signal (and none after): 0. Same procedure as the signal: 10. Share not ahead: 4.9%.
- Hits inside 7 days: 13 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2656.

## Out of time
- cut 2025-09-30: before 4.8% (89 of 1861), after 3.8% (30 of 795). Holds.

## Organisations
- 848 organisations in the signals, 848 found as buyers in the corpus (848 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-17: Uniwersytecki Szpital Dziecięcy w Lublinie, Result notice, no winner in any lot (no tenders received): Dostawy leków. [source](https://ted.europa.eu/en/notice/-/detail/228060-2024)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-10-14.  
  **Happened** 2024-05-06, 19 days later: Uniwersytecki Szpital Dziecięcy w Lublinie, Dostawy leków. [tednc:266008-2024](https://ted.europa.eu/en/notice/-/detail/266008-2024)
- **Saw** 2025-04-11: Centrum Zaawansowanych Materiałów i Technologii CEZAMAT Politechniki Warszawskiej, Result notice, no winner in any lot (no tenders received): Dostawa  urządzenia do nanoszenia kulek lutowniczych metodą solder jetting. [source](https://ted.europa.eu/en/notice/-/detail/237916-2025)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-10-08.  
  **Happened** 2025-08-12, 123 days later: Centrum Zaawansowanych Materiałów i Technologii CEZAMAT Politechniki Warszawskiej, Dostawa urządzenia do nanoszenia kulek lutowniczych metodą solder jetting. [tednc:528414-2025](https://ted.europa.eu/en/notice/-/detail/528414-2025)
- **Saw** 2025-05-22: SZPITAL UNIWERSYTECKI W KRAKOWIE, Result notice, no winner in any lot (no tenders received): Dostawa materiałów hemodynamicznych do diagnostycznych i terapeutycznych zabiegów kardiologii inwazyjnej. [source](https://ted.europa.eu/en/notice/-/detail/331256-2025)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-11-18.  
  **Happened** 2025-06-27, 36 days later: Szpital Uniwersytecki w Krakowie, DFP.271.124.2025.LS - Dostawa materiałów hemodynamicznych do diagnostycznych i terapeutycznych zabiegów kardiologii inwazyjnej. [tednc:415682-2025](https://ted.europa.eu/en/notice/-/detail/415682-2025)
- **Saw** 2025-06-25: Wojskowe Centrum Krwiodawstwa i Krwiolecznictwa Samodzielny Publiczny Zakład Opieki Zdrowotnej, Result notice, no winner in any lot (no tenders received): Dostawa zestawów do pobierania osocza kompatybilnych z posiadanym separatorem MCS+.. [source](https://ted.europa.eu/en/notice/-/detail/405368-2025)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-12-22.  
  **Happened** 2025-06-30, 5 days later: Wojskowe Centrum Krwiodawstwa i Krwiolecznictwa Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa zestawów do pobierania osocza kompatybilnych z posiadanym separatorem MCS+.. [tednc:419328-2025](https://ted.europa.eu/en/notice/-/detail/419328-2025)
- **Saw** 2026-03-18: Uniwersytet Opolski, Result notice, no winner in any lot (no tenders received): Zakup i dostawa suszarki/dehydratora na potrzeby Wydziału Chemii i Farmacji Uniwersytetu Opolskiego. [source](https://ted.europa.eu/en/notice/-/detail/188809-2026)  
  **Predicted** If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-09-14.  
  **Happened** 2026-06-11, 85 days later: Uniwersytet Opolski, Zakup i dostawa suszarki/dehydratora na potrzeby Wydziału Chemii i Farmacji Uniwersytetu Opolskiego. [tednc:401632-2026](https://ted.europa.eu/en/notice/-/detail/401632-2026)

Signals with no tender (false alarms): 2024-01-04 Mazowiecki Szpital Bródnowski Spółka z ograniczoną odpowiedzialnością; 2024-12-06 МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД; 2025-09-09 Wojskowy Ośrodek Farmacji i Techniki Medycznej.
Tenders with no signal (misses): [tednc:824739-2026](https://ted.europa.eu/en/notice/-/detail/824739-2026) 2026-11-27; [tednc:824881-2026](https://ted.europa.eu/en/notice/-/detail/824881-2026) 2026-11-27; [tednc:824976-2026](https://ted.europa.eu/en/notice/-/detail/824976-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
