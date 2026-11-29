# PARTIAL: Italy: health ministry recovery-plan research project codes, then a competitive procedure quoting the code

**Idea.** The health ministry funds biomedical research projects of hospitals and research hospitals under a project code; the hospital quotes the code when it buys reagents, devices and services for the project.
**Rule.** If the Italian health ministry funds a research project code in a published ranking, expect a competitive procurement procedure quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero della Salute: rankings of the two recovery-plan calls for biomedical research projects (2022 and 2023)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (3.4%, 95% interval 2.2% to 5.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 560 in the file, 560 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.4%: 19 of 560 (95% interval 2.2% to 5.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 263 codes ever seen in a notice |
| Lead time (signal to tender) | median 360.0 days; middle half 354.0 to 453.5; 100% at least 30 days ahead (n=19) |
| Real tenders in scope | 69033; caught 70 (0.1%); missed 68963 |
| Of those in Viran's dataset | 414 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 560 | 1.8% (10) | 0.1% (51 of 69033) | n/a |
| balanced | 730 | 560 | 3.4% (19) | 0.1% (70 of 69033) | n/a |
| wide | 1095 | 226 | 5.3% (12) | 0.1% (88 of 69033) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 560 scoreable signals (need 30)
- FAIL **hit rate**: 3.4%, 95% interval 2.2% to 5.2% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 25 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 360.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-31: before 2.6% (6 of 226), after 3.9% (13 of 334)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 263; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 238.

## Out of time
- cut 2022-10-31: before 2.6% (6 of 226), after 3.9% (13 of 334). Holds.

## Organisations
- 127 organisations in the signals, 101 found as buyers in the corpus (89 exact name, 7 by name inside name, 5 by key words, 0 by national id); 26 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-31: AZIENDA OSPEDALIERA UNIVERSITARIA FEDERICO II, Health ministry recovery-plan research call, first call (2022), ranking rare diseases: project PNRR-MR1-2022-12376622 funded (rank 11) (PNRR-MR1-2022-12376622). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_295_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a competitive procurement procedure quoting that code within 1095 days. Window closes 2024-10-30.  
  **Happened** 2023-10-17, 351 days later: Università degli studi della Campania "Luigi Vanvitelli", avviso esplorativo ai sensi dell’art. 85 del D.Lgs. n. 36/2023per la fornitura di un prodotto chimico denominato Illumina DNA Prer, (M) Tagmentation (96 Samples, IPB). [ted:627397-2023](https://ted.europa.eu/en/notice/-/detail/627397-2023)
- **Saw** 2024-04-05: ENTE OSPEDALIERO SAVERIO DE BELLIS, Health ministry recovery-plan research call, second call (2023), ranking Proof of Concept: project PNRR-POC-2023-12378288 funded (rank 8) (PNRR-POC-2023-12378288). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_4_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a competitive procurement procedure quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2025-03-31, 360 days later: ENTE OSPEDALIERO SAVERIO DE BELLIS, FORNITURA DI REAGENTI E MATERIALI A MARCHI VARI NELL'AMBITO DEL PROGETTO THE FUNCTION OF THE SMYD3 METHYLTRANSFERASE IN COLORECTAL CANCER STEM CELLS: FROM MECHANISMS TO THERAPIES PNRR-POC-2023-12378288 PER IL LABORATORIO DI GENETICA. [anac:B64499543D](https://dettaglio-cig.anticorruzione.it/cig/B64499543D)
- **Saw** 2024-04-05: AZIENDA OSPEDALIERA SANT ANNA E SAN SEBASTIANO DI CASERTA DI RILIEVO NAZIONALE E DI ALTA SPECIALIZZAZIONE, Health ministry recovery-plan research call, second call (2023), ranking chronic diseases: diagnostic and therapeutic innovation: project PNRR-MCNT2-2023-12377156 funded (rank 111) (PNRR-MCNT2-2023-12377156). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a competitive procurement procedure quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2025-06-18, 439 days later: AZIENDA OSPEDALIERA SANT ANNA E SAN SEBASTIANO DI CASERTA DI RILIEVO NAZIONALE E DI ALTA SPECIALIZZAZIONE, INDAGINE DI MERCATO AI SENSI DEL D.LGS. N.36/2023 E SMI, PER L'INDIVIDUAZIONE DEGLI OPERATORI ECONOMICI DA INVITARE ALLA PROCEDURA NEGOZIATA, AI SENSI DELL'ART.50, COMMA 1 LETT. E) DEL D.LGS. N.36/2023 E SMI., PER L'AFFIDAMENTO DELLA FORNITURA DI MATERIALI DI LABORATORIO – PROGETTO PNRR-MCNT2-2023-12377156.. [anac:B74B7EB1DE](https://dettaglio-cig.anticorruzione.it/cig/B74B7EB1DE)
- **Saw** 2024-04-05: FONDAZIONE SENATORE PASCALE-ISTITUTO PER LO STUDIO E LA CURA, Health ministry recovery-plan research call, second call (2023), ranking chronic diseases: diagnostic and therapeutic innovation: project PNRR-MCNT2-2023-12377323 funded (rank 137) (PNRR-MCNT2-2023-12377323). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a competitive procurement procedure quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2024-07-19, 105 days later: FONDAZIONE SENATORE PASCALE-ISTITUTO PER LO STUDIO E LA CURA, AFFIDAMENTO AI SENSI DELL'ART. AI SENSI DELL'ART. 50, COMMA 1, LETT. B) DEL D. LGS. 36/2023 PER LA FORNITURA DEL SERVIZIO ASSICURATIVO A COPERTURA DELLO STUDIO CLINICO NO-PROFIT NON FARMACOLOGICO PNRR-MCNT2-2023-12377323 - COMBINE UN APPROCCIO MULTIMODALE E MULTICENTRICO PER IL BIOBANCAGGIO DI MATERIALI BIOLOGICI E DATI CLINICI ASSOCIATI PER MIGLIORARE LA RIABILITAZIONE NELLE PAZIENTI CON TUMORE AL SENO E COMPROMISSIONI COGNITIVE PROMOSSO DALL'INT NAPOLI. [anac:B2846E101A](https://dettaglio-cig.anticorruzione.it/cig/B2846E101A)
- **Saw** 2024-04-05: AZIENDA OSPEDALIERO UNIVERSITARIA SAN GIOVANNI DI DIO E RUGGI D ARAGONA - SCUOLA MEDICA SALERNITANA, Health ministry recovery-plan research call, second call (2023), ranking chronic diseases: diagnostic and therapeutic innovation: project PNRR-MCNT2-2023-12377767 funded (rank 157) (PNRR-MCNT2-2023-12377767). [source](https://www.pnrr.salute.gov.it/sites/default/files/imported/C_17_bandi_377_2_file.pdf)  
  **Predicted** If the Italian health ministry funds a research project code in a published ranking, expect a competitive procurement procedure quoting that code within 1095 days. Window closes 2026-04-05.  
  **Happened** 2025-07-31, 482 days later: AZIENDA OSPEDALIERO UNIVERSITARIA SAN GIOVANNI DI DIO E RUGGI D ARAGONA - SCUOLA MEDICA SALERNITANA, ECOGRAFO PORTATILE, V SCAN AIR SL GE HEALTHCARE, PER LE ESIGENZE DELLA U.O.S.D. UTIC DELL'A.O.U. SAN GIOVANNI DI DIO E RUGGI D'ARAGONA SALERNO, PER IL PROGETTO PNRR MCNT2 2023 12377767 FINANZIATO DALL'UNIONE EUROPEA. NEXT GENERATION EU PNRR M6C2 INVESTIMENTO 2.1 VALORIZZAZIONE E POTENZIAMENTO DELLA RICERCA BIOMEDICA DEL SSN DAL TITOLO A FRAMEWORK FOR AN INTEGRATED ASSESSMENT OF CARDIAC REHABILITATION PROGRAMS IN PATIENTS ACUTELY MANAGED FOR CARDIOGENIC SHOCK ENIGMA SHOCK. CUP I53C24000650007. [anac:B7D87E52B3](https://dettaglio-cig.anticorruzione.it/cig/B7D87E52B3)

Signals with no tender (false alarms): 2022-10-31 AZIENDA USL DI BOLOGNA (PNRR-MAD-2022-12375694); 2022-10-31 CONSIGLIO NAZIONALE DELLE RICERCHE (PNRR-MR1-2022-12376346); 2024-04-05 CARLO BESTA (PNRR-MCNT2-2023-12377336).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-health-research.jsonl (930 tenders). Thresholds: lab/bench.py, top of file.
