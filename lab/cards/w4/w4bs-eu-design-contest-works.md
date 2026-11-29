# DEAD: EU: design contest for a named building, then the works call

**Idea.** A buyer runs a design contest for a building it names; the works call for that building comes later.
**Rule.** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.56, interval 0.46 to 0.68, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 4435 in the file, 3148 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.5%: 172 of 3148 (95% interval 4.7% to 6.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 5.3%; n=2611) |
| Baseline 2: matched organisations without the signal | 0.7% (3455 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 0.56 (95% interval 0.46 to 0.68) |
| Lift over matched organisations | 8.25 (95% interval 5.26 to 12.96) |
| Lead time (signal to tender) | median 501.5 days; middle half 289.0 to 637.2; 96% at least 30 days ahead (n=172) |
| Real tenders in scope | 89479; caught 806 (0.9%); missed 88673 |
| Of those in Viran's dataset | 269 in scope, 8 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3851 | 2.7% (103) | 0.4% (325 of 89479) | 0.42 |
| balanced | 730 | 3148 | 5.5% (172) | 0.9% (806 of 89479) | 0.56 |
| wide | 1095 | 2375 | 11% (273) | 1.9% (1696 of 89479) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3148 scoreable signals (need 30)
- FAIL **hit rate**: 5.5%, 95% interval 4.7% to 6.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.56 (95% interval 0.46 to 0.68) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.25 (95% interval 5.26 to 12.96) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 501.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-15: before 3.5% (78 of 2210), after 10% (94 of 938)

## Leakage
- Signals with any linked tender: 687. Tender on or before the signal (and none after): 0. Same procedure as the signal: 19. Share not ahead: 2.2%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4435.

## Out of time
- cut 2023-09-15: before 3.5% (78 of 2210), after 10% (94 of 938). Holds.

## Organisations
- 3155 organisations in the signals, 3155 found as buyers in the corpus (3155 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-22: commune de Saint-Pierre-En-Faucigny, marché de Maîtrise d'oeuvre pour l'opération de réhabilitation / extension ou reconstruction du groupe scolaire de Toisinges. [source](https://ted.europa.eu/en/notice/-/detail/648530-2022)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-11-21.  
  **Happened** 2024-04-02, 497 days later: COMMUNE DE SAINT-PIERRE-EN-FAUCIGNY, Construction du groupe scolaire de Toisinges - Lot 1 TERRASSEMENT VRD. [ted:192001-2024](https://ted.europa.eu/en/notice/-/detail/192001-2024)
- **Saw** 2023-08-01: Department of Housing Local Government and Heritage, Provision of a stock proof fence at the Silvermines Mountains SAC 939, Silvermines, County Tipperary. [source](https://ted.europa.eu/en/notice/-/detail/465687-2023)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-07-31.  
  **Happened** 2024-05-13, 286 days later: Department of Housing Local Government and Heritage, Removal of a deer fence located within Connemara National Park. [ted:280784-2024](https://ted.europa.eu/en/notice/-/detail/280784-2024)
- **Saw** 2023-10-11: departement de la savoie, maitrise D'Oeuvre Pour La Restructuration Du College Val Gelon De Val Gelon - la Rochette. [source](https://ted.europa.eu/en/notice/-/detail/614766-2023)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-10-10.  
  **Happened** 2025-07-09, 637 days later: Département de la Savoie, Fourniture et mise en oeuvre des enrobés bitumineux à chaud sur les routes et autres éléments du patrimoine départemental. [ted:445447-2025](https://ted.europa.eu/en/notice/-/detail/445447-2025)
- **Saw** 2024-01-17: ОБЩИНА СИЛИСТРА, Открит конкурс за Изготвяне на идеен проект за „Благоустрояване на централна зона в с. Айдемир, Община Силистра. [source](https://ted.europa.eu/en/notice/-/detail/31425-2024)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-01-16.  
  **Happened** 2024-04-29, 103 days later: ОБЩИНА СИЛИСТРА, "Текущи ремонтни работи в сгради на ОЗСПС" по обособени позиции. [ted:255516-2024](https://ted.europa.eu/en/notice/-/detail/255516-2024)
- **Saw** 2024-11-20: Bundesimmobiliengesellschaft m.b.H., 3497_6020 Innsbruck, Müllerstraße 59, Erweiterung Anatomie, offenes zweistufiges Verhandlungsverfahren mit vorheriger Bekanntmachung für die Vergabe von Generalplanerleistungen. [source](https://ted.europa.eu/en/notice/-/detail/707214-2024)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-11-20.  
  **Happened** 2026-10-22, 701 days later: Bundesimmobiliengesellschaft m.b.H., 3497_6020 Innsbruck, Müllerstraße 59, Erweiterung Anatomie - 100500_Spezialtiefbau. [ted:730557-2026](https://ted.europa.eu/en/notice/-/detail/730557-2026)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-04-20 departement de l isere; 2023-06-22 commune de conde en normandie.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
