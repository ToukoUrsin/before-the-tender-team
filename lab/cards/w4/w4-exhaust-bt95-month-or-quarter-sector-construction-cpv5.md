# PARTIAL: TED next-notice field (day, month or quarter stated), sector construction (same 5-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.31 (95% interval 1.12 to 1.54) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1147 in the file, 669 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 237 of 669 (95% interval 32% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 35%; n=669) |
| Baseline 2: matched organisations without the signal | 13% (1573 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.31 (95% interval 1.12 to 1.54) |
| Lift over matched organisations | 2.81 (95% interval 2.25 to 3.52) |
| Lead time (signal to tender) | median 1219.0 days; middle half 624.0 to 1436.0; 100% at least 30 days ahead (n=237) |
| Real tenders in scope | 91494; caught 602 (0.7%); missed 90892 |
| Of those in Viran's dataset | 312 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 714 | 25% (182) | 0.4% (415 of 91494) | 1.19 |
| balanced | 90 | 669 | 35% (237) | 0.7% (602 of 91494) | 1.31 |
| wide | 270 | 537 | 46% (248) | 1.1% (1012 of 91494) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 669 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 32% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 1.12 to 1.54) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.81 (95% interval 2.25 to 3.52) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1219.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-28: before 36% (168 of 468), after 34% (69 of 201)

## Leakage
- Signals with any linked tender: 346. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1147.

## Out of time
- cut 2022-06-28: before 36% (168 of 468), after 34% (69 of 201). Holds.

## Organisations
- 659 organisations in the signals, 659 found as buyers in the corpus (451 exact name, 0 by name inside name, 0 by key words, 208 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-02: Hamburger Stadtentwässerung AöR – Vergabemanagement, Kleinvertrag Sielbau 2021-2023 (P-21/0501) | Estimated timing for further notices: Dezember 2022 | parsed window 2022-12-01..2022-12-31 (month) (51565-2021). [source](https://ted.europa.eu/en/notice/-/detail/51565-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2023-03-16.  
  **Happened** 2022-10-19, 624 days later: Hamburger Stadtentwässerung AöR - Vergabemanagement, Eiffestraße (S-04/0111). [ted:573689-2022](https://ted.europa.eu/en/notice/-/detail/573689-2022)
- **Saw** 2021-05-10: Département de l'Yonne, Prélèvements et analyses des eaux de captages prioritaires du Département de l'Yonne | Estimated timing for further notices: Mai 2025. | parsed window 2025-05-01..2025-05-31 (month) (233437-2021). [source](https://ted.europa.eu/en/notice/-/detail/233437-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-07-03, 1515 days later: Conseil départemental de l'Yonne, La présente consultation porte sur les prestations suivantes :
Prélèvements et analyses des eaux de captages prioritaires du Département de l'Yonne.. [ted:432729-2025](https://ted.europa.eu/en/notice/-/detail/432729-2025)
- **Saw** 2021-11-12: Landeshauptstadt München, Baureferat, Stadtgebiet München Nord, Unterhalt, Markierungsarbeiten, Weißmarkierung, Teil B; Vergabe-Nr.: T29c271621 | Estimated timing for further notices: 4. Quartal 2022 | parsed window 2022-10-01..2022-12-31 (quarter) (575845-2021). [source](https://ted.europa.eu/en/notice/-/detail/575845-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-09-14, 306 days later: Landeshauptstadt München, Baureferat, Markierungsarbeiten, Weißmarkierung. [ted:499810-2022](https://ted.europa.eu/en/notice/-/detail/499810-2022)
- **Saw** 2022-03-22: commune de cergy, accord-Cadre multi-attributaires relatif à la réalisation de travaux de voirie et de réseaux divers et à la réalisation de travaux paysagers pour la V | Estimated timing for further notices: mars 2026 | parsed window 2026-03-01..2026-03-31 (month) (148268-2022). [source](https://ted.europa.eu/en/notice/-/detail/148268-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-02-25, 1436 days later: Commune de Cergy, Travaux d’entretien de la voirie et des espaces publics de la ville de Cergy. [ted:132253-2026](https://ted.europa.eu/en/notice/-/detail/132253-2026)
- **Saw** 2023-02-07: Espaço Municipal - Renovação Urbana e Gestão do Patrimonio, E. M., S. A., BRIGADAS - AQUISIÇÃO DE SERVIÇOS PARA A EXECUÇÃO DE TRABALHOS DE CONSTRUÇÃO CIVIL, SOB GESTÃO DA ESPAÇO MUNICIPAL, E.M., S.A. | Estimated timing for further notices: abril de 2026 | parsed window 2026-04-01..2026-04-30 (month) (78065-2023). [source](https://ted.europa.eu/en/notice/-/detail/78065-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-06-10, 1219 days later: Espaço Municipal - Renovação Urbana e Gestão do Patrimonio, EM, SA, Aquisição de serviços para a execução de Trabalhos de Construção Civil, sob Gestão da Espaço Municipal, E.M., S.A.  3 Brigadas (1 ano).. [ted:396691-2026](https://ted.europa.eu/en/notice/-/detail/396691-2026)

Signals with no tender (false alarms): 2023-01-20 communauté de Communes flandre lys (40538-2023); 2021-05-31 MEDDTL (269944-2021); 2022-02-04 grand orly seine bievre (59580-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824710-2026](https://ted.europa.eu/en/notice/-/detail/824710-2026) 2026-11-27; [ted:824803-2026](https://ted.europa.eu/en/notice/-/detail/824803-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
