# PARTIAL: Italy, May 2023 floods: listed municipality, emergency direct award naming the flood

**Idea.** A municipality on the official list of flooded areas hands out emergency contracts without a tender in the first months.
**Rule.** If a municipality is on the official list of flood-hit areas, expect a direct award or urgency procedure from it that names the flood within 180 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Decreto-legge 1 giugno 2023, n. 61, Allegato 1 (Gazzetta Ufficiale n. 127 of 1 June 2023): municipalities hit by the floods from 1 May 2023

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.16 (95% interval 0.75 to 1.82) over a baseline of 27%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.09 (95% interval 0.71 to 1.68) over a baseline of 29%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-06-01: before 32% (29 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 91 in the file, 91 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 29 of 91 (95% interval 23% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 32%; n=91) |
| Baseline 2: matched organisations without the signal | 29% (98 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 1.16 (95% interval 0.75 to 1.82) |
| Lift over matched organisations | 1.09 (95% interval 0.71 to 1.68) |
| Lead time (signal to tender) | median 40.0 days; middle half 15.0 to 83.0; 66% at least 30 days ahead (n=29) |
| Real tenders in scope | 1315; caught 128 (9.7%); missed 1187 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 91 | 25% (23) | 3.6% (47 of 1315) | 1.29 |
| balanced | 180 | 91 | 32% (29) | 9.7% (128 of 1315) | 1.16 |
| wide | 365 | 91 | 59% (54) | 25% (326 of 1315) | 1.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 91 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 23% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 0.75 to 1.82) over a baseline of 27%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.71 to 1.68) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 40.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-01: before 32% (29 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-01: before 32% (29 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 91 organisations in the signals, 91 found as buyers in the corpus (91 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-01: Comune di Bagno di Romagna, Decreto-legge 61/2023, Allegato 1: BAGNO DI ROMAGNA (FC), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a direct award or urgency procedure from it that names the flood within 180 days. Window closes 2023-11-28.  
  **Happened** 2023-07-11, 40 days later: COMUNE DI BAGNO DI ROMAGNA, AFFIDAMENTO INCARICO PERITALE PER DANNI DA ALLUVIONE MAGGIO 2023. [anac:9986144AB7](https://dettaglio-cig.anticorruzione.it/cig/9986144AB7)
- **Saw** 2023-06-01: Comune di Sasso Marconi, Decreto-legge 61/2023, Allegato 1: SASSO MARCONI (BO), EMILIA ROMAGNA. Limitatamente alle frazioni di Mongardino e Tignano. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a direct award or urgency procedure from it that names the flood within 180 days. Window closes 2023-11-28.  
  **Happened** 2023-06-16, 15 days later: COMUNE DI SASSO MARCONI, LAVORI DI SOMMA URGENZA A SEGUITO DEGLI EVENTI METEORICI DI MAGGIO 2023. [anac:9858685C38](https://dettaglio-cig.anticorruzione.it/cig/9858685C38)
- **Saw** 2023-06-01: Comune di Bagnacavallo, Decreto-legge 61/2023, Allegato 1: BAGNACAVALLO (RA), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a direct award or urgency procedure from it that names the flood within 180 days. Window closes 2023-11-28.  
  **Happened** 2023-08-23, 83 days later: COMUNE DI BAGNACAVALLO, INTERVENTO DI RIPRISTINO DELLA CENTRALE TERMICA DELLA SCUOLA ELEMENTARE/MEDIA DI VILLANOVA DI BAGNACAVALLO (RA) - POST ALLUVIONE MAGGIO 2023. [anac:A008E22B7D](https://dettaglio-cig.anticorruzione.it/cig/A008E22B7D)
- **Saw** 2023-06-01: Comune di Roncofreddo, Decreto-legge 61/2023, Allegato 1: RONCOFREDDO (FC), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a direct award or urgency procedure from it that names the flood within 180 days. Window closes 2023-11-28.  
  **Happened** 2023-06-06, 5 days later: COMUNE DI RONCOFREDDO, INTERVENTI DI SOMMA URGENZA AI SENSI DELL'ART. 163 DEL D.LGS. N. 50/2016 E S.M.E.I., IN CONSEGUENZA DEGLI ECCEZIONALI EVENTI METEREOLOGICI VERIFICATESI A PARTIRE DAL 01-03 MAGGIO 2023 NEL TERRITORIO DELLA PROVINCIA DI FORLI'-CESENA (FC) - COMUNE DI RONCOFREDDO . [anac:9965932341](https://dettaglio-cig.anticorruzione.it/cig/9965932341)
- **Saw** 2023-06-01: Comune di Mordano, Decreto-legge 61/2023, Allegato 1: MORDANO (BO), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a direct award or urgency procedure from it that names the flood within 180 days. Window closes 2023-11-28.  
  **Happened** 2023-11-03, 155 days later: COMUNE DI MORDANO, LAVORI URGENTI DI ASFALTATURA STRADE COMUNALI A SEGUITO ALLUVIONE MAGGIO 2023 - 1 LOTTO . [anac:A025FA0E61](https://dettaglio-cig.anticorruzione.it/cig/A025FA0E61)

Signals with no tender (false alarms): 2023-06-01 Comune di Argenta; 2023-06-01 Comune di Castrocaro Terme e Terra del Sole; 2023-06-01 Comune di Casola Valsenio.
Tenders with no signal (misses): [anac:BD20BEF283](https://dettaglio-cig.anticorruzione.it/cig/BD20BEF283) 2026-09-29; [anac:BD1439195B](https://dettaglio-cig.anticorruzione.it/cig/BD1439195B) 2026-09-24; [anac:BD15549895](https://dettaglio-cig.anticorruzione.it/cig/BD15549895) 2026-09-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-10-30; plus lab/corpus_extra/w4sa-disasters-it-anac.jsonl (383584 tenders). Thresholds: lab/bench.py, top of file.
