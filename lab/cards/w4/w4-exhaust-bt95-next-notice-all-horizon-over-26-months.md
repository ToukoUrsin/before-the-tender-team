# PARTIAL: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date more than 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.35 to 1.45) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 32559 in the file, 17909 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 5114 of 17909 (95% interval 28% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 29%; n=17769) |
| Baseline 2: matched organisations without the signal | 8.9% (7728 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.40 (95% interval 1.35 to 1.45) |
| Lift over matched organisations | 3.21 (95% interval 3.05 to 3.38) |
| Lead time (signal to tender) | median 1379.0 days; middle half 1097.0 to 1470.0; 100% at least 30 days ahead (n=5114) |
| Real tenders in scope | 472346; caught 10870 (2.3%); missed 461476 |
| Of those in Viran's dataset | 2524 in scope, 101 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 19025 | 22% (4181) | 1.7% (7814 of 472346) | 1.38 |
| balanced | 90 | 17909 | 29% (5114) | 2.3% (10870 of 472346) | 1.40 |
| wide | 270 | 11579 | 40% (4659) | 3.5% (16362 of 472346) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17909 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 28% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.35 to 1.45) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.21 (95% interval 3.05 to 3.38) over a baseline of 8.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1379.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-25: before 28% (3560 of 12552), after 29% (1554 of 5357)

## Leakage
- Signals with any linked tender: 7644. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 32559.

## Out of time
- cut 2022-05-25: before 28% (3560 of 12552), after 29% (1554 of 5357). Holds.

## Organisations
- 9199 organisations in the signals, 9199 found as buyers in the corpus (5967 exact name, 12 by name inside name, 0 by key words, 3220 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-21: Boucle Nord de Seine, Fourniture et livraison de sacs en papier pour déchets verts collectés sur le territoire de l'Établissement public territorial Boucle Nord de Seine | Estimated timing for further notices: Dans quatre années si toutes les reconductions sont effectuées. | parsed window 2025-02-21..2025-08-21 (relative (253574-2021). [source](https://ted.europa.eu/en/notice/-/detail/253574-2021)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-20.  
  **Happened** 2025-05-30, 1470 days later: EPT BOUCLE NORD DE SEINE, Fourniture et livraison de sacs en papier pour les déchets verts collectés sur le territoire de l'établissement public territorial Boucle Nord de Seine. [ted:349932-2025](https://ted.europa.eu/en/notice/-/detail/349932-2025)
- **Saw** 2022-01-19: ville de Lyon, fourniture de vaisselle et prestations associées pour la Ville de Lyon | Estimated timing for further notices: au plus tard dans 4 ans | parsed window 2025-10-19..2026-04-19 (relative) (28738-2022). [source](https://ted.europa.eu/en/notice/-/detail/28738-2022)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-04-18.  
  **Happened** 2026-04-02, 1534 days later: Ville de Lyon, Fourniture de vaisselle et prestations associées pour la Ville de Lyon et le CCAS de Lyon. [ted:227191-2026](https://ted.europa.eu/en/notice/-/detail/227191-2026)
- **Saw** 2022-04-08: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Ochrona osób i mienia w Samodzielnym Publicznym Wojewódzkim Szpitalu Zespolonym w Szczecinie w lokalizacjach przy: ul. Arkońskiej 4 (w tym lokalizacje | Estimated timing for further notices: 2025 r. | parsed window 2025-01-01..2025-12-31 (year) (185591-2022). [source](https://ted.europa.eu/en/notice/-/detail/185591-2022)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-04-09, 1097 days later: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Ochrona osób i mienia w SPWSZ w Szczecinie w lokalizacjach przy: ul. Arkońskiej 4 (w tym lokalizacje przy ul. Broniewskiego), ul. Sokołowskiego 11. [ted:230015-2025](https://ted.europa.eu/en/notice/-/detail/230015-2025)
- **Saw** 2022-10-10: ville de Saint-Maur-Des-Fossés, fourniture de pain frais, bio et de viennoiserie" pour la restauration municipale Lots 1 à 5 | Estimated timing for further notices: juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (552290-2022). [source](https://ted.europa.eu/en/notice/-/detail/552290-2022)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-07-20, 1379 days later: Ville de Saint-Maur-des-Fossés, Fourniture de denrées alimentaires pour la Ville de Saint-Maur-Des-Fossés. [ted:500086-2026](https://ted.europa.eu/en/notice/-/detail/500086-2026)
- **Saw** 2022-12-06: Szpital Specjalistyczny im. Edmunda Biernackiego, Sprzedaż i dostawa endoprotez dla potrzeb Oddziału Urazowo-Ortopedycznego Szpitala Specjalistycznego im. Edmunda Biernackiego w Mielcu | Estimated timing for further notices: październik 2025r. | parsed window 2025-10-01..2025-10-31 (month) (678429-2022). [source](https://ted.europa.eu/en/notice/-/detail/678429-2022)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-09-05, 1004 days later: Szpital Specjalistyczny im. Edmunda Biernackiego Mielcu, Sprzedaż i dostawa aparatury medycznej dla potrzeb Szpitala Specjalistycznego im. Edmunda Biernackiego w Mielcu. [ted:581073-2025](https://ted.europa.eu/en/notice/-/detail/581073-2025)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-06-30 Siresco (327952-2021); 2022-02-09 domaine de Chantilly - fondation d'aum (71865-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
