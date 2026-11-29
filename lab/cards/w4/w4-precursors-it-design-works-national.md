# PARTIAL: Italy: a design contract on TED names a project, then the works tender on TED or in the national list

**Idea.** Same rule as the TED design-to-works signal, with the works notices of the ANAC register of procedures (every works procedure with a CIG, dettaglio-cig.anticorruzione.it), from 2023-01-01 added as tenders, because most works lots stay below the EU threshold.
**Rule.** If a Italian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study services; design contests) of Italian buyers

**Verdict: PARTIAL.** fails: hit rate (9.2%, 95% interval 6.2% to 14% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: holds after the cut date (cut 2024-03-15: before 13% (21 of 167), after 1.4% (1 of 72))

| | |
|---|---|
| Signals | 584 in the file, 239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.2%: 22 of 239 (95% interval 6.2% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.1% (610 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 32.14 (95% interval 3.00 to 344.56) |
| Lead time (signal to tender) | median 327.5 days; middle half 172.2 to 537.8; 91% at least 30 days ahead (n=22) |
| Real tenders in scope | 19521; caught 33 (0.2%); missed 19488 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 136 | 6.6% (9) | 0.1% (12 of 19521) | n/a |
| balanced | 0.67 | 239 | 9.2% (22) | 0.2% (33 of 19521) | n/a |
| wide | 0.34 | 331 | 11% (38) | 0.3% (64 of 19521) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 239 scoreable signals (need 30)
- FAIL **hit rate**: 9.2%, 95% interval 6.2% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 32.14 (95% interval 3.00 to 344.56) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 327.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-03-15: before 13% (21 of 167), after 1.4% (1 of 72)

## Leakage
- Signals with any linked tender: 61. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 1.6%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 584.

## Out of time
- cut 2024-03-15: before 13% (21 of 167), after 1.4% (1 of 72). Does not hold.

## Organisations
- 355 organisations in the signals, 355 found as buyers in the corpus (355 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-06: Nuovo Circondario Imolese, Affidamento appalto relativo ai servizi di ingegneria e architettura per i lavori di rigenerazione dell'immobile denominato cantine Fabbri - Comune di Castel Guelfo di Bologna. [source](https://ted.europa.eu/en/notice/-/detail/10414-2023)  
  **Predicted** If a Italian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-01-05.  
  **Happened** 2023-06-23, 168 days later: NUOVO CIRCONDARIO IMOLESE, PROCEDURA APERTA PER L'AFFIDAMENTO DEI LAVORI DI RIGENERAZIONE CON RIQUALIFICAZIONE ARCHITETTONICA E FUNZIONALE DELL'IMMOBILE DENOMINATO EX CANTINE FABBRI - CASTEL GUELFO DI BOLOGNA. [anac:9903045B40](https://dettaglio-cig.anticorruzione.it/cig/9903045B40)
- **Saw** 2023-01-20: Comune di Udine, PNRR M5C2, Inv. 2.1 OPERA 7806 “Rifunzionalizzazione e adeguamento dell'ex scuola Bonaldo Stringher da destinare a sede degli uffici della Procura della Repubblica” (I lotto) – Servizi Tecnici. [source](https://ted.europa.eu/en/notice/-/detail/39722-2023)  
  **Predicted** If a Italian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-01-19.  
  **Happened** 2023-03-21, 60 days later: COMUNE DI UDINE, PNRR M5C2 INV.2.1 OPERA 7806 - RIFUNZIONALIZZAZIONE E ADEGUIAMENTO DELL'EX SCUOLA B. STRINGHER DA DESTINARE A SEDE DEGLI UFFICI DELLA PROCURA DELLA REPUBBLICA (I LOTTO). [anac:97220834B1](https://dettaglio-cig.anticorruzione.it/cig/97220834B1)
- **Saw** 2023-04-05: UNIVERSITA' DEGLI STUDI DI MILANO, Procedura aperta per l’affidamento della progettazione, CSP, DL, CSE delle opere finalizzate alla Realizzazione nuova Struttura edilizia per sviluppo progetto IRIS, presso il Polo Lasa. [source](https://ted.europa.eu/en/notice/-/detail/201880-2023)  
  **Predicted** If a Italian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-04-04.  
  **Happened** 2024-02-15, 316 days later: UNIVERSITA' DEGLI STUDI DI MILANO, REALIZZAZIONE NUOVA STRUTTURA EDILIZIA PER SVILUPPO PROGETTO IRIS, PRESSO IL POLO LASA, EDIFICIO N. 35110, SITO IN VIA FRATELLI CERVI N. 201, SEGRATE.. [anac:B062B30175](https://dettaglio-cig.anticorruzione.it/cig/B062B30175)
- **Saw** 2023-05-10: AMAG RETI IDRICHE S.p.A., Revamping dell’impianto di Cassine San Zeno e collettamento del comune di Ricaldone - CIG 9748473668. [source](https://ted.europa.eu/en/notice/-/detail/279569-2023)  
  **Predicted** If a Italian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-05-09.  
  **Happened** 2024-10-22, 531 days later: AMAG RETI IDRICHE S.P.A., RIBASSO PERCENTUALE UNICO . [anac:B3EAEED936](https://dettaglio-cig.anticorruzione.it/cig/B3EAEED936)
- **Saw** 2023-08-04: Comune di Avezzano, SERVIZI TECNICI PER PROGETTAZIONE DEFINITIVA ED ESECUTIVA E COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE RELATIVI ALL’INTERVENTO RIQUALIFICAZIONE URBANA, ARCHITETTONICA ED ARCHEOLOGICA “AVEZ. [source](https://ted.europa.eu/en/notice/-/detail/473991-2023)  
  **Predicted** If a Italian buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or in the national list, within 730 days. Window closes 2025-08-03.  
  **Happened** 2025-05-16, 651 days later: COMUNE DI AVEZZANO, RIQUALIFICAZIONE URBANA, ARCHITETTONICA ED ARCHEOLOGICA AVEZZANO VECCHIA. SUB-INTERVENTO: RIQUALIFICAZIONE TRACCIATO EX-TRARA CICLOVIA DELLE STELLE - 1° STRALCIO. [anac:B6E3646952](https://dettaglio-cig.anticorruzione.it/cig/B6E3646952)

Signals with no tender (false alarms): 2023-01-02 PROVINCIA DI PADOVA; 2023-05-17 Federazione dei Comuni del Camposampierese; 2024-03-15 Comune dell'Aquila.
Tenders with no signal (misses): [ted:754071-2026](https://ted.europa.eu/en/notice/-/detail/754071-2026) 2026-10-30; [anac:BD9429598B](https://dettaglio-cig.anticorruzione.it/cig/BD9429598B) 2026-10-30; [anac:BD95CAAF92](https://dettaglio-cig.anticorruzione.it/cig/BD95CAAF92) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.
