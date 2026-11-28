# PARTIAL: The buyer announces its plan: prior information notice, medical and laboratory

**Idea.** A buyer that publishes a prior information notice has budget and a plan, so the call follows.
**Rule.** If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TED prior information and planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.29 (95% interval 1.26 to 1.32) over a baseline of 65%; need 1.5 with the lower end above 1.2); fails: lead time (median 24.0 days (need 30))

| | |
|---|---|
| Signals | 4459 in the file, 4459 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 84%: 3747 of 4459 (95% interval 83% to 85%) |
| Baseline 1: same organisations, random days away from the signal's own window | 65% (organisation level; after the signal: 84%; n=4459) |
| Baseline 2: matched organisations without the signal | 24% (2333 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.29 (95% interval 1.26 to 1.32) |
| Lift over matched organisations | 3.57 (95% interval 3.38 to 3.77) |
| Lead time (signal to tender) | median 24.0 days; middle half 7.0 to 57.0; 44% at least 30 days ahead (n=3747) |
| Real tenders in scope | 79495; caught 10481 (13%); missed 69014 |
| Of those in Viran's dataset | 1836 in scope, 278 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4459 | 79% (3510) | 9.4% (7488 of 79495) | 1.40 |
| balanced | 365 | 4459 | 84% (3747) | 13% (10481 of 79495) | 1.29 |
| wide | 540 | 3450 | 86% (2980) | 15% (12173 of 79495) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4459 scoreable signals (need 30)
- PASS **hit rate**: 84%, 95% interval 83% to 85% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 1.26 to 1.32) over a baseline of 65%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.57 (95% interval 3.38 to 3.77) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-15: before 84% (2614 of 3122), after 85% (1133 of 1337)

## Leakage
- Signals with any linked tender: 3858. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 837 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4459.

## Out of time
- cut 2025-04-15: before 84% (2614 of 3122), after 85% (1133 of 1337). Holds.

## Organisations
- 828 organisations in the signals, 828 found as buyers in the corpus (828 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-08: SIA "Ziemeļkurzemes reģionālā slimnīca", Prior information notice (pin-rtl): “Slimnīcā esošo laparoskopisko operāciju instrumentu komplektu papildināšana SIA „Ziemeļkurzemes reģionālā slimnīca”, I kārta”. [source](https://ted.europa.eu/en/notice/-/detail/203758-2024)  
  **Predicted** If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2025-04-08.  
  **Happened** 2024-06-04, 57 days later: SIA "Ziemeļkurzemes reģionālā slimnīca", Slimnīcā esošo laparoskopisko operāciju instrumentu komplektu papildināšana SIA „Ziemeļkurzemes reģionālā slimnīca”, I kārta. [ted:327476-2024](https://ted.europa.eu/en/notice/-/detail/327476-2024)
- **Saw** 2024-04-29: SYKEHUSINNKJØP HF, Prior information notice (pin-only): Incontinence products for the health trusts in Norway.. [source](https://ted.europa.eu/en/notice/-/detail/255028-2024)  
  **Predicted** If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2025-04-29.  
  **Happened** 2024-05-02, 3 days later: SYKEHUSINNKJØP HF, Diathermy - consumables (supplies). [ted:261836-2024](https://ted.europa.eu/en/notice/-/detail/261836-2024)
- **Saw** 2025-06-05: Gerencia del Área Sanitaria IV del Servicio de Salud del Principado de Asturias, Prior information notice (pin-rtl): Suministro de materiales y puesta a disposición de equipamiento para Hemofiltración en el Hospital Universitario Central de Asturias. [source](https://ted.europa.eu/en/notice/-/detail/363251-2025)  
  **Predicted** If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-06-05.  
  **Happened** 2025-06-12, 7 days later: Gerencia del Área Sanitaria IV del Servicio de Salud del Principado de Asturias, Espirales de embolización. [ted:380681-2025](https://ted.europa.eu/en/notice/-/detail/380681-2025)
- **Saw** 2025-07-04: Szpital Specjalistyczny im. A. Falkiewicza we Wrocławiu, Prior information notice (pin-rtl): Dostawa rezonansu magnetycznego 1,5-teslowego oraz aparatu RTG wraz z adaptacją pomieszczeń. [source](https://ted.europa.eu/en/notice/-/detail/434174-2025)  
  **Predicted** If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-07-04.  
  **Happened** 2025-11-12, 131 days later: Szpital Specjalistyczny im. A. Falkiewicza we Wrocławiu, Dostawa rezonansu magnetycznego 1,5teslowego oraz aparatu RTG wraz z adaptacją pomieszczeń. [ted:750327-2025](https://ted.europa.eu/en/notice/-/detail/750327-2025)
- **Saw** 2025-11-18: Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie, Prior information notice (pin-rtl): Dostawa leków stosowanych w programach lekowych. [source](https://ted.europa.eu/en/notice/-/detail/762854-2025)  
  **Predicted** If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-11-18.  
  **Happened** 2025-12-12, 24 days later: Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie, Dostawa wybranych produktów leczniczych i materiałów opatrunkowych oraz leku stosowanego w programach lekowych. [ted:826891-2025](https://ted.europa.eu/en/notice/-/detail/826891-2025)

Signals with no tender (false alarms): 2024-01-02 Aria SPA; 2024-08-29 Helse Sør-Øst RHF; 2025-03-25 Regione Liguria SUAR.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
