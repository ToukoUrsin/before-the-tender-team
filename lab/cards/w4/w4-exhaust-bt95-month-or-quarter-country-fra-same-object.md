# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in FRA (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 9.9% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 8661 in the file, 4694 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 505 of 4694 (95% interval 9.9% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.7% (organisation level; after the signal: 11%; n=4694) |
| Baseline 2: matched organisations without the signal | 0.1% (1269 control organisations) |
| Same organisations, same length of time just before the signal | 6.7% |
| Lift over random days | 2.91 (95% interval 2.46 to 3.44) |
| Lift over matched organisations | 67.40 (95% interval 32.81 to 138.45) |
| Lead time (signal to tender) | median 1418.0 days; middle half 1093.0 to 1471.0; 100% at least 30 days ahead (n=505) |
| Real tenders in scope | 133220; caught 637 (0.5%); missed 132583 |
| Of those in Viran's dataset | 330 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 5154 | 7.6% (391) | 0.3% (442 of 133220) | 2.99 |
| balanced | 90 | 4694 | 11% (505) | 0.5% (637 of 133220) | 2.91 |
| wide | 270 | 3694 | 15% (547) | 0.7% (894 of 133220) | 2.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4694 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.9% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.91 (95% interval 2.46 to 3.44) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 67.40 (95% interval 32.81 to 138.45) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1418.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-16: before 11% (377 of 3288), after 9.1% (128 of 1406)

## Leakage
- Signals with any linked tender: 802. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8661.

## Out of time
- cut 2022-05-16: before 11% (377 of 3288), after 9.1% (128 of 1406). Holds.

## Organisations
- 2968 organisations in the signals, 2968 found as buyers in the corpus (1976 exact name, 0 by name inside name, 0 by key words, 992 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-12: Sieeen, Traitement des déchets ménagers et assimilés | Estimated timing for further notices: Novembre 2023. | parsed window 2023-11-01..2023-11-30 (month) (11753-2021). [source](https://ted.europa.eu/en/notice/-/detail/11753-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2024-01-10, 1093 days later: sieeen, traitement des déchets ménagers et assimilés. [ted:15191-2024](https://ted.europa.eu/en/notice/-/detail/15191-2024)
- **Saw** 2022-01-25: chu de bordeaux, dispositifs médicaux stériles Hémodynamique Pédiatrique pour service de cardiologie interventionnelle 2ème partie au profit du Groupement Régional de  | Estimated timing for further notices: 1er trimestre 2023 | parsed window 2023-01-01..2023-03-31 (quarter) (40224-2022). [source](https://ted.europa.eu/en/notice/-/detail/40224-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-05-15.  
  **Happened** 2023-03-24, 423 days later: chu de bordeaux, dispositifs médicaux stériles radiovasculaires avec mise à disposition d'équipement au profit du groupement régional de commandes. [ted:175312-2023](https://ted.europa.eu/en/notice/-/detail/175312-2023)
- **Saw** 2022-03-23: commune de saint amand montrond, transport ponctuel de personnes | Estimated timing for further notices: 1er trimestre 2026 | parsed window 2026-01-01..2026-03-31 (quarter) (152446-2022). [source](https://ted.europa.eu/en/notice/-/detail/152446-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-05-15.  
  **Happened** 2026-05-13, 1512 days later: Mairie de Saint Amand Montrond, Transports régulier et ponctuel de personnes. [ted:328829-2026](https://ted.europa.eu/en/notice/-/detail/328829-2026)
- **Saw** 2022-04-15: bordeaux Métropole, accord-Cadre travaux d'entretien et d'aménagement | Estimated timing for further notices: 04/2026 | parsed window 2026-04-01..2026-04-30 (month) (197758-2022). [source](https://ted.europa.eu/en/notice/-/detail/197758-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-03-03, 1418 days later: Bordeaux Métropole, Accord-cadre travaux d'entretien, d'aménagement et de mise en conformité de bâtiments. [ted:147035-2026](https://ted.europa.eu/en/notice/-/detail/147035-2026)
- **Saw** 2022-06-22: ville de strasbourg, travaux d'électricité en maintenance corrective et pour des interventions ponctuelles dans le cadre d'opérations de la Ville de Strasbourg, de l'eurom | Estimated timing for further notices: juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (334221-2022). [source](https://ted.europa.eu/en/notice/-/detail/334221-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-07-02, 1471 days later: Ville de Strasbourg, Accord-cadre de travaux d'électricité en maintenance corrective et pour des interventions ponctuelles dans le cadre d'opérations de la Ville de Strasbourg, de l'Eurométropole de Strasbourg et de l'OND. [ted:455972-2026](https://ted.europa.eu/en/notice/-/detail/455972-2026)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2021-06-11 IMSA (292993-2021); 2022-02-04 departement des pyrenees-orientales (62766-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824757-2026](https://ted.europa.eu/en/notice/-/detail/824757-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
