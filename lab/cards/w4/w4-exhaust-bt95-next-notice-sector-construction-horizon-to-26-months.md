# DEAD: TED next-notice field, sector construction (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.08, interval 0.93 to 1.26, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 478 in the file, 466 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 200 of 466 (95% interval 38% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 43%; n=466) |
| Baseline 2: matched organisations without the signal | 21% (1073 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.08 (95% interval 0.93 to 1.26) |
| Lift over matched organisations | 2.01 (95% interval 1.64 to 2.46) |
| Lead time (signal to tender) | median 358.0 days; middle half 251.0 to 611.0; 100% at least 30 days ahead (n=200) |
| Real tenders in scope | 58110; caught 611 (1.1%); missed 57499 |
| Of those in Viran's dataset | 170 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 467 | 36% (168) | 0.8% (437 of 58110) | 1.08 |
| balanced | 90 | 466 | 43% (200) | 1.1% (611 of 58110) | 1.08 |
| wide | 270 | 460 | 56% (257) | 2.1% (1219 of 58110) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 466 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 38% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.08 (95% interval 0.93 to 1.26) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.01 (95% interval 1.64 to 2.46) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 358.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-24: before 43% (141 of 328), after 43% (59 of 138)

## Leakage
- Signals with any linked tender: 285. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 478.

## Out of time
- cut 2023-03-24: before 43% (141 of 328), after 43% (59 of 138). Holds.

## Organisations
- 306 organisations in the signals, 306 found as buyers in the corpus (213 exact name, 0 by name inside name, 0 by key words, 93 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-24: Aéroports de Paris, Accord-Cadre pour la réalisation de missions d'assistance au pilotage des projets de construction pour Aéroports de Paris (AMOPIL) | Estimated timing for further notices: La procédure de renouvellement sera engagée au plus tard 6 mois avant la fin du marché pouvant aller jusqu'à 8 ans. | parsed wind (278229-2022). [source](https://ted.europa.eu/en/notice/-/detail/278229-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-22.  
  **Happened** 2022-09-12, 111 days later: Aéroports de Paris, Accords Cadres Expertises Structures Gros Oeuvre. [ted:496817-2022](https://ted.europa.eu/en/notice/-/detail/496817-2022)
- **Saw** 2022-06-28: metropole Toulon-Provence-Mediterranee, 22trav10-accord-cadre à bons de commande de Travaux d'aménagements paysagers de la Métropole Toulon Provence Méditerranée-Relance du lot no 3 déclaré  | Estimated timing for further notices: 1er semestre 2023 | parsed window 2023-01-01..2023-06-30 (half) (345803-2022). [source](https://ted.europa.eu/en/notice/-/detail/345803-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-06-30.  
  **Happened** 2023-03-03, 248 days later: metropole Toulon-Provence-Mediterranee, 22trav19 Travaux de démolition de bâtiments et d'ouvrage divers sur le site le Parc des Lices à Toulon. [ted:133261-2023](https://ted.europa.eu/en/notice/-/detail/133261-2023)
- **Saw** 2022-08-17: ОБЩИНА ВЕЛИКО ТЪРНОВО, Поддържане, основен ремонт (рехабилитация), реконструкция и ново строителство на транспортната техническа инфраструктура (пътища, улици, транспортни м | Estimated timing for further notices: Следваща обществена поръчка може да се обяви в периода м. юни - м. юли 2024 г. | parsed window 2024-07-01..20 (449076-2022). [source](https://ted.europa.eu/en/notice/-/detail/449076-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-10-14.  
  **Happened** 2024-04-18, 610 days later: ОБЩИНА ГОРНА ОРЯХОВИЦА, ,, Инженеринг-проектиране, осъществяване на авторски надзор при изпълнение на строително-ремонтни работи /СРР/ във връзка с реализацията на обект: ,,Основен ремонт на сграда кметство с. Поликраище ‘‘. [ted:229357-2024](https://ted.europa.eu/en/notice/-/detail/229357-2024)
- **Saw** 2022-10-04: Bundesamt für Seeschifffahrt und Hydrographie, Geophysikalische Untersuchungen (LOS 1) und hydrographische Vermessungen (LOS 2) zur Baugrundvorerkundung für Offshore-Windparks innerhalb der Zonen 2 | Estimated timing for further notices: 2024 | parsed window 2024-01-01..2024-12-31 (year) (541281-2022). [source](https://ted.europa.eu/en/notice/-/detail/541281-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-09-10, 707 days later: Bundesamt für Seeschifffahrt und Hydrographie, Meteorologische Messungen und Erstellung eines Berichts im Rahmen der Voruntersuchung von Flächen in der AWZ der Nordsee (Fläche N-9.5 gemäß Entwurf des Flächenentwicklungsplans des BSH vom 07.06.2024). [ted:541506-2024](https://ted.europa.eu/en/notice/-/detail/541506-2024)
- **Saw** 2022-10-28: Tipperary County Council, Multi-party Framework Agreement for Pavement and Associated Works in 2023 for Tipperary County Council | Estimated timing for further notices: October 2023 | parsed window 2023-10-01..2023-10-31 (month) (593153-2022). [source](https://ted.europa.eu/en/notice/-/detail/593153-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-10-20, 357 days later: Tipperary County Council, Tipperary County Council Multi-Party Framework Agreement for Pavement and Associated Works 2024. [ted:635000-2023](https://ted.europa.eu/en/notice/-/detail/635000-2023)

Signals with no tender (false alarms): 2023-01-25 troyes Champagne Métropole (50094-2023); 2024-08-19 Landeshauptstadt München, Direktorium, Vergabestelle 1, SG 3 (495753-2024); 2022-02-01 Wasserstraßen- und Schifffahrtsamt Neckar (53649-2022).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27; [ted:824710-2026](https://ted.europa.eu/en/notice/-/detail/824710-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
