# PARTIAL: Lithuania: project number in the esinvesticijos.lt register (type P projects)

**Idea.** When a planned public project gets its EU grant contract in Lithuania, the project number is on the open register and the later tender quotes it.
**Rule.** If a Lithuanian EU-investment project of type P (planned public project) has a grant contract in force in the esinvesticijos.lt register, expect a TED tender from the project owner quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** esinvesticijos.lt project register

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2025-02-14: before 21% (153 of 713), after 8.6% (26 of 303))

| | |
|---|---|
| Signals | 1836 in the file, 1016 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 179 of 1016 (95% interval 15% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 78% (organisation level; after the signal: 87%; n=945) |
| Baseline 2: matched organisations without the signal | 69% (250 control organisations) |
| Same organisations, same length of time just before the signal | 82% |
| Lift over random days | 1.12 (95% interval 1.07 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.26 (95% interval 1.20 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 24 of 348 codes ever seen in a notice |
| Lead time (signal to tender) | median 190.0 days; middle half 104.5 to 317.5; 95% at least 30 days ahead (n=179) |
| Real tenders in scope | 16628; caught 662 (4.0%); missed 15966 |
| Of those in Viran's dataset | 204 in scope, 8 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1344 | 13% (171) | 2.8% (463 of 16628) | 1.13 |
| balanced | 540 | 1016 | 18% (179) | 4.0% (662 of 16628) | 1.12 |
| wide | 730 | 550 | 25% (136) | 4.6% (764 of 16628) | 1.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1016 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 15% to 20% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 18 of 245 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.12 (95% interval 1.07 to 1.16) over a baseline of 78%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1836 of 1836 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 190.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-14: before 21% (153 of 713), after 8.6% (26 of 303)

## Leakage
- Signals with any linked tender: 245. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 2.9%.
- Hits inside 7 days: 2 (1.1%). Signals dated by an archive copy or an estimate: 1836. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 348; already in a notice on or before the signal date: 24; only ever in awards, direct awards or prior notices (no call): 103.

## Out of time
- cut 2025-02-14: before 21% (153 of 713), after 8.6% (26 of 303). Does not hold.

## Organisations
- 420 organisations in the signals, 310 found as buyers in the corpus (231 exact name, 10 by name inside name, 69 by key words, 0 by national id); 110 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-25: Viešoji įstaiga Klaipėdos universiteto ligoninė, Klaipėdos universiteto ligoninės filialo Klaipėdos ligoninės infekcinių ligų klinikos korpuso (pastato) modernizavimas ir paslaugų gerinimas (09-002-P-0004). [source](https://esinvesticijos.lt/sutartys/klaipedos-universiteto-ligonines-filialo-klaipedos-ligonines-infekciniu-ligu-klinikos-korpuso-pastato-modernizavimas-ir-paslaugu-gerinimas)  
  **Predicted** If a Lithuanian EU-investment project of type P (planned public project) has a grant contract in force in the esinvesticijos.lt register, expect a TED tender from the project owner quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2024-10-16.  
  **Happened** 2024-07-22, 454 days later: Viešoji įstaiga Klaipėdos universiteto ligoninė, Gydymo paskirties pastato – korpuso Nr. 4, Liepojos g. 39, Klaipėdoje, darbo projekto parengimo ir rekonstravimo darbai. [ted:438019-2024](https://ted.europa.eu/en/notice/-/detail/438019-2024)
- **Saw** 2023-12-04: Valstybės įmonė Registrų centras, Europos Sąjungos šalių narių juridinių asmenų naudos gavėjų paieškos ir duomenų gavimo paslauga per E. Teisingumo portalą (Beneficial Ownership Registers Interconnection System (BORIS)) (02-022-P-0009). [source](https://esinvesticijos.lt/sutartys/europos-sajungos-saliu-nariu-juridiniu-asmenu-naudos-gaveju-paieskos-ir-duomenu-gavimo-paslauga-per-e-teisingumo-portala-beneficial-ownership-registers-interconnection-system-boris)  
  **Predicted** If a Lithuanian EU-investment project of type P (planned public project) has a grant contract in force in the esinvesticijos.lt register, expect a TED tender from the project owner quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-05-27.  
  **Happened** 2024-06-11, 190 days later: VĮ Registrų centras, Naudos gavėjų registrų duomenų apsikeitimo sistemos (BORIS) kūrimo paslaugos. [ted:344718-2024](https://ted.europa.eu/en/notice/-/detail/344718-2024)
- **Saw** 2024-12-31: Valstybės vaiko teisių apsaugos ir įvaikinimo tarnyba prie Socialinės apsaugos ir darbo ministerijos, Vaiko teisių apsaugos informacinės sistemos kūrimas (02-110-P-0006). [source](https://esinvesticijos.lt/sutartys/vaiko-teisiu-apsaugos-informacines-sistemos-kurimas)  
  **Predicted** If a Lithuanian EU-investment project of type P (planned public project) has a grant contract in force in the esinvesticijos.lt register, expect a TED tender from the project owner quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-06-24.  
  **Happened** 2025-02-11, 42 days later: Valstybės vaiko teisių apsaugos ir įvaikinimo tarnyba prie Socialinės apsaugos ir darbo ministerijos, Vaiko teisių apsaugos informacinės sistemos projektavimas, kūrimas, diegimas ir integracijų kūrimas. [ted:91960-2025](https://ted.europa.eu/en/notice/-/detail/91960-2025)
- **Saw** 2025-01-16: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Onkologinių ligų ankstyvosios diagnostikos programų bandomosios veiklos vykdymas (09-063-P-0001). [source](https://esinvesticijos.lt/sutartys/onkologiniu-ligu-ankstyvosios-diagnostikos-programu-bandomosios-veiklos-vykdymas)  
  **Predicted** If a Lithuanian EU-investment project of type P (planned public project) has a grant contract in force in the esinvesticijos.lt register, expect a TED tender from the project owner quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-07-10.  
  **Happened** 2025-04-30, 104 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos (PV), 2408450 Savarankiško ėminio ŽPV tyrimui ėmiklis (atviras konkursas). [ted:279590-2025](https://ted.europa.eu/en/notice/-/detail/279590-2025)
- **Saw** 2025-05-14: Kauno miesto savivaldybės administracija, Kauno Tirkiliškių mokyklos-darželio (M. Yčo g. 2) pastato rekonstrukcija (22-311-P-0006). [source](https://esinvesticijos.lt/sutartys/kauno-tirkiliskiu-mokyklos-darzelio-m-yco-g-2-pastato-rekonstrukcija)  
  **Predicted** If a Lithuanian EU-investment project of type P (planned public project) has a grant contract in force in the esinvesticijos.lt register, expect a TED tender from the project owner quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-11-05.  
  **Happened** 2026-03-26, 316 days later: Kauno miesto savivaldybės administracija, KIETŲJŲ (GAMINAMŲ) BALDŲ (PERSIRENGIMO SPINTELIŲ IR KT.) KAUNO TIRKILIŠKIŲ MOKYKLAI-DARŽELIUI, M. YČO G. 2, KAUNAS (II DALIS) PIRKIMAS (tarpt.). [ted:208381-2026](https://ted.europa.eu/en/notice/-/detail/208381-2026)

Signals with no tender (false alarms): 2021-03-11 Kėdainių rajono savivaldybės administracija (09-022-P-0045); 2024-08-14 Pagėgių savivaldybės administracija (27-303-P-0001); 2025-02-14 Kretingos rajono savivaldybės administracija (23-404-P-0001).
Tenders with no signal (misses): [ted:824564-2026](https://ted.europa.eu/en/notice/-/detail/824564-2026) 2026-11-27; [ted:824758-2026](https://ted.europa.eu/en/notice/-/detail/824758-2026) 2026-11-27; [ted:825367-2026](https://ted.europa.eu/en/notice/-/detail/825367-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, East and Baltics part 3 Lithuania", "n_signals": 351, "hit_rate": 0.157, "median_lead_days": 199.5, "baseline": null, "verdict": "PROVEN", "text": "type P 55 of 351 in a random sample of 1,500 register projects; all types 61 of 1,144"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
