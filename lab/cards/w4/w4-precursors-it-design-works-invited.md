# PROVEN: Italy: design contract with a project code (CUP), then the works tender with the same CUP (advertised or by invitation)

**Idea.** When an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 114202 in the file, 57377 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 18355 of 57377 (95% interval 32% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 92%; n=36395) |
| Baseline 2: matched organisations without the signal | 80% (776 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.03 (95% interval 1.03 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.16 (95% interval 1.16 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 108 of 34636 codes ever seen in a notice |
| Lead time (signal to tender) | median 211.0 days; middle half 100.0 to 373.0; 93% at least 30 days ahead (n=18355) |
| Real tenders in scope | 261063; caught 28023 (11%); missed 233040 |
| Of those in Viran's dataset | 165 in scope, 11 caught |

## What to tune: how strict the design link is: 0.9 = design key word and an engineering CPV (71), 0.6 = design key word with any CPV, 0.3 = also any other engineering service (CPV 71) carrying the project code, except works supervision and testing
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 50839 | 33% (16974) | 10% (26115 of 261063) | 1.04 |
| balanced | 0.6 | 57377 | 32% (18355) | 11% (28023 of 261063) | 1.03 |
| wide | 0.3 | 72488 | 31% (22404) | 13% (34026 of 261063) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 57377 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 32% to 32% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 34291 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.03 to 1.04) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 62117 of 114202 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 211.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-05: before 32% (12818 of 40206), after 32% (5537 of 17171)

## Leakage
- Signals with any linked tender: 34291. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 210 (1.1%). Signals dated by an archive copy or an estimate: 62117. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 34636; already in a notice on or before the signal date: 108; only ever in awards, direct awards or prior notices (no call): 345.

## Out of time
- cut 2023-07-05: before 32% (12818 of 40206), after 32% (5537 of 17171). Holds.

## Organisations
- 11581 organisations in the signals, 10766 found as buyers in the corpus (10117 exact name, 426 by name inside name, 223 by key words, 0 by national id); 815 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-24: COMUNE DI ANCONA, AFFIDAMENTO DEI SERVIZI TECNICI DI INGEGNERIA E ARCHITETTURA INERENTI LA PROGETTAZIONE DEFINITIVA ED ESECUTIVA, IL COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE E AFFIDAMENTO DEI SERVIZI DI DIREZIONE LAVORI, CON (E35C19000490006). [source](https://dettaglio-cig.anticorruzione.it/cig/867851484E)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2023-05-24.  
  **Happened** 2022-06-01, 373 days later: COMUNE DI ANCONA, PERCORSO ARCHEOLOGICO PALAZZO ANZIANI - SACELLO MEDIEVALE - PIAZZA DANTE ALIGHIERI - CASA DEL CAPITANO. RESTAURO E VALORIZZAZIONE CAPISALDI STORICI E SPAZI APERTI' - STRATEGIA DI SVILUPPO URBANO SOSTENIBILE ITI WATERFRONT DI ANCONA 3.0 - AZIONE FINANZIATA CON FONDI POR FESR MARCHE 2014/2020 ASSE 6 A. [anac:9251551D64](https://dettaglio-cig.anticorruzione.it/cig/9251551D64)
- **Saw** 2023-05-31: COMUNE DI TORITTO, SERVIZI TECNICI PROGETTO ESECUTIVO, DDLL E CSPE PER REALIZZAZIONE DI UN TRATTO DI RETE DI FOGNATURA PLUVIALE E RIQUALIFICAZIONE DEI RELATIVI PERCORSI STORICI NEL NUCLEO ANTICO DI TORITTO (J22E18000200006). [source](https://dettaglio-cig.anticorruzione.it/cig/965038881A)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-05-30.  
  **Happened** 2023-12-28, 211 days later: COMUNE DI TORITTO, BANDO PUBBLICO SISUS - LAVORI DI REALIZZAZIONE DI UN TRATTO DI RETE DI FOGNATURA PLUVIALE E RIQUALIFICAZIONE DEI RELATIVI PERCORSI STORICI NEL NUCLEO ANTICO DI TORITTO.. [anac:A045B38F8F](https://dettaglio-cig.anticorruzione.it/cig/A045B38F8F)
- **Saw** 2023-07-25: COMUNE DI PIOBBICO, PNRR M2C3 1.1 - AFFIDAMENTO PROGETTAZIONE DEFINITIVA ESECUTIVA DIREZIONE LAVORI COORDINAMENTO SICUREZZA COSTRUZIONE NUOVA SCUOLA IN SOSTITUZIONE DELL'EDIFICIO ESISTENTE VIA D'URBANIA (I32C22000030007). [source](https://dettaglio-cig.anticorruzione.it/cig/9836606011)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-07-24.  
  **Happened** 2023-09-06, 43 days later: COMUNE DI PIOBBICO, APPALTO DEI LAVORI DI COSTRUZIONE DI NUOVA SCUOLA IN SOSTITUZIONE DELL'EDIFICIO ESISTENTE IN VIA D'URBANIA- SCUOLA PRIMARIA E SECONDARIA DI PRIMO GRADO ISTITUTO 'S.LAPI' -PROGETTO FINANZIATO DALL'UNIONE EUROPEA NEXT GENERATION EU, MISSIONE 2 - COMPONENTE - 3 INVESTIMENTO 1.1... [anac:A00B9DAF6A](https://dettaglio-cig.anticorruzione.it/cig/A00B9DAF6A)
- **Saw** 2024-03-19: COMUNE DI SCANDALE, PROGETTAZIONE ESECUTIVA CONSOLIDAMENTO E MESSA IN SICUREZZA CENTRO ABITATO COMUNE DI SCANDALE (J68H22000990001). [source](https://dettaglio-cig.anticorruzione.it/cig/B05BB03F6C)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2026-03-19.  
  **Happened** 2024-06-27, 100 days later: COMUNE DI SCANDALE, COMUNE DI SCANDALE - CONSOLIDAMENTO E MESSA IN SICUREZZA CENTRO ABITATO DI SCANDALE (KR). [anac:B2371D6903](https://dettaglio-cig.anticorruzione.it/cig/B2371D6903)
- **Saw** 2024-06-12: MUSEO DELLE CIVILTA', SERVIZIO DI PROGETTAZIONE ARCHITETTONICA E DIREZIONE LAVORI RELATIVA ALLA CONFIGURAZIONE DEGLI SPAZI ESPOSITIVI DELL' INTERVENTO PER ADEGUAMENTO E RIORGANIZZAZIONE DEGLI ALLESTIMENTI E DEI SERVIZI DEL MUSEO DELLE CIVILTÀ (F84H22000670001). [source](https://dettaglio-cig.anticorruzione.it/cig/B20F4369B4)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2026-06-12.  
  **Happened** 2025-12-12, 548 days later: MUSEO DELLE CIVILTA', 442916,21. [anac:B9919F3065](https://dettaglio-cig.anticorruzione.it/cig/B9919F3065)

Signals with no tender (false alarms): 2020-02-08 COMUNE DI GAGLIANO ATERNO (I63I19000000001); 2022-02-09 COMUNE DI SARNANO (C74H20002010005); 2023-05-05 COMUNE DI VALNEGRA (B64D22001130006).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670775-2026](https://ted.europa.eu/en/notice/-/detail/670775-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.
