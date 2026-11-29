# PARTIAL: Italy: health ministry recovery-plan research project codes, then any recorded purchase quoting the code (direct awards included)

**Idea.** Same signal, wider outcome: any procurement record that quotes the code, including direct awards and negotiated procedures without a published call. These are small purchases (median about 10,000 EUR) that a supplier wins by being known to the project team, not by answering a tender.
**Rule.** If the Italian health ministry funds a research project code in a published ranking, expect a procurement record (competitive procedure or direct award) quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero della Salute: rankings of the two recovery-plan calls for biomedical research projects (2022 and 2023)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 560 in the file, 560 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 184 of 560 (95% interval 29% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 263 codes ever seen in a notice |
| Lead time (signal to tender) | median 472.5 days; middle half 368.0 to 576.5; 100% at least 30 days ahead (n=184) |
| Real tenders in scope | 69878; caught 548 (0.8%); missed 69330 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 560 | 8.0% (45) | 0.2% (112 of 69878) | n/a |
| balanced | 730 | 560 | 33% (184) | 0.8% (548 of 69878) | n/a |
| wide | 1095 | 226 | 62% (141) | 1.3% (889 of 69878) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 560 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 29% to 37% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 263 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 472.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-31: before 31% (70 of 226), after 34% (114 of 334)

## Leakage
- Signals with any linked tender: 263. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 263; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-31: before 31% (70 of 226), after 34% (114 of 334). Holds.

## Organisations
- 127 organisations in the signals, 101 found as buyers in the corpus (89 exact name, 7 by name inside name, 5 by key words, 0 by national id); 26 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-31: AZIENDA OSPEDALIERO-UNIVERSITARIA - SUN, Health ministry recovery-plan research call, first call (2022), ranking rare diseases: project PNRR-MR1-2022-12376412 funded (rank 30) (PNRR-MR1-2022-12376412). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_295_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a procurement record (competitive procedure or direct award) quoting that code within 1095 days. Window closes 2024-10-30.  
  **Happened** 2024-05-29, 576 days later: AZIENDA OSPEDALIERO-UNIVERSITARIA - SUN, FORNITURA DI REAGENTI PER LO SVOLGIMENTO DEL PROGETTO PNRR: REDUCING THE ECONOMIC AND SOCIAL BURDEN OF UNDIAGNOSED GENETIC DISEASES IN CHILDREN: SPEEDING UP AND STANDARDIZATION OF THE DIAGNOSTIC ALGORITHMS THROUGH INTERNATIONAL GENOMICS AND PHENOTYPING PROTOCOLS PNRR-MR1-2022-12376412 CUP: I61H22000130001. [anac:B1E0658A59](https://dettaglio-cig.anticorruzione.it/cig/B1E0658A59)
- **Saw** 2022-10-31: AZIENDA OSPEDALIERO UNIVERSITARIA SAN GIOVANNI DI DIO E RUGGI D ARAGONA - SCUOLA MEDICA SALERNITANA, Health ministry recovery-plan research call, first call (2022), ranking chronic non-communicable diseases: project PNRR-MAD-2022-12376459 funded (rank 122) (PNRR-MAD-2022-12376459). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_295_3_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a procurement record (competitive procedure or direct award) quoting that code within 1095 days. Window closes 2024-10-30.  
  **Happened** 2024-07-17, 625 days later: AZIENDA OSPEDALIERO UNIVERSITARIA SAN GIOVANNI DI DIO E RUGGI D ARAGONA - SCUOLA MEDICA SALERNITANA, TRATTATIVA DIRETTA PER LA FORNITURA DI TEST PSICOMETRICO ADAPTIVE BEHAVIOR ASSESSMENT SYSTEM-SECOND EDITION 94495Q-ABAS-II-KIT, DA DESTINARE ALLA U.O.C. PSICHIATRIA, PROGETTO DI RICERCA PNRR-MAD-2022-12376459 FINANZIATO DALL'UNIONE EUROPEA NEXTGENERATIONEU PNRR M6C2 INVESTIMENTO 2.1 VALORIZZAZIONE E POTENZIAMENTO DELLA RICERCA BIOMEDICA DEL SSN DAL TITOLO REPROGRAMMING ENERGY HOMEOSTASIS IN OVERWEIGHT CHILDREN AND ADULTS TROUGH EXERCISE, COGNITIVE TRAINING AND SOCIAL INTERACTION CUP MASTER E83C22006030001 CUP SECONDARIO I53C22003300001.. [anac:B27CA69916](https://dettaglio-cig.anticorruzione.it/cig/B27CA69916)
- **Saw** 2024-04-05: AZIENDA OSPEDALIERA UNIVERSITARIA INTEGRATA ISTITUTI OSPITALIERI DI VERONA , Health ministry recovery-plan research call, second call (2023), ranking chronic diseases: diagnostic and therapeutic innovation: project PNRR-MCNT2-2023-12378295 funded (rank 29) (PNRR-MCNT2-2023-12378295). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a procurement record (competitive procedure or direct award) quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2025-07-21, 472 days later: AZIENDA OSPEDALIERO-UNIVERSITARIA OO.RR. FOGGIA, AFFIDAMENTO AI SENSI DELL'ART. 50, COMMA 1 LETT. B) DEL D. LGS. 36/2023 E S.M.I. PER LA FORNITURA DI REAGENTI OCCORRENTI ALLA S.C. DI EPATOLOGIA UNIVERSITARIA A VALERE SUI FONDI DEL PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR) - NEXT GENERATION EU – PNRR M6C2 - INVESTIMENTO 2.1 VALORIZZAZIONE E POTENZIAMENTO DELLA RICERCA BIOMEDICA DEL SSN. MALATTIE CRONICHE NON TRASMISSIBILI (MCNT2) AD ALTO IMPATTO SUI SISTEMI SANITARI E SOCIO-ASSISTENZIALI - CODICE PROGETTO PNRR-MCNT2-2023-12378295 DAL TITOLO CHARACTERIZATION OF CIRCULATING AND LIVERRESIDENT IMMUNE CELLS IN PATIENTS WITH NONALCOHOLIC FATTY LIVER DISEASE BY SPATIAL MULTIOMICS AS DIAGNOSTIC TOOL FOR DISEASE STAGING (IMMUNOMIC). CUP MASTER:. [anac:B7B3430AE2](https://dettaglio-cig.anticorruzione.it/cig/B7B3430AE2)
- **Saw** 2024-04-05: AZIENDA OSPEDALIERO UNIVERSITARIA SAN GIOVANNI DI DIO E RUGGI D ARAGONA - SCUOLA MEDICA SALERNITANA, Health ministry recovery-plan research call, second call (2023), ranking chronic diseases: diagnostic and therapeutic innovation: project PNRR-MCNT2-2023-12378074 funded (rank 141) (PNRR-MCNT2-2023-12378074). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a procurement record (competitive procedure or direct award) quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2025-04-08, 368 days later: AZIENDA OSPEDALIERO UNIVERSITARIA SAN GIOVANNI DI DIO E RUGGI D ARAGONA - SCUOLA MEDICA SALERNITANA, FORNITURA DI CONSUMABILI, DA DESTINARE ALLA U.O.C. GASTROENTEROLOGIA, DELL'A.O.U. SAN GIOVANNI DI DIO E RUGGI D'ARAGONA SALERNO, PER IL PROGETTO DI RICERCA PNRR MCNT2 2023 12378074 FINANZIATO DALL'UNIONE EUROPEA. NEXT GENERATION EU PNRR M6C2 INVESTIMENTO 2.1 VALORIZZAZIONE E POTENZIAMENTO DELLA RICERCA BIOMEDICA DEL SSN DAL TITOLO A MULTIOMIC APPROACH FOR DIAGNOSIS AND FOLLOW UP OF EOSINOPHILIC ESOPHAGITS: FROM BENCH TO BEDSIDE. CUP MASTER I53C23002680006. [anac:B6626C2B60](https://dettaglio-cig.anticorruzione.it/cig/B6626C2B60)
- **Saw** 2024-04-05: AZIENDA OSPEDALIERA UNIVERSITARIA G. MARTINO DI MESSINA, Health ministry recovery-plan research call, second call (2023), ranking rare diseases: project PNRR-MR1-2023-12377481 funded (rank 14) (PNRR-MR1-2023-12377481). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_3_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a procurement record (competitive procedure or direct award) quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2025-02-03, 304 days later: AZIENDA OSPEDALIERA UNIVERSITARIA G. MARTINO DI MESSINA, FORNITURA DI TESTS NEUROPSICOLOGICI NECESSARI E FUNZIONALI ALL'ESECUZIONE DEL PROGETTO DI RICERCA PNRR-MR1-2023-12377481 R.S. DOTT.SSA SPANÒ. [anac:B5726B95AF](https://dettaglio-cig.anticorruzione.it/cig/B5726B95AF)

Signals with no tender (false alarms): 2022-10-31 Regione Sicilia (PNRR-MAD-2022-12375656); 2022-10-31 AZIENDA OSPEDALIERA UNIVERSITARIA DI CATANIA (PNRR-MR1-2022-12376853); 2024-04-05 CARLO BESTA (PNRR-MCNT2-2023-12377336).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-health-research.jsonl (930 tenders). Thresholds: lab/bench.py, top of file.
