# PARTIAL: Italy: several project codes for one large device type registered by the health bodies of one region (PNRR M6C2 1.1.2, early 2022) -> open tender for that device type by a buyer of the region

**Idea.** When the health bodies of one region register project codes to replace old scanners or linear accelerators of one type, the region's purchasing agency or one of those bodies publishes an open tender for that device type on TED.
**Rule.** If the health bodies of an Italian region register project codes to replace large devices of one type, expect a call for tenders on TED (medical equipment, CPV 331) naming that device type by the region's purchasing body or one of those health bodies within 540 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip), grouped by region and device type

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.22 (95% interval 1.12 to 4.41) over a baseline of 7.3%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-05-20: before 17% (23 of 137), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 138 in the file, 138 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 23 of 138 (95% interval 11% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.3% (organisation level; after the signal: 17%; n=138) |
| Baseline 2: matched organisations without the signal | 3.9% (34 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 2.22 (95% interval 1.12 to 4.41) |
| Lift over matched organisations | 3.98 (95% interval 1.67 to 9.52) |
| Lead time (signal to tender) | median 159.0 days; middle half 51.0 to 224.0; 78% at least 30 days ahead (n=23) |
| Real tenders in scope | 2360; caught 29 (1.2%); missed 2331 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 138 | 15% (21) | 1.1% (25 of 2360) | 2.53 |
| balanced | 540 | 138 | 17% (23) | 1.2% (29 of 2360) | 2.22 |
| wide | 1095 | 137 | 22% (30) | 1.7% (41 of 2360) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 138 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 11% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.22 (95% interval 1.12 to 4.41) over a baseline of 7.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.98 (95% interval 1.67 to 9.52) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 159.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-05-20: before 17% (23 of 137), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-05-20: before 17% (23 of 137), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: Intercent-ER, 9 project codes for angiography system registered by 5 health bodies of Emilia-Romagna (first public 2022-05-20, half public by 2022-05-20, last 2022-05-20); planned cost EUR 4,350,000. [source](https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data)  
  **Predicted** If the health bodies of an Italian region register project codes to replace large devices of one type, expect a call for tenders on TED (medical equipment, CPV 331) naming that device type by the region's purchasing body or one of those health bodies within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-10-26, 159 days later: Intercent-ER – Agenzia regionale per lo sviluppo dei mercati telematici, Procedura aperta per l’affidamento della fornitura in acquisto di Angiografi per le Aziende Sanitarie della Regione Emilia-Romagna per l’intervento relativo al PNRR M6C2 1.1. [ted:590004-2022](https://ted.europa.eu/en/notice/-/detail/590004-2022)
- **Saw** 2022-05-20: Intercent-ER, 30 project codes for CT scanner registered by 9 health bodies of Emilia-Romagna (first public 2022-05-20, half public by 2022-05-20, last 2022-05-20); planned cost EUR 17,907,905. [source](https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data)  
  **Predicted** If the health bodies of an Italian region register project codes to replace large devices of one type, expect a call for tenders on TED (medical equipment, CPV 331) naming that device type by the region's purchasing body or one of those health bodies within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-07-08, 49 days later: Intercent-ER – Agenzia regionale per lo sviluppo dei mercati telematici, Procedura aperta per l’affidamento della fornitura in in acquisto di tomografi computerizzati 128 slice per le Aziende Sanitarie della Regione Emilia-Romagna per l’intervento relativo al PNRR M6C2 1.1. [ted:367721-2022](https://ted.europa.eu/en/notice/-/detail/367721-2022)
- **Saw** 2022-05-20: Regione Liguria - Stazione Unica Appaltante Regionale, 4 project codes for MRI scanner registered by 4 health bodies of Liguria (first public 2022-05-20, half public by 2022-05-20, last 2022-05-20); planned cost EUR 3,954,269. [source](https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data)  
  **Predicted** If the health bodies of an Italian region register project codes to replace large devices of one type, expect a call for tenders on TED (medical equipment, CPV 331) naming that device type by the region's purchasing body or one of those health bodies within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-12-23, 217 days later: Regione Liguria - Stazione Unica Appaltante Regionale S.U.A.R. - Sede legale Via Fieschi 15 - 16121 Genova, “Fornitura e posa in opera di una RM a 1,5T presso il pad. IST SUD piano fondi dell'IRCCS Ospedale Policlinico San Martino”. [ted:717737-2022](https://ted.europa.eu/en/notice/-/detail/717737-2022)
- **Saw** 2022-05-20: Regione Lazio - Direzione Regionale Centrale Acquisti, 21 project codes for angiography system registered by 9 health bodies of Lazio (first public 2022-05-20, half public by 2022-05-20, last 2022-05-20); planned cost EUR 12,943,862. [source](https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data)  
  **Predicted** If the health bodies of an Italian region register project codes to replace large devices of one type, expect a call for tenders on TED (medical equipment, CPV 331) naming that device type by the region's purchasing body or one of those health bodies within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-06-03, 14 days later: Azienda Ospedaliera San Camillo Forlanini, fornitura di n.1 impianto angiografico biplanare per diagnostica e procedure interventistiche in ambito neuroradiologico. [ted:296923-2022](https://ted.europa.eu/en/notice/-/detail/296923-2022)
- **Saw** 2022-05-20: Regione Siciliana - Centrale Unica di Committenza, 56 project codes for mammography unit registered by 15 health bodies of Sicilia (first public 2022-05-20, half public by 2022-05-20, last 2022-05-20); planned cost EUR 16,900,000. [source](https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data)  
  **Predicted** If the health bodies of an Italian region register project codes to replace large devices of one type, expect a call for tenders on TED (medical equipment, CPV 331) naming that device type by the region's purchasing body or one of those health bodies within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-04-07, 322 days later: AZIENDA SANITARIA PROVINCIALE - RAGUSA, Fornitura di un Mammografo Digitale 2D/3D con stereotassi TOMO e CESM guidata, da destinare all’UOSD di Screening mammografico e diagnostica senologica dell’A.S.P. di Ragusa. [ted:205937-2023](https://ted.europa.eu/en/notice/-/detail/205937-2023)

Signals with no tender (false alarms): 2022-05-20 ARIC Agenzia Regionale di Informatica e Committenza; 2022-05-20 Regione Liguria - Stazione Unica Appaltante Regionale; 2022-05-20 ARES Sardegna.
Tenders with no signal (misses): [ted:827633-2026](https://ted.europa.eu/en/notice/-/detail/827633-2026) 2026-11-27; [ted:818863-2026](https://ted.europa.eu/en/notice/-/detail/818863-2026) 2026-11-25; [ted:816567-2026](https://ted.europa.eu/en/notice/-/detail/816567-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
