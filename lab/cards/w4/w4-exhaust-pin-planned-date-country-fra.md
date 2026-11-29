# PROVEN: TED prior notices with a planned date: FRA

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 744 in the file, 657 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 496 of 657 (95% interval 72% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 75%; n=657) |
| Baseline 2: matched organisations without the signal | 18% (715 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.64 (95% interval 1.50 to 1.81) |
| Lift over matched organisations | 4.15 (95% interval 3.51 to 4.91) |
| Lead time (signal to tender) | median 43.0 days; middle half 19.0 to 88.0; 63% at least 30 days ahead (n=496) |
| Real tenders in scope | 25008; caught 1007 (4.0%); missed 24001 |
| Of those in Viran's dataset | 114 in scope, 11 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 685 | 63% (431) | 3.1% (769 of 25008) | 1.58 |
| balanced | 90 | 657 | 75% (496) | 4.0% (1007 of 25008) | 1.64 |
| wide | 270 | 528 | 81% (429) | 5.2% (1299 of 25008) | 1.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 657 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 72% to 79% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.64 (95% interval 1.50 to 1.81) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.15 (95% interval 3.51 to 4.91) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-12: before 72% (333 of 460), after 83% (163 of 197)

## Leakage
- Signals with any linked tender: 575. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 44 (8.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 744.

## Out of time
- cut 2025-09-12: before 72% (333 of 460), after 83% (163 of 197). Holds.

## Organisations
- 344 organisations in the signals, 344 found as buyers in the corpus (186 exact name, 0 by name inside name, 0 by key words, 158 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-07: AUTOROUTES DU SUD DE LA FRANCE (ASF), France – Surface work for highways – Autoroute A7 - Entretien des chaussées sur diffuseurs | planned date of the contract notice (BT-127): 2024-11-12 | notice type pin-only (475445-2024). [source](https://ted.europa.eu/en/notice/-/detail/475445-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-02-10.  
  **Happened** 2024-09-19, 43 days later: AUTOROUTES DU SUD DE LA FRANCE (ASF), A62 – Section Langon/Marmande – Entretien des chaussées PK 36 à PK 63 – sens 2. [ted:562720-2024](https://ted.europa.eu/en/notice/-/detail/562720-2024)
- **Saw** 2024-11-20: SANEF, France – Bridge renewal construction work – Sanef -Réseau Nord-Côte d'Opale- Travaux de réfection d'ouvrages d'art - 2025 | planned date of the contract notice (BT-127): 2025-02-10 | notice type pin-only (708431-2024). [source](https://ted.europa.eu/en/notice/-/detail/708431-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-11.  
  **Happened** 2024-11-27, 7 days later: SANEF, Sanef - Contrat de plan 2023/2026 -
Extension des places de parking Poids Lourds - Sanef Nord. [ted:722747-2024](https://ted.europa.eu/en/notice/-/detail/722747-2024)
- **Saw** 2024-11-22: COFIROUTE, France – Engineering works and construction works – Autoroute A10-A71 – Renforcement de 2 buses métalliques | planned date of the contract notice (BT-127): 2025-04-29 | notice type pin-only (715016-2024). [source](https://ted.europa.eu/en/notice/-/detail/715016-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-07-28.  
  **Happened** 2025-02-18, 88 days later: COFIROUTE, Travaux de rénovation de ponts – Vérinage étanchéités PI / PS Autoroute A10 Sud–(A10PI242/10, A10PS198/28 et A10PS209/7). [ted:107417-2025](https://ted.europa.eu/en/notice/-/detail/107417-2025)
- **Saw** 2025-01-16: AUTOROUTES DU SUD DE LA FRANCE (ASF), France – Surface work for highways – Autoroute A83 – Section Montaigu/St Hermine – Entretien des chaussées | planned date of the contract notice (BT-127): 2025-04-30 | notice type pin-only (30467-2025). [source](https://ted.europa.eu/en/notice/-/detail/30467-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-07-29.  
  **Happened** 2025-02-04, 19 days later: AUTOROUTES DU SUD DE LA FRANCE (ASF), Création d’un poste de refoulement des eaux usées et son réseau de refoulement. [ted:74500-2025](https://ted.europa.eu/en/notice/-/detail/74500-2025)
- **Saw** 2026-03-31: Ile de France Mobilités, France – Public road transport services – Avis de préinformation relatif à la concession de service public pour l'exploitation de lignes de bus desservant l'agglomération Coeur d'Essonne (DSP25) | planned date of the contract notice (BT-127): 2026-07-01 | notice type pin-only (221247-2026). [source](https://ted.europa.eu/en/notice/-/detail/221247-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-09-29.  
  **Happened** 2026-08-06, 128 days later: Ile de France Mobilités, Études de faisabilité pour le développement de nouveaux centres opérationnels bus. [ted:546882-2026](https://ted.europa.eu/en/notice/-/detail/546882-2026)

Signals with no tender (false alarms): 2024-01-24 SIVAP (49127-2024); 2024-09-30 Ville du Taillan Médoc (584487-2024); 2025-06-20 COMMUNE DU LORRAIN (399538-2025).
Tenders with no signal (misses): [ted:824803-2026](https://ted.europa.eu/en/notice/-/detail/824803-2026) 2026-11-27; [ted:824821-2026](https://ted.europa.eu/en/notice/-/detail/824821-2026) 2026-11-27; [ted:824835-2026](https://ted.europa.eu/en/notice/-/detail/824835-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
