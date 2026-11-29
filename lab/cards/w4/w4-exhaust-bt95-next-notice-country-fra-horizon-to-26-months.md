# PARTIAL: TED next-notice field, buyers in FRA (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.25 (95% interval 1.13 to 1.39) over a baseline of 19%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2545 in the file, 2502 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 611 of 2502 (95% interval 23% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 24%; n=2502) |
| Baseline 2: matched organisations without the signal | 8.3% (1235 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 1.25 (95% interval 1.13 to 1.39) |
| Lift over matched organisations | 2.92 (95% interval 2.52 to 3.38) |
| Lead time (signal to tender) | median 387.0 days; middle half 287.0 to 649.0; 96% at least 30 days ahead (n=611) |
| Real tenders in scope | 89356; caught 1083 (1.2%); missed 88273 |
| Of those in Viran's dataset | 201 in scope, 5 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2508 | 20% (496) | 0.9% (792 of 89356) | 1.33 |
| balanced | 90 | 2502 | 24% (611) | 1.2% (1083 of 89356) | 1.25 |
| wide | 270 | 2482 | 33% (823) | 2.1% (1854 of 89356) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2502 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 23% to 26% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.25 (95% interval 1.13 to 1.39) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.92 (95% interval 2.52 to 3.38) over a baseline of 8.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 387.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-12: before 26% (450 of 1754), after 22% (161 of 748)

## Leakage
- Signals with any linked tender: 942. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (1.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2545.

## Out of time
- cut 2023-04-12: before 26% (450 of 1754), after 22% (161 of 748). Holds.

## Organisations
- 1337 organisations in the signals, 1337 found as buyers in the corpus (927 exact name, 0 by name inside name, 0 by key words, 410 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-02: RATP, Assurance dommages aux biens pour la RATP: ligne excess | Estimated timing for further notices: 2022. | parsed window 2022-01-01..2022-12-31 (year) (277804-2021). [source](https://ted.europa.eu/en/notice/-/detail/277804-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-06-24, 387 days later: RATP, ASSURANCE CYBER GROUPE RATP : LIGNES 1 ET EXCESS - 2023. [ted:342393-2022](https://ted.europa.eu/en/notice/-/detail/342393-2022)
- **Saw** 2021-10-20: c.n.r.s. - Délégation Midi-Pyrénées, tma dmf | Estimated timing for further notices: 6 à 12 mois avant la fin de l'exécution du marché objet de la consultation | parsed window 2022-07-20..2023-01-20 (relative) (533314-2021). [source](https://ted.europa.eu/en/notice/-/detail/533314-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-01-18.  
  **Happened** 2022-08-03, 287 days later: c.n.r.s. - Délégation Midi-Pyrénées, cahier de Laboratoire Electronique. [ted:423823-2022](https://ted.europa.eu/en/notice/-/detail/423823-2022)
- **Saw** 2023-04-11: MINDEF/sca/pfaf ouest, maintenance des véhicules catégories Poids Lourds et Transports en Commun au profit des Ateliers de Maintenances Automobiles et Engins du Groupement d | Estimated timing for further notices: calendrier prévisionnel de publication des prochains avis : La date de notification de la procédure actuelle  (218337-2023). [source](https://ted.europa.eu/en/notice/-/detail/218337-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-09-13.  
  **Happened** 2023-08-08, 119 days later: MINDEF/sca/pfaf ouest, maintenance des groupes frigorifiques des véhicules du Gsbdd de Brest-Lorient. [ted:482609-2023](https://ted.europa.eu/en/notice/-/detail/482609-2023)
- **Saw** 2023-08-01: ville de Bagneux, achat de pains et viennoiseries | Estimated timing for further notices: aout 2025 | parsed window 2025-08-01..2025-08-31 (month) (465693-2023). [source](https://ted.europa.eu/en/notice/-/detail/465693-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-11-14.  
  **Happened** 2025-07-23, 722 days later: Ville de Bagneux, Achat de pains et viennoiseries. [ted:479846-2025](https://ted.europa.eu/en/notice/-/detail/479846-2025)
- **Saw** 2023-09-22: ccas de dax, assurances des risques statutaires du personnel des services du CCAS de Dax | Estimated timing for further notices: septembre 2025 | parsed window 2025-09-01..2025-09-30 (month) (573728-2023). [source](https://ted.europa.eu/en/notice/-/detail/573728-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-14.  
  **Happened** 2025-07-02, 649 days later: CCAS DE DAX, ASSURANCE RISQUES STATUTAIRES. [ted:428905-2025](https://ted.europa.eu/en/notice/-/detail/428905-2025)

Signals with no tender (false alarms): 2023-01-30 syndicat mixte Val d'oise Numérique (60617-2023); 2023-12-11 ch le mans (748080-2023); 2021-12-03 montpellier Méditerranée Métropole (617815-2021).
Tenders with no signal (misses): [ted:824821-2026](https://ted.europa.eu/en/notice/-/detail/824821-2026) 2026-11-27; [ted:824903-2026](https://ted.europa.eu/en/notice/-/detail/824903-2026) 2026-11-27; [ted:825115-2026](https://ted.europa.eu/en/notice/-/detail/825115-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
