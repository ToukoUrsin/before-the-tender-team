# DEAD: Contract end date, contracts with option periods, counted from the base end

**Idea.** The end date predicts the re-tender; option periods move it. This card isolates one case.
**Rule.** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.98 to 1.14, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 5000 in the file, 2311 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 894 of 2311 (95% interval 37% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 39%; n=2311) |
| Baseline 2: matched organisations without the signal | 15% (5998 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.06 (95% interval 0.98 to 1.14) |
| Lift over matched organisations | 2.65 (95% interval 2.37 to 2.96) |
| Lead time (signal to tender) | median 197.0 days; middle half 70.0 to 364.0; 86% at least 30 days ahead (n=894) |
| Real tenders in scope | 251001; caught 9022 (3.6%); missed 241979 |
| Of those in Viran's dataset | 2741 in scope, 189 caught |

## What to tune: how far around the end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-180, 60] | 2508 | 32% (794) | 2.2% (5429 of 251001) | 1.07 |
| balanced | 90 | 2311 | 39% (894) | 3.6% (9022 of 251001) | 1.06 |
| wide | [-540, 180] | 1746 | 43% (745) | 4.6% (11543 of 251001) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2311 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 37% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.98 to 1.14) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.65 (95% interval 2.37 to 2.96) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 197.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-25: before 39% (639 of 1621), after 37% (255 of 690)

## Leakage
- Signals with any linked tender: 3555. Tender on or before the signal (and none after): 1631. Same procedure as the signal: 2. Share not ahead: 0%.
- Hits inside 7 days: 35 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 5000.

## Out of time
- cut 2025-03-25: before 39% (639 of 1621), after 37% (255 of 690). Holds.

## Organisations
- 2895 organisations in the signals, 2895 found as buyers in the corpus (2895 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-17: SYKEHUSINNKJØP HF, Award notice: Reagents for quantitative determination of cytomeg virus (CMV) DNA and Epstein-Barr virus (EBV) DNA for delivery to Hels. Term 24 months, ends 2026-04-15; renewals allowed (up to 2).. [source](https://ted.europa.eu/en/notice/-/detail/227285-2024)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored). Window closes 2026-07-14.  
  **Happened** 2025-04-16, 364 days later: SYKEHUSINNKJØP HF, LC-MS/MS analysis system for The Hospital in Vestfold.. [ted:247825-2025](https://ted.europa.eu/en/notice/-/detail/247825-2025)
- **Saw** 2024-09-20: Gmina Miasto Stargard, Award notice: Opracowanie dokumentacji projektowo-kosztorysowej rozbudowy i przebudowy przestrzeni Centrum Miasta w Stargardzie. Term 20 months, ends 2026-05-19; renewals allowed (up to 1).. [source](https://ted.europa.eu/en/notice/-/detail/566499-2024)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored). Window closes 2026-08-17.  
  **Happened** 2026-03-09, 535 days later: Gmina Miasto Stargard, KONKURS OGRANICZONY, JEDNOETAPOWY, REALIZACYJNY NA OPRACOWANIE KONCEPCJI URBANISTYCZNO-ARCHITEKTONICZNEJ BUDOWY OGÓLNOKSZTAŁCĄCEJ SZKOŁY MUZYCZNEJ I STOPNIA I SALI KONCERTOWEJ PRZY UL. WŁOSIENNICZEJ W STARGARDZIE. [ted:161855-2026](https://ted.europa.eu/en/notice/-/detail/161855-2026)
- **Saw** 2024-11-07: SPMS - Serviços Partilhados do Ministério da Saúde, E. P. E., Award notice: (DAG) aquisição de Serviços de Transformação Digital, Migração de Dados e Ativação da SUITE HOSPITALAR (PRR) [20240334]. Term 12 months, ends 2025-10-31; renewals allowed (up to 2).. [source](https://ted.europa.eu/en/notice/-/detail/677232-2024)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored). Window closes 2026-01-29.  
  **Happened** 2024-11-26, 19 days later: SPMS - Serviços Partilhados do Ministério da Saúde, E. P. E., (DAG) aquisição de serviços de manutenção corretiva do sistema integrado de informação hospitalar (SONHO) [20240300]. [ted:721228-2024](https://ted.europa.eu/en/notice/-/detail/721228-2024)
- **Saw** 2025-04-03: Büntetés-végrehajtás Országos Parancsnoksága, Award notice: Élelmiszer beszerzése Fővárosi BV Intézet részére. Term 12 months, ends 2026-03-12; renewals allowed (up to 1).. [source](https://ted.europa.eu/en/notice/-/detail/213740-2025)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored). Window closes 2026-06-10.  
  **Happened** 2025-10-17, 197 days later: Büntetés-végrehajtás Országos Parancsnoksága, Pékáru és sertés termékek besz. III. Agglo részére. [ted:685931-2025](https://ted.europa.eu/en/notice/-/detail/685931-2025)
- **Saw** 2025-07-04: Département de la Seine-Maritime, Award notice: Études d'infrastructures - études de réhabilitation pour ouvrages non courants, études de réhabilitation pour ponceaux e. Term 12 months, ends 2026-07-03; renewals allowed (up to 3).. [source](https://ted.europa.eu/en/notice/-/detail/433881-2025)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the base end date (options ignored). Window closes 2026-10-01.  
  **Happened** 2025-09-12, 70 days later: Département de la Seine-Maritime, Assistance à Maîtrise d'ouvrage pour des études de diagnostic, programmation et estimation financière. [ted:597001-2025](https://ted.europa.eu/en/notice/-/detail/597001-2025)

Signals with no tender (false alarms): 2025-02-14 Terézvárosi Foglalkoztatást Elősegítő Nonprofit Korlátolt Felelősségű Társaság; 2025-05-22 Conseil départemental d'Eure-et-Loir; 2024-08-29 Landskrona kommun.
Tenders with no signal (misses): [ted:824577-2026](https://ted.europa.eu/en/notice/-/detail/824577-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824589-2026](https://ted.europa.eu/en/notice/-/detail/824589-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
