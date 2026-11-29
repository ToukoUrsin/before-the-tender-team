# PROVEN: TED next-notice field, all sectors and countries, 2021 to 2026 (same 8-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50160 in the file, 34942 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 13709 of 34942 (95% interval 39% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 39%; n=34625) |
| Baseline 2: matched organisations without the signal | 7.4% (8979 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.60 (95% interval 1.57 to 1.64) |
| Lift over matched organisations | 5.32 (95% interval 5.12 to 5.54) |
| Lead time (signal to tender) | median 429.0 days; middle half 339.0 to 1057.0; 99% at least 30 days ahead (n=13709) |
| Real tenders in scope | 604502; caught 22535 (3.7%); missed 581967 |
| Of those in Viran's dataset | 3127 in scope, 72 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 36125 | 30% (11004) | 2.7% (16396 of 604502) | 1.63 |
| balanced | 90 | 34942 | 39% (13709) | 3.7% (22535 of 604502) | 1.60 |
| wide | 270 | 28357 | 52% (14856) | 5.3% (31909 of 604502) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34942 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 39% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.60 (95% interval 1.57 to 1.64) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.32 (95% interval 5.12 to 5.54) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 429.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-24: before 36% (8698 of 24495), after 48% (5011 of 10447)

## Leakage
- Signals with any linked tender: 18214. Tender on or before the signal (and none after): 13. Same procedure as the signal: 16. Share not ahead: 0.1%.
- Hits inside 7 days: 34 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 50160.

## Out of time
- cut 2022-10-24: before 36% (8698 of 24495), after 48% (5011 of 10447). Holds.

## Organisations
- 14005 organisations in the signals, 14005 found as buyers in the corpus (8121 exact name, 16 by name inside name, 2 by key words, 5866 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-05: Département de Mayotte, Prestations de nettoyages des rampes d'accostage en béton de la barge | Estimated timing for further notices: Avril 2022. | parsed window 2022-04-01..2022-04-30 (month) (225197-2021). [source](https://ted.europa.eu/en/notice/-/detail/225197-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2022-07-14.  
  **Happened** 2022-07-08, 429 days later: département de Mayotte, prestations de nettoyages des sites du departement de mayotte. [ted:369772-2022](https://ted.europa.eu/en/notice/-/detail/369772-2022)
- **Saw** 2021-06-28: Ville de Saint-Maur-des-Fossés, Réservation de places au sein d'établissements d'accueil de jeunes enfants privés — lots 1 et 2 | Estimated timing for further notices: Juin 2025. | parsed window 2025-06-01..2025-06-30 (month) (323670-2021). [source](https://ted.europa.eu/en/notice/-/detail/323670-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2025-09-13.  
  **Happened** 2025-06-20, 1453 days later: Ville de Saint-Maur-des-Fossés, Réservation de places au sein d'un établissement d'accueil privé de jeunes enfants
Lot 1 : dans le quartier Saint-Maur-Créteil ;
lot 2 : dans le quartier Adamville ;
lot 3 : dans le quartier La Varenne. [ted:400747-2025](https://ted.europa.eu/en/notice/-/detail/400747-2025)
- **Saw** 2022-07-06: ght Savoie-Belley, fournitures de Dispositifs Médicaux consommables de Dialyse 2023-2025 | Estimated timing for further notices: la prochaine publication se fera courant 2025 | parsed window 2025-01-01..2025-12-31 (year) (364088-2022). [source](https://ted.europa.eu/en/notice/-/detail/364088-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-05-28, 1057 days later: GHT Savoie Belley - CH Métropole Savoie, Fournitures de Dispositifs Médicaux Consommables de Dialyse 2026-2028. [ted:346066-2025](https://ted.europa.eu/en/notice/-/detail/346066-2025)
- **Saw** 2022-12-16: Gmina Miasto Tychy - Miejski Zarząd Ulic i Mostów, Letnie utrzymanie czystości na terenie miasta Tychy w 2023 roku | Estimated timing for further notices: IV kwartał 2023 | parsed window 2023-10-01..2023-12-31 (quarter) (698661-2022). [source](https://ted.europa.eu/en/notice/-/detail/698661-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-08-25, 252 days later: Miejski Zarząd Ulic i Mostów, „Zimowe utrzymanie jezdni ulic na terenie miasta Chorzowa”. [ted:512033-2023](https://ted.europa.eu/en/notice/-/detail/512033-2023)
- **Saw** 2023-10-24: Miasto Obrzycko, Odbiór i transport oraz zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych na terenie Miasta Obrzycko w okresie od 1 styc | Estimated timing for further notices: Przewidywany termin publikacji kolejnych ogłoszeń :październik 2024 r. | parsed window 2024-10-01..2024-10-31 (643427-2023). [source](https://ted.europa.eu/en/notice/-/detail/643427-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2025-01-14.  
  **Happened** 2024-09-27, 339 days later: Miasto Obrzycko, Odbiór i transport oraz zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych na terenie Miasta Obrzycko w okresie od 01 stycznia 2025 r. do 31.12.2025 r.. [ted:583538-2024](https://ted.europa.eu/en/notice/-/detail/583538-2024)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-04-02 SMEA31 (166564-2021); 2022-02-18 PUBLIC SÉNAT (89436-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
