# PARTIAL: Lithuania: 2023 and 2024 plan lines whose planned procedure is not international (simplified, central purchasing body, negotiation, other)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PARTIAL.** fails: hit rate (5.0%, 95% interval 4.7% to 5.3% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.27 (95% interval 1.15 to 1.39) over a baseline of 4.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 21340 in the file, 19339 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.0%: 973 of 19339 (95% interval 4.7% to 5.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.0% (organisation level; after the signal: 5.1%; n=18249) |
| Baseline 2: matched organisations without the signal | 0.3% (81 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 1.27 (95% interval 1.15 to 1.39) |
| Lift over matched organisations | 17.35 (95% interval 13.27 to 22.69) |
| Lead time (signal to tender) | median 124.0 days; middle half 48.0 to 242.0; 82% at least 30 days ahead (n=973) |
| Real tenders in scope | 25157; caught 1427 (5.7%); missed 23730 |
| Of those in Viran's dataset | 426 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 19339 | 3.2% (614) | 3.1% (787 of 25157) | 1.24 |
| balanced | 365 | 19339 | 5.0% (973) | 5.7% (1427 of 25157) | 1.27 |
| wide | 540 | 19339 | 6.4% (1232) | 7.7% (1933 of 25157) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 19339 scoreable signals (need 30)
- FAIL **hit rate**: 5.0%, 95% interval 4.7% to 5.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 1.15 to 1.39) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.35 (95% interval 13.27 to 22.69) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 124.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-06: before 4.5% (615 of 13624), after 6.3% (358 of 5715)

## Leakage
- Signals with any linked tender: 1558. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 67 (6.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-06: before 4.5% (615 of 13624), after 6.3% (358 of 5715). Holds.

## Organisations
- 881 organisations in the signals, 533 found as buyers in the corpus (72 exact name, 5 by name inside name, 58 by key words, 398 by national id); 348 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-13: VšĮ Kauno technologijos universitetas, SAN duomenų saugykla | CPV 48800000 | planned start: 2023-III ketv. - 2023-IV ketv. | Atviras konkursas (supaprastintas) | value 17500 (282721). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/282721?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-07-12.  
  **Happened** 2024-03-11, 242 days later: VšĮ Kauno technologijos universitetas, Dirbtinio intelekto (AI) / Mašininio mokymo (ML) klasteriui su duomenų saugykla ir tinklo elementais. [ted:146939-2024](https://ted.europa.eu/en/notice/-/detail/146939-2024)
- **Saw** 2023-12-21: Šiaulių miesto savivaldybės administracija, Tilžės g. 85, Šiauliai, "Ragainės" progimnazijos pastato modernizavimo projektas | CPV 71220000 | planned start: 2023-IV ketv. - 2023-IV ketv. | Atviras konkursas (supaprastintas) | value vnt (292780). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/292780?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-12-20.  
  **Happened** 2024-02-07, 48 days later: Šiaulių apskaitos centras, Tilžės g. 85, Šiauliai, "Ragainės" progimnazijos pastato modernizavimo projektas. [ted:80936-2024](https://ted.europa.eu/en/notice/-/detail/80936-2024)
- **Saw** 2024-04-05: Lietuvos kariuomenės Logistikos valdybos Įgulų aptarnavimo tarnyba, Biotualetų nuomos ir priežiūros paslaugos (KLĮAC_TS) | CPV 90410000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas (supaprastintas) | value 22,314.05 (317528). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/317528?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-04-05.  
  **Happened** 2025-02-13, 314 days later: Lietuvos kariuomenės Logistikos valdybos Įgulų aptarnavimo tarnyba, Biotualetų nuoma ir priežiūros paslaugos (ŠĮAC) (skelbiama apklausa). [ted:99779-2025](https://ted.europa.eu/en/notice/-/detail/99779-2025)
- **Saw** 2024-08-16: Šiaulių rajono savivaldybės administracija, Šiaulių rajono Ginkūnų kadastrinėje vietovėje valstybei priklausančių melioracijos griovių Švedės up. ir juose esančių melioracijos statinių remonto darbų techninio-darbo projekto parengimo paslauga | CPV 71320000 | planned start: 2024-III ketv. - 2024-IV ketv. | Atviras konkursas (supaprastintas) | (340587). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/340587?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-08-16.  
  **Happened** 2024-08-26, 10 days later: Šiaulių rajono savivaldybės administracija, Šiaulių r. Ginkūnų kadastrinėje vietovėje valstybei priklausančių melioracijos griovių Švedės up. ir juose esančių melioracijos statinių remonto darbų TDP parengimo paslaugos. [ted:509546-2024](https://ted.europa.eu/en/notice/-/detail/509546-2024)
- **Saw** 2024-11-13: Anykščių rajono savivaldybės administracija, Maitinimo paskirties pastato rekonstravimas, pakeičiant paskirtį ir lauko edukacinių erdvių įrengimas visos dienos mokyklai (VDM) J. Biliūno g. 31, Anykščių m.- rangos darbai | CPV 45214000 | planned start: 2024-IV ketv. - 2024-IV ketv. | Kita | value 883161,18 (344809). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/344809?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-11-13.  
  **Happened** 2025-03-17, 124 days later: Anykščių rajono savivaldybės administracija, Maitinimo paskirties pastato rekonstravimas, pakeičiant paskirtį į mokslo paskirties pastatą ir lauko edukacinių erdvių įrengimas visos dienos mokyklai (VDM) J. Biliūno g. 31, Anykščių m., Anykščių r.. [ted:171830-2025](https://ted.europa.eu/en/notice/-/detail/171830-2025)

Signals with no tender (false alarms): 2022-12-20 AB Lietuvos paštas (224559); 2023-06-08 AB "LTG Infra" (280714); 2024-02-27 VĮ Turto bankas (316193).
Tenders with no signal (misses): [ted:824564-2026](https://ted.europa.eu/en/notice/-/detail/824564-2026) 2026-11-27; [ted:824749-2026](https://ted.europa.eu/en/notice/-/detail/824749-2026) 2026-11-27; [ted:824789-2026](https://ted.europa.eu/en/notice/-/detail/824789-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
