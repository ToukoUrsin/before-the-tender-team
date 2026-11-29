# PARTIAL: Italy: a whole procedure ends without a winner and the same buyer opens a new one for a near-identical object

**Idea.** When an Italian procedure ends with no lot awarded (cancelled, deserted, not awarded), the need stays: the same buyer opens a new procedure of the same contract type whose object shares at least 70% of its words, counted twice: on all words and on the words that are not routine wording of that buyer; if both objects carry a code or number, one must be the same. Works without a project code, so it also covers medical supplies.
**Rule.** If a whole procedure ends without a winner, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANAC open data (BDNCP): dataset cig (monthly)

**Verdict: PARTIAL.** fails: lead time (median 18.0 days (need 30))

| | |
|---|---|
| Signals | 7495 in the file, 7495 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 1263 of 7495 (95% interval 16% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.2% (organisation level; after the signal: 17%; n=7495) |
| Baseline 2: matched organisations without the signal | 0% (539 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 4.06 (95% interval 3.60 to 4.58) |
| Lift over matched organisations | 2527.00 (95% interval 158.00 to 40417.18) |
| Lead time (signal to tender) | median 18.0 days; middle half 5.0 to 46.0; 38% at least 30 days ahead (n=1263) |
| Real tenders in scope | 264548; caught 1368 (0.5%); missed 263180 |
| Of those in Viran's dataset | 250 in scope, 0 caught |

## What to tune: how long we wait for the new procedure
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 7495 | 15% (1125) | 0.4% (1183 of 264548) | 6.66 |
| balanced | 180 | 7495 | 17% (1263) | 0.5% (1368 of 264548) | 4.06 |
| wide | 365 | 7405 | 19% (1422) | 0.6% (1612 of 264548) | 1.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7495 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 16% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.06 (95% interval 3.60 to 4.58) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2527.00 (95% interval 158.00 to 40417.18) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 7495 of 7495 dates are estimates; scored 4 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-15: before 17% (877 of 5252), after 17% (386 of 2243)

## Leakage
- Signals with any linked tender: 1476. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 350 (28%). Signals dated by an archive copy or an estimate: 7495. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-15: before 17% (877 of 5252), after 17% (386 of 2243). Holds.

## Organisations
- 2706 organisations in the signals, 2706 found as buyers in the corpus (1299 exact name, 0 by name inside name, 0 by key words, 1407 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-16: COMUNE DI SANT'ANGELO A CUPOLO, Procedure CONSIP_RDO_5107321 (1 lot) ended "cancelled before opening": SERVIZIO DI GESTIONE TECNICA-OPERATIVA, MANUTENZIONE, CONTROLLO E CUSTODIA DEGLI IMPIANTI DI DEPURAZIONE DELLE STAZIONI DI SOLLEVAMENTO E DELLA RETE FOGNARIA DE. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B5B25BAB51)  
  **Predicted** If a whole procedure ends without a winner, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-09-12.  
  **Happened** 2025-06-20, 96 days later: COMUNE DI SANT'ANGELO A CUPOLO, SERVIZIO DI DI GESTIONE TECNICA-OPERATIVA, MANUTENZIONE, CONTROLLO E CUSTODIA DEGLI IMPIANTI DI DEPURAZIONE, DELLE STAZIONI DI SOLLEVAMENTO E DELLA RETE FOGNARIA DELLE ACQUE REFLUE DEL COMUNE DI SANT'ANGELO A CUPOLO. [anacg:CONSIP_RDO_5449035](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B7556961BA)
- **Saw** 2025-04-27: FERROVIENORD SOCIETA' PER AZIONI, Procedure 0250-2025-3b61fecd-dcb2-4ceb-b8c2-943515df411f (1 lot) ended "cancelled after opening": SERVIZIO DI VERIFICHE PERIODICHE ATTREZZATURE DI LAVORO DI CUI ALL'ALLEGATO VII DECRETO LEGISLATIVO N. 81/08 (MEZZI DI SOLLEVAMENTO) AI SENSI DEL D.M. 11 APRILE. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B6298713DE)  
  **Predicted** If a whole procedure ends without a winner, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-10-24.  
  **Happened** 2025-05-15, 18 days later: FERROVIENORD SOCIETA' PER AZIONI, SERVIZIO DI VERIFICHE PERIODICHE ATTREZZATURE DI LAVORO DI CUI ALL'ALLEGATO VII DECRETO LEGISLATIVO N.81/08 (MEZZI DI SOLLEVAMENTO) AI SENSI DEL D.M. 11 APRILE 2011 S.M.I.. [anacg:0590-2025-616fdc57-7df4-4158-81c6-181a4e42d490](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B6E2A1ADE9)
- **Saw** 2025-05-11: FILM COMMISSION TORINO-PIEMONTE, Procedure CONSIP_RDO_5277793 (1 lot) ended "cancelled before opening": PROCEDURA NEGOZIATA AI SENSI DELL'ART. 50, COMMA 1, LETT. E), DEL D.LGS. N. 36/2023, PER L'AFFIDAMENTO DEL SERVIZIO DI UFFICIO STAMPA PER LA FONDAZIONE FILM COM. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B6797AA9BB)  
  **Predicted** If a whole procedure ends without a winner, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-11-07.  
  **Happened** 2025-05-13, 2 days later: FILM COMMISSION TORINO-PIEMONTE, PROCEDURA NEGOZIATA AI SENSI DELL'ART. 50, COMMA 1, LETT. E), DEL D.LGS. N. 36/2023, PER L'AFFIDAMENTO DEL SERVIZIO DI UFFICIO STAMPA PER LA FONDAZIONE FILM COMMISSION TORINO PIEMONTE. [anacg:CONSIP_RDO_5352410](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B6D281F982)
- **Saw** 2025-08-17: COMUNE DI ALA, Procedure 6b793d95-9e65-42ab-9df6-37c24f0f231a (1 lot) ended "cancelled after opening": OP91 - COLLEGAMENTO AD ALA CON IL PERCORSO CICLO - PEDONALE VALLE DELL'ADIGE (OPERA C-73). [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B76E56907D)  
  **Predicted** If a whole procedure ends without a winner, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2026-02-13.  
  **Happened** 2025-10-02, 46 days later: COMUNE DI ALA, OP91 - COLLEGAMENTO AD ALA CON IL PERCORSO CICLO - PEDONALE VALLE DELL'ADIGE (OPERA C-73). [anacg:34ddfac7-51d9-4a28-af30-97ec1faf26ae](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B87C04193C)
- **Saw** 2025-10-07: ESTAR (ENTE DI SUPPORTO TECNICO AMMINISTRATIVO REGIONALE), Procedure 8a0968c2-70cc-4d3d-8018-e4c31cb6e68c (1 lot) ended "cancelled after opening": ESTAR RICHIESTA PREVENTIVO 115F-25 ATORVASTATINA VARI DOSAGGI. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B859556A70)  
  **Predicted** If a whole procedure ends without a winner, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2026-04-05.  
  **Happened** 2025-10-12, 5 days later: ESTAR (ENTE DI SUPPORTO TECNICO AMMINISTRATIVO REGIONALE), ESTAR RICHIESTA PREVENTIVO 115F-25 ATORVASTATINA VARI DOSAGGI. [anacg:c0ae9886-f297-482a-8087-1768afc7567f](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B89AD46381)

Signals with no tender (false alarms): 2024-03-02 COMANDO LEGIONE CARABINIERI MARCHE ANCONA; 2025-01-18 AZIENDA UNITA' SANITARIA LOCALE TOSCANA CENTRO; 2025-06-01 HERAMBIENTE S.P.A..
Tenders with no signal (misses): [anacg:d65a3f8f-d82c-403c-ad4c-34ca08ef0124](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=BD9A2590CC) 2026-10-31; [anacg:531437_162745](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=BD9A447873) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-10-31; plus lab/corpus_extra/w4cd-ites-it-anac-procedures.jsonl (282624 tenders). Thresholds: lab/bench.py, top of file.
