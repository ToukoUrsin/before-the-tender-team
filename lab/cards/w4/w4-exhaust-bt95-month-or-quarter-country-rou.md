# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in ROU

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.26 (95% interval 1.00 to 1.58) over a baseline of 42%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 187 in the file, 172 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 90 of 172 (95% interval 45% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 52%; n=172) |
| Baseline 2: matched organisations without the signal | 15% (195 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.26 (95% interval 1.00 to 1.58) |
| Lift over matched organisations | 3.34 (95% interval 2.30 to 4.85) |
| Lead time (signal to tender) | median 380.0 days; middle half 325.5 to 884.2; 100% at least 30 days ahead (n=90) |
| Real tenders in scope | 3134; caught 161 (5.1%); missed 2973 |
| Of those in Viran's dataset | 22 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 174 | 39% (67) | 3.7% (116 of 3134) | 1.16 |
| balanced | 90 | 172 | 52% (90) | 5.1% (161 of 3134) | 1.26 |
| wide | 270 | 159 | 71% (113) | 7.8% (244 of 3134) | 1.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 172 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 45% to 60% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.26 (95% interval 1.00 to 1.58) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.34 (95% interval 2.30 to 4.85) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 380.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-16: before 52% (62 of 120), after 54% (28 of 52)

## Leakage
- Signals with any linked tender: 136. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 187.

## Out of time
- cut 2022-12-16: before 52% (62 of 120), after 54% (28 of 52). Holds.

## Organisations
- 66 organisations in the signals, 66 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 63 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-10: Baza de Aprovizionare, Gospodărire și Reparații, Furnizare conserve de legume în apă sau bulion | Estimated timing for further notices: August 2023 | parsed window 2023-08-01..2023-08-31 (month) (232535-2021). [source](https://ted.europa.eu/en/notice/-/detail/232535-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-09-27, 870 days later: BAZA DE APROVIZIONARE, GOSPODARIRE SI REPARATII, Conserve de legume in apa sau bulion pentru 24 luni. [ted:581174-2023](https://ted.europa.eu/en/notice/-/detail/581174-2023)
- **Saw** 2021-05-21: Spitalul Clinic de Urgență București, Furnizare medicamente 32 de loturi | Estimated timing for further notices: 13.05.2025 | parsed window 2025-05-13..2025-05-13 (date) (253997-2021). [source](https://ted.europa.eu/en/notice/-/detail/253997-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-11.  
  **Happened** 2025-02-17, 1368 days later: Spitalul Clinic de Urgenta Bucuresti, FURNIZARE MEDICAMENTE 7 LOTURI. [ted:105760-2025](https://ted.europa.eu/en/notice/-/detail/105760-2025)
- **Saw** 2022-03-25: REGIA AUTONOMA DE ADMINISTRARE A DOMENIULUI PUBLIC SI A FONDULUI LOCATIV R.A. CRAIOVA, Acord cadru furnizare vopsea pentru marcaj rutier culoare alb monocomponenta + diluant compatibil -LOT 1, Vopsea de marcaj diverse RAL-uri + diluant c | Estimated timing for further notices: Ianuarie 2023 | parsed window 2023-01-01..2023-01-31 (month) (155165-2022). [source](https://ted.europa.eu/en/notice/-/detail/155165-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-04-16.  
  **Happened** 2023-02-13, 325 days later: REGIA AUTONOMA DE ADMINISTRARE A DOMENIULUI PUBLIC SI A FONDULUI LOCATIV R.A. CRAIOVA, Acord cadru furnizare vopsea pentru marcaj rutier culoare alb monocomponenta + diluant compatibil -LOT 1, Vopsea de marcaj diverse RAL-uri + diluant compatibil - LOT 2, Microbile de sticla reflective - LOT 3. [ted:89449-2023](https://ted.europa.eu/en/notice/-/detail/89449-2023)
- **Saw** 2022-07-18: REGIA AUTONOMA DE ADMINISTRARE A DOMENIULUI PUBLIC SI A FONDULUI LOCATIV R.A. CRAIOVA, Acord cadru de furnizare - Achizitie carburant auto (benzina fara Pb COR min 95 si motorina EURO5) pe baza de carduri de credit | Estimated timing for further notices: IULIE 2023 | parsed window 2023-07-01..2023-07-31 (month) (388366-2022). [source](https://ted.europa.eu/en/notice/-/detail/388366-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-10-14.  
  **Happened** 2023-08-01, 379 days later: REGIA AUTONOMA DE ADMINISTRARE A DOMENIULUI PUBLIC SI A FONDULUI LOCATIV R.A. CRAIOVA, Acord cadru de furnizare -  Achizitie carburant auto (benzina fara Pb COR min 95 si motorina EURO5)  pe baza de carduri de credit. [ted:466636-2023](https://ted.europa.eu/en/notice/-/detail/466636-2023)
- **Saw** 2023-08-08: SERVICIUL DE AMBULANTA BUCURESTI-ILFOV, Achizitie de Materiale Sanitare | Estimated timing for further notices: Ianuarie 2024 | parsed window 2024-01-01..2024-01-31 (month) (483266-2023). [source](https://ted.europa.eu/en/notice/-/detail/483266-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-04-15.  
  **Happened** 2024-03-20, 225 days later: SERVICIUL DE AMBULANTA BUCURESTI-ILFOV, Furnizare materiale sanitare. [ted:168415-2024](https://ted.europa.eu/en/notice/-/detail/168415-2024)

Signals with no tender (false alarms): 2023-01-24 Regia Publica Locala a Padurilor Piatra Craiului R.A. (47873-2023); 2021-03-29 Serviciul de Ambulanță Bucureşti-Ilfov (154876-2021); 2022-02-09 SOCIETATEA DE TRANSPORT PUBLIC TIMISOARA S.A. (72600-2022).
Tenders with no signal (misses): [ted:827415-2026](https://ted.europa.eu/en/notice/-/detail/827415-2026) 2026-11-27; [ted:827575-2026](https://ted.europa.eu/en/notice/-/detail/827575-2026) 2026-11-27; [ted:821898-2026](https://ted.europa.eu/en/notice/-/detail/821898-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
