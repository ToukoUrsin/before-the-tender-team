# PROVEN: The buyer announces its plan: prior information notice, all sectors

**Idea.** A buyer that publishes a prior information notice has budget and a plan, so the call follows.
**Rule.** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TED prior information and planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 4450 of 6000 (95% interval 73% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 74%; n=6000) |
| Baseline 2: matched organisations without the signal | 18% (5659 control organisations) |
| Same organisations, same length of time just before the signal | 51% |
| Lift over random days | 1.76 (95% interval 1.71 to 1.82) |
| Lift over matched organisations | 4.20 (95% interval 3.96 to 4.44) |
| Lead time (signal to tender) | median 42.0 days; middle half 15.0 to 97.0; 61% at least 30 days ahead (n=4450) |
| Real tenders in scope | 203237; caught 23801 (12%); missed 179436 |
| Of those in Viran's dataset | 2972 in scope, 272 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6000 | 66% (3965) | 7.6% (15476 of 203237) | 2.00 |
| balanced | 365 | 6000 | 74% (4450) | 12% (23801 of 203237) | 1.76 |
| wide | 540 | 4718 | 78% (3657) | 14% (29279 of 203237) | 1.64 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 73% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.76 (95% interval 1.71 to 1.82) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.20 (95% interval 3.96 to 4.44) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-31: before 74% (3096 of 4201), after 75% (1354 of 1799)

## Leakage
- Signals with any linked tender: 4705. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 648 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-03-31: before 74% (3096 of 4201), after 75% (1354 of 1799). Holds.

## Organisations
- 2551 organisations in the signals, 2551 found as buyers in the corpus (2551 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-07: Administración de Infraestructuras Ferroviarias, Prior information notice (pin-rtl): SUMINISTRO ELECTRICO PARA ALIMENTACIÓN DE NUEVA SUBESTACIÓN DE TRACCIÓN EN SANTANDER. [source](https://ted.europa.eu/en/notice/-/detail/141466-2024)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2025-03-07.  
  **Happened** 2024-03-22, 15 days later: Administración de Infraestructuras Ferroviarias, Suministro y transporte de traviesas para la remodelación integral de la estación de Grisén. [ted:173670-2024](https://ted.europa.eu/en/notice/-/detail/173670-2024)
- **Saw** 2024-12-24: Landratsamt Göppingen, Prior information notice (pin-tran): Vergabe von Personenbeförderungsleistungen im Linienverkehr mit Kraftfahrzeugen im Landkreis Göppingen; Linienbündel 5 „östlicher Schurwald“ im offene. [source](https://ted.europa.eu/en/notice/-/detail/793820-2024)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2025-12-24.  
  **Happened** 2025-03-31, 97 days later: Landratsamt Göppingen, Vergabe von Personenbeförderungsleistungen im Linienverkehr mit Kraftfahrzeugen im Landkreis Göppingen; Linienbündel 5 „östlicher Schurwald“. [ted:205599-2025](https://ted.europa.eu/en/notice/-/detail/205599-2025)
- **Saw** 2025-02-04: Gmina Wrocław - Urząd Miejski Wrocławia, Prior information notice (pin-rtl): Świadczenie usługi w zakresie asysty technicznej oraz hostingu i aktualizacji modułów OPDR i REKO, które stanowią rozszerzenie posiadanego przez Zamaw. [source](https://ted.europa.eu/en/notice/-/detail/76025-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-02-04.  
  **Happened** 2025-03-18, 42 days later: Gmina Wrocław - Urząd Miejski Wrocławia, Świadczenie usługi w zakresie asysty technicznej oraz hostingu i aktualizacji modułów OPDR i REKO, które stanowią rozszerzenie posiadanego przez Zamawiającego systemu informatycznego ODPN przez 24 miesiące. [ted:175162-2025](https://ted.europa.eu/en/notice/-/detail/175162-2025)
- **Saw** 2025-03-28: Rīgas Stradiņa universitāte, Prior information notice (pin-rtl): Mācību uzskates materiālu iegāde - 1.kārta. [source](https://ted.europa.eu/en/notice/-/detail/200843-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-03-28.  
  **Happened** 2025-04-01, 4 days later: Rīgas Stradiņa universitāte, Ārējo automātisko defibrilatoru un to uzglabāšanas kastu iegāde. [ted:207083-2025](https://ted.europa.eu/en/notice/-/detail/207083-2025)
- **Saw** 2025-11-26: Jastrzębska Spółka Węglowa S.A. z siedzibą w Jastrzębiu-Zdroju, Zakład Wsparcia Produkcji, Prior information notice (pin-rtl): Obuwie.. [source](https://ted.europa.eu/en/notice/-/detail/783470-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-11-26.  
  **Happened** 2026-06-03, 189 days later: Jastrzębska Spółka Węglowa S.A. z siedzibą w Jastrzębiu-Zdroju, Zakład Wsparcia Produkcji, Dostawy do kopalń JSW S.A. obuwia roboczego z terminem realizacji 12 miesięcy od daty zawarcia umowy.. [ted:379512-2026](https://ted.europa.eu/en/notice/-/detail/379512-2026)

Signals with no tender (false alarms): 2024-01-02 Neatliekamās medicīniskās palīdzības dienests; 2024-07-31 Valsts izglītības satura centrs; 2025-03-03 SERVICIO DE SALUD DEL PRINCIPADO DE ASTURIAS.
Tenders with no signal (misses): [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
