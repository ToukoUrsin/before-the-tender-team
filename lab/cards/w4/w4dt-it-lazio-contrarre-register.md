# PARTIAL: Italy, Regione Lazio: the region's own register of decisions to contract, then the tender (central health purchasing included)

**Idea.** Regione Lazio lists every decision to contract in one register with an export button; its central purchasing office buys for all hospitals of the region.
**Rule.** If Regione Lazio's register shows a decision to contract that is not a direct award, expect a competitive procedure of Regione Lazio with the same object words on TED or in the national contract register (ANAC) within 60 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Regione Lazio, transparency section: register of decisions to contract (Determinazioni a contrarre o atti equivalenti), with data export

**Verdict: PARTIAL.** fails: lead time (median 5.5 days (need 30))

| | |
|---|---|
| Signals | 128 in the file, 123 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 38 of 123 (95% interval 23% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 31%; n=123) |
| Baseline 2: matched organisations without the signal | 0.7% (5 control organisations) |
| Same organisations, same length of time just before the signal | 6.6% |
| Lift over random days | 6.12 (95% interval 2.74 to 13.70) |
| Lift over matched organisations | 29.62 (95% interval 5.25 to 167.05) |
| Lead time (signal to tender) | median 5.5 days; middle half 2.0 to 17.8; 16% at least 30 days ahead (n=38) |
| Real tenders in scope | 3685; caught 222 (6.0%); missed 3463 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 124 | 26% (32) | 4.3% (159 of 3685) | 8.23 |
| balanced | 60 | 123 | 31% (38) | 6.0% (222 of 3685) | 6.12 |
| wide | 120 | 118 | 34% (40) | 13% (480 of 3685) | 3.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 123 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 23% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.12 (95% interval 2.74 to 13.70) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.62 (95% interval 5.25 to 167.05) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 5.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-04: before 33% (28 of 86), after 27% (10 of 37)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 20 (53%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-04: before 33% (28 of 86), after 27% (10 of 37). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-02: REGIONE LAZIO, Gara comunitaria centralizzata finalizzata alla stipula di un accordo quadro per fornitura di stent vascolari occorrenti alle Aziende sanitarie della Regione Lazio e della Regione Calabria. Determina a contrarre. Approvazione schemi atti e indizione gara e sostituzione del Responsabile Unico del Pro (95923880FF). [source](https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre/1814)  
  **Predicted** If Regione Lazio's register shows a decision to contract that is not a direct award, expect a competitive procedure of Regione Lazio with the same object words on TED or in the national contract register (ANAC) within 60 days. Window closes 2023-04-03.  
  **Happened** 2023-02-07, 5 days later: REGIONE LAZIO, GARA COMUNITARIA CETRALIZZATA FINALIZZATA ALLA STIPULA DI UN ACCORDO QUADRO PER LA FORNITURA DI STENT VASCOLARI OCCORRENTI ALLE AZIENDE SANITARIE DELLA REGIONE LAZIO E DELLA REGIONE CALABRIA | STENT AUTOESPANDIBILI CAROTIDEI A CELLE APERTE - LOTTO 20. [anac:9596904FB3](https://dettaglio-cig.anticorruzione.it/cig/9596904FB3)
- **Saw** 2024-05-29: REGIONE LAZIO, Gara centralizzata a procedura aperta in via d'urgenza con termini ridotti finalizzata alla fornitura in ambito territoriale di aghi penna da insulina G34 - lunghezza 3,5 mm a Lotto unico. Determinazione a contrarre. Approvazione schemi, atti e indizione gara e nomina del Responsabile Unico del Prog. [source](https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre/1895)  
  **Predicted** If Regione Lazio's register shows a decision to contract that is not a direct award, expect a competitive procedure of Regione Lazio with the same object words on TED or in the national contract register (ANAC) within 60 days. Window closes 2024-07-28.  
  **Happened** 2024-05-31, 2 days later: REGIONE LAZIO, AGHI PENNA INSULINICA (G 34 – LUNGHEZZA 3,5 MM)  | AGHI IPODERMICI PER PENNA . [anac:B1E8417F32](https://dettaglio-cig.anticorruzione.it/cig/B1E8417F32)
- **Saw** 2024-10-18: REGIONE LAZIO, Determine a contrarre di autorizzazione di procedure ex art. 50, comma 1, lett. c) e b), del D.Lgs. 31 marzo 2023, n. 36, per la conclusione di un Accordo Quadro per gli interventi di riparazione rotture, malfunzionamenti, monitoraggio, controllo delle stazioni di pompaggio, degli acquedotti regiona (B45B83F854). [source](https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre/1915)  
  **Predicted** If Regione Lazio's register shows a decision to contract that is not a direct award, expect a competitive procedure of Regione Lazio with the same object words on TED or in the national contract register (ANAC) within 60 days. Window closes 2024-12-17.  
  **Happened** 2024-11-20, 33 days later: REGIONE LAZIO, ACCORDO QUADRO PER GLI INTERVENTI DI RIPARAZIONE ROTTURE, MALFUNZIONAMENTI, MONITORAGGIO, CONTROLLO DELLE STAZIONI DI POMPAGGIO, DEGLI ACQUEDOTTI REGIONALI; MANUTENZIONE DEL COMPLESSO SITO IN ROMA, PIAZZA CARLO FORLANINI N. 1 | INTERVENTI. [anac:B45B83F854](https://dettaglio-cig.anticorruzione.it/cig/B45B83F854)
- **Saw** 2024-12-23: REGIONE LAZIO, Procedura negoziata, ai sensi ai sensi dell'art. 50 comma 1 lettera d) del Dlgs 36/2023, per l'affidamento dei lavori afferenti "Completamento della fase finale dell'intervento di bonifica della ex discarica abusiva in via Donegani, loc. Lunghezza e sistemazione finale dell'area. [source](https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre/1921)  
  **Predicted** If Regione Lazio's register shows a decision to contract that is not a direct award, expect a competitive procedure of Regione Lazio with the same object words on TED or in the national contract register (ANAC) within 60 days. Window closes 2025-02-21.  
  **Happened** 2025-01-09, 17 days later: REGIONE LAZIO, PROCEDURA NEGOZIATA SENZA BANDO, AI SENSI DELL'ART. 50, COMMA 1 LETT. D) DEL DLGS 36/23, PER L'AFFIDAMENTO DEI LAVORI DI COMPLETAMENTO DELLA FASE FINALE DELL'INTERVENTO DI BONIFICA DELLA EX DISCARICA ABUSIVA IN VIA DONEGANI, LOC. LUNGHEZZA E DI SISTEMAZIONE FINALE DELL'AREA. | LAVORI DI SISTEMAZIONE AMBIENTALE. [anac:B5214E6616](https://dettaglio-cig.anticorruzione.it/cig/B5214E6616)
- **Saw** 2024-12-23: REGIONE LAZIO, Determina a contrarre (art. 17 d.lgs. n. 36/23) per l'indizione di una procedura aperta sopra soglia per l'affidamento della gestione di 3 centri antiviolenza e di 3 case rifugio per donne vittime di violenza. Durata affidamento 24 mesi. Nomina RUP e gruppo di lavoro. Prenotazione impegno di spesa a. [source](https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre/1922)  
  **Predicted** If Regione Lazio's register shows a decision to contract that is not a direct award, expect a competitive procedure of Regione Lazio with the same object words on TED or in the national contract register (ANAC) within 60 days. Window closes 2025-02-21.  
  **Happened** 2024-12-24, 1 days later: REGIONE LAZIO, PROCEDURA APERTA SOPRA SOGLIA PER L'AFFIDAMENTO DEI SERVIZI DI CENTRI ANTIVIOLENZA E DI CASE RIFUGIO PER DONNE VITTIME DI VIOLENZA | CENTRO ANTIVIOLENZA PER DONNE CHE NON VOGLIONO PIÙ SUBIRE VIOLENZA UBICATO IN ROMA CAP 00152. [anac:B4F68F09F1](https://dettaglio-cig.anticorruzione.it/cig/B4F68F09F1)

Signals with no tender (false alarms): 2026-08-05 REGIONE LAZIO; 2025-07-18 REGIONE LAZIO; 2024-05-16 REGIONE LAZIO (975316023F).
Tenders with no signal (misses): [anac:BD993BC1A0](https://dettaglio-cig.anticorruzione.it/cig/BD993BC1A0) 2026-10-30; [anac:BD8D9985F2](https://dettaglio-cig.anticorruzione.it/cig/BD8D9985F2) 2026-10-29; [anac:BD8D9996C5](https://dettaglio-cig.anticorruzione.it/cig/BD8D9996C5) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
