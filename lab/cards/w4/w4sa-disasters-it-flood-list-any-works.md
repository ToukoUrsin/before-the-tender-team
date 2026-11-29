# DEAD: Italy, May 2023 floods: listed municipality, any competitive works or design tender (control rule)

**Idea.** Control: does being on the flood list raise the number of ordinary works tenders at all, without asking that the tender names the flood?
**Rule.** If a municipality is on the official list of flood-hit areas, expect any competitive works or design procedure (CPV 45 or 71) from it within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Decreto-legge 1 giugno 2023, n. 61, Allegato 1 (Gazzetta Ufficiale n. 127 of 1 June 2023): municipalities hit by the floods from 1 May 2023

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.79 to 1.26, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 69% of random days are followed by one inside the window, so the best possible lift is 1.45 and the measured one is 1.00

| | |
|---|---|
| Signals | 91 in the file, 91 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 61 of 91 (95% interval 57% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 69%; n=64) |
| Baseline 2: matched organisations without the signal | 67% (137 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 1.00 (95% interval 0.79 to 1.26) |
| Lift over matched organisations | 0.99 (95% interval 0.81 to 1.22) |
| Lead time (signal to tender) | median 71.0 days; middle half 26.0 to 427.0; 67% at least 30 days ahead (n=61) |
| Real tenders in scope | 757; caught 409 (54%); missed 348 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 91 | 45% (41) | 25% (192 of 757) | 0.78 |
| balanced | 730 | 91 | 67% (61) | 54% (409 of 757) | 1.00 |
| wide | 900 | 91 | 75% (68) | 71% (537 of 757) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 91 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 57% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.79 to 1.26) over a baseline of 69%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.99 (95% interval 0.81 to 1.22) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-01: before 67% (61 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 75. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (6.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-01: before 67% (61 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 91 organisations in the signals, 91 found as buyers in the corpus (91 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-01: Comune di Sasso Marconi, Decreto-legge 61/2023, Allegato 1: SASSO MARCONI (BO), EMILIA ROMAGNA. Limitatamente alle frazioni di Mongardino e Tignano. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect any competitive works or design procedure (CPV 45 or 71) from it within 730 days. Window closes 2025-05-31.  
  **Happened** 2023-08-11, 71 days later: COMUNE DI SASSO MARCONI, PROGETTAZIONE, DIREZIONE LAVORI E COORDINAMENTO DELLA SICUREZZA PROGETTO PNRR M2C3I1.1 NUOVE SCUOLE . [anac:995792647E](https://dettaglio-cig.anticorruzione.it/cig/995792647E)
- **Saw** 2023-06-01: Comune di Mercato Saraceno, Decreto-legge 61/2023, Allegato 1: MERCATO SARACENO (FC), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect any competitive works or design procedure (CPV 45 or 71) from it within 730 days. Window closes 2025-05-31.  
  **Happened** 2023-06-27, 26 days later: COMUNE DI MERCATO SARACENO, COMUNE DI MERCATO SARACENO - APPALTO DEI LAVORI DI RIQUALIFICAZIONE E VALORIZZAZIONE DELLA RETE COMMERCIALE AI SENSI DELLA L.R. 41/97 ART. 10 'INTERVENTO DI RIQUALIFICAZIONE DEL CENTRO STORICO DI MERCATO SARACENO - PARCHEGGIO VIA MARCONI E SPAZIO RETROSTANTE MUNICIPIO'. [anac:98841312EF](https://dettaglio-cig.anticorruzione.it/cig/98841312EF)
- **Saw** 2023-06-01: Comune di Forlimpopoli, Decreto-legge 61/2023, Allegato 1: FORLIMPOPOLI (FC), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect any competitive works or design procedure (CPV 45 or 71) from it within 730 days. Window closes 2025-05-31.  
  **Happened** 2024-08-01, 427 days later: COMUNE DI FORLIMPOPOLI, POLO DI INTERSCAMBIO CICLO - BINARIO. [anac:8625527A0C](https://dettaglio-cig.anticorruzione.it/cig/8625527A0C)
- **Saw** 2023-06-01: Comune di Bologna, Decreto-legge 61/2023, Allegato 1: BOLOGNA (BO), EMILIA ROMAGNA. Limitatamente alla frazione di Paleotto. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect any competitive works or design procedure (CPV 45 or 71) from it within 730 days. Window closes 2025-05-31.  
  **Happened** 2023-06-16, 15 days later: COMUNE DI BOLOGNA,  PNRR - M2- C2 INVESTIMENTO 4.2 SVILUPPO TRASPORTO RAPIDO DI MASSA - AFFIDAMENTO DEL SERVIZIO DI COLLAUDO TECNICO-AMMINISTRATIVO E CONTABILE E DI COLLAUDO STATICO IN CORSO D'OPERA E FINALE RELATIVO AI LAVORI DI REALIZZAZIONE DELLA PRIMA LINEA TRANVIARIA DI BOLOGNA (LINEA ROSSA)'. [anac:97942907CA](https://dettaglio-cig.anticorruzione.it/cig/97942907CA)
- **Saw** 2023-06-01: Comune di Monte Grimano Terme, Decreto-legge 61/2023, Allegato 1: MONTE GRIMANO TERME (PU), MARCHE. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect any competitive works or design procedure (CPV 45 or 71) from it within 730 days. Window closes 2025-05-31.  
  **Happened** 2025-02-03, 613 days later: AMMINISTRAZIONE COMUNALE DI MONTE GRIMANO, PROCEDURA NEGOZIATA AI SENSI DELL'ART. 50, COMMA 1, LETT. C) DEL D. LGS. 36/2023 PER L'APPALTO RELATIVO AI LAVORI DI MESSA IN SICUREZZA E RIPRISTINO PONTE SUL FIUME CONCA IN LOC. CA' SECCO 2° LOTTO 2° STRALCIO - IMPALCATO DEFINITIVO ED OPERE COMPLEMENTARI DEL COMUNE DI MONTE GRIMANO TERME (PU) . [anac:B57461676C](https://dettaglio-cig.anticorruzione.it/cig/B57461676C)

Signals with no tender (false alarms): 2023-06-01 Comune di Borgo Tossignano; 2023-06-01 Comune di Longiano; 2023-06-01 Comune di Brisighella.
Tenders with no signal (misses): [anac:B98871F5CA](https://dettaglio-cig.anticorruzione.it/cig/B98871F5CA) 2026-10-29; [anac:BD86A4CD98](https://dettaglio-cig.anticorruzione.it/cig/BD86A4CD98) 2026-10-28; [anac:BD4E161A8B](https://dettaglio-cig.anticorruzione.it/cig/BD4E161A8B) 2026-10-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-10-30; plus lab/corpus_extra/w4sa-disasters-it-anac.jsonl (383584 tenders). Thresholds: lab/bench.py, top of file.
