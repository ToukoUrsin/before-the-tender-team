# DEAD: EU: architect call for a named building, then the works call six months to three years later

**Idea.** Design takes at least half a year, so the works call is expected from month six to year three.
**Rule.** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building between 180 and 1095 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.91, interval 0.65 to 1.26, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 19757 in the file, 9109 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 1346 of 9109 (95% interval 14% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 11%; n=519) |
| Baseline 2: matched organisations without the signal | 1.0% (4871 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 0.91 (95% interval 0.65 to 1.26) |
| Lift over matched organisations | 14.40 (95% interval 11.70 to 17.72) |
| Lead time (signal to tender) | median 730.0 days; middle half 537.0 to 915.0; 100% at least 30 days ahead (n=1346) |
| Real tenders in scope | 193337; caught 9339 (4.8%); missed 183998 |
| Of those in Viran's dataset | 567 in scope, 37 caught |

## What to tune: which months after the design call we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [365, 730] | 12649 | 8.8% (1120) | 2.2% (4341 of 193337) | 0.89 |
| balanced | 1095 | 9109 | 15% (1346) | 4.8% (9339 of 193337) | 0.91 |
| wide | [0, 1095] | 9109 | 15% (1362) | 5.5% (10614 of 193337) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9109 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.91 (95% interval 0.65 to 1.26) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.40 (95% interval 11.70 to 17.72) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 730.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-10: before 13% (800 of 6396), after 20% (546 of 2713)

## Leakage
- Signals with any linked tender: 3734. Tender on or before the signal (and none after): 0. Same procedure as the signal: 18. Share not ahead: 0.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 19745.

## Out of time
- cut 2023-02-10: before 13% (800 of 6396), after 20% (546 of 2713). Holds.

## Organisations
- 8562 organisations in the signals, 8562 found as buyers in the corpus (8562 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-13: Semmelweis Egyetem, SE Tömő u. 25-29. sz. ép. energiahat. fejlesztése. [source](https://ted.europa.eu/en/notice/-/detail/353907-2021)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building between 180 and 1095 days later. Window closes 2024-07-12.  
  **Happened** 2024-04-16, 1008 days later: Semmelweis Egyetem, Energiahatékonysági fejl.-SE Patologia. [ted:222345-2024](https://ted.europa.eu/en/notice/-/detail/222345-2024)
- **Saw** 2021-12-20: WiBau Gesellschaft mbH, Neubau integrierte Gesamtschule (IGS) und Grundschule (GS) für Bierstadt-Nord, Wiesbaden; Objektplanungsleistungen Gebäude und Innenräume LPH 1-9, Objektplanungsleistungen Freianlagen LPH 1-9. [source](https://ted.europa.eu/en/notice/-/detail/650404-2021)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building between 180 and 1095 days later. Window closes 2024-12-19.  
  **Happened** 2023-12-20, 730 days later: WiBau Gesellschaft mbH, Neubau Schulerweiterung und Umbau Bestandsgebäude - Grundschule Bierstadt. [ted:772448-2023](https://ted.europa.eu/en/notice/-/detail/772448-2023)
- **Saw** 2022-04-01: assistance publique hopitaux de paris, marché de maîtrise d'oeuvre dans le cadre de l'opération de réhabilitation : humanisation des batiments camino et adamski. [source](https://ted.europa.eu/en/notice/-/detail/171064-2022)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building between 180 and 1095 days later. Window closes 2025-03-31.  
  **Happened** 2024-10-02, 915 days later: HÔPITAL MARIN DE HENDAYE (038) ASSISTANCE PUBLIQUE - HÔPITAUX DE PARIS, La présente consultation est une relance des lots n° 02, 04, 05, 07, 09, 10 et 13 dans le cadre de l'opération de réhabilitation de travaux en site occupé : rénovation des ailes CAMINO et ADAMSKI - Projet de 62 lits SMR.. [ted:591541-2024](https://ted.europa.eu/en/notice/-/detail/591541-2024)
- **Saw** 2022-10-14: Helsingin kaupunki, kaupunkiympäristön toimiala, ARK- ja RAK-suunnittelu, peruskorjaus, Helsinki, Heka Tapulikaupunki Palovartijantie 6. [source](https://ted.europa.eu/en/notice/-/detail/564365-2022)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building between 180 and 1095 days later. Window closes 2025-10-13.  
  **Happened** 2024-04-03, 537 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, asuntotuotanto, Kokonaisurakka, peruskorjaus, Helsinki, Heka Tapulikaupunki Käsityöläisentie 14. [ted:195175-2024](https://ted.europa.eu/en/notice/-/detail/195175-2024)
- **Saw** 2023-03-24: Helsingin kaupunki, kaupunkiympäristön toimiala, Hankesuunnittelu ja optio kokonaissuunnittelusta, uudisrakennus, MAUNULA, HASO MAUNULANTIE 23 ja AS OY HELSINGIN SYYSVILJA. [source](https://ted.europa.eu/en/notice/-/detail/173288-2023)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building between 180 and 1095 days later. Window closes 2026-03-23.  
  **Happened** 2024-02-19, 332 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, asuntotuotanto, Teknisten ratkaisujen urakka (TR-urakka), uudisrakennus, Helsinki, Vuosaari, Heka Vuosaari Vuosaarentie 3 er. [ted:102823-2024](https://ted.europa.eu/en/notice/-/detail/102823-2024)

Signals with no tender (false alarms): 2021-01-04 Zagorski vodovod d.o.o.; 2021-12-20 Šilutės rajono savivaldybės administracija; 2022-12-07 département de la Charente.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27; [ted:824615-2026](https://ted.europa.eu/en/notice/-/detail/824615-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
