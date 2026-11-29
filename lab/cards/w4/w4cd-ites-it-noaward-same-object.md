# PARTIAL: Italy: a whole procedure ends not awarded or with no operator selected and the same buyer opens a new one for a near-identical object

**Idea.** When an Italian procedure runs to the end and nobody is selected (outcome "non aggiudicata" or "non e stato selezionato alcun operatore"), the need stays: the same buyer opens a new procedure of the same contract type for a near-identical object, later than after a cancellation by the buyer.
**Rule.** If a whole procedure ends not awarded or with no operator selected, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANAC open data (BDNCP): dataset cig (monthly)

**Verdict: PARTIAL.** fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 2677 in the file, 2677 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 422 of 2677 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.6% (organisation level; after the signal: 16%; n=2677) |
| Baseline 2: matched organisations without the signal | 0% (977 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 3.43 (95% interval 2.83 to 4.17) |
| Lift over matched organisations | 845.00 (95% interval 52.79 to 13525.30) |
| Lead time (signal to tender) | median 28.0 days; middle half 10.0 to 60.0; 49% at least 30 days ahead (n=422) |
| Real tenders in scope | 193722; caught 453 (0.2%); missed 193269 |
| Of those in Viran's dataset | 205 in scope, 0 caught |

## What to tune: how long we wait for the new procedure
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2677 | 13% (359) | 0.2% (376 of 193722) | 5.72 |
| balanced | 180 | 2677 | 16% (422) | 0.2% (453 of 193722) | 3.43 |
| wide | 365 | 2635 | 19% (495) | 0.3% (551 of 193722) | 1.79 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2677 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 14% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.43 (95% interval 2.83 to 4.17) over a baseline of 4.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 845.00 (95% interval 52.79 to 13525.30) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2677 of 2677 dates are estimates; scored 4 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-04: before 16% (295 of 1877), after 16% (127 of 800)

## Leakage
- Signals with any linked tender: 518. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 84 (20%). Signals dated by an archive copy or an estimate: 2677. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-04: before 16% (295 of 1877), after 16% (127 of 800). Holds.

## Organisations
- 1352 organisations in the signals, 1352 found as buyers in the corpus (549 exact name, 0 by name inside name, 0 by key words, 803 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-08: DIOCESI DI LOCRI-GERACE, Procedure ccdc8100-b411-45a3-a179-35f677688457@1593-G-2 (1 lot) ended "not awarded": SUA PER LA DIOCESI DI LOCRI GERACE. PNRR – MISSIONE 1 – DIGITALIZZAZIONE, INNOVAZIONE, COMPETITIVITÀ E CULTURA, COMPONENTE 3 – CULTURA 4.0 (M1C3), MISURA 2 RIGE. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B2AAAE5D36)  
  **Predicted** If a whole procedure ends not awarded or with no operator selected, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-03-07.  
  **Happened** 2024-09-18, 10 days later: DIOCESI DI LOCRI-GERACE, SUA PER LA DIOCESI DI LOCRI GERACE. PNRR – MISSIONE 1 – DIGITALIZZAZIONE, INNOVAZIONE, COMPETITIVITÀ E CULTURA, COMPONENTE 3 – CULTURA 4.0 (M1C3), MISURA 2 RIGENERAZIONE DI PICCOLI SITI CULTURALI, PATRIMONIO CULTURALE, RELIGIOSO E RURALE, INVESTIMENTO 2.4: SICUREZZA SISMICA NEI LUOGHI DI CULTO, REST. [anacg:54522ae0-613c-4771-ad18-07943f123213@1593-G-34](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B3136EB662)
- **Saw** 2024-10-14: COMUNE DI COSSATO, Procedure CONSIP_RDO_4682096 (1 lot) ended "not awarded": COPIA DI COPIA DI INTERVENTI SULLE AREE SOGGETTE A LIMITAZIONE DEL TRAFFICO. REALIZZAZIONE DI PERCORSI CICLABILI E AREE PEDONALI: RIGENERARE IL CUORE URBANO. PR. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B336AF6CE6)  
  **Predicted** If a whole procedure ends not awarded or with no operator selected, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-04-12.  
  **Happened** 2024-11-11, 28 days later: COMUNE DI COSSATO, 4 PROCEDURA. INTERVENTI SULLE AREE SOGGETTE A LIMITAZIONE DEL TRAFFICO. REALIZZAZIONE DI PERCORSI CICLABILI E AREE PEDONALI: RIGENERARE IL CUORE URBANO. PROPRIETÀ EX ENEL: PLACE MAKING E TRASFORMAZIONE DELL'AREA ABBANDONATA ACQUISTATA IN ASTA FALLIMENTARE IN UN NUOVO LUOGO APERTO E INCLUSIVO. DEMOLI. [anacg:CONSIP_RDO_4810293](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B431929C21)
- **Saw** 2024-12-01: COMUNE DI PISTOIA, Procedure start_07/11/2024 17:10:42_047528/2024 (1 lot) ended "not awarded": LAVORI CONSERVATIVI SU MATERIALE ARCHIVISTICO A MEZZO LIOFILIZZAZIONE. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B42FD22B22)  
  **Predicted** If a whole procedure ends not awarded or with no operator selected, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-05-30.  
  **Happened** 2024-12-04, 3 days later: COMUNE DI PISTOIA, LAVORI CONSERVATIVI SU MATERIALE ARCHIVISTICO A MEZZO LIOFILIZZAZIONE. [anacg:start_29/11/2024 11:54:53_052354/2024](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B4992BED66)
- **Saw** 2025-03-14: COMANDO GENIO PRESSO LA CASERMA ETTORE ROSSO, Procedure CONSIP_RDO_5117969 (1 lot) ended "not awarded": PROCEDURA NEGOZIATA SENZA PUBBLICAZIONE DI UN BANDO DI GARA AI SENSI DELL ART 187 COMMA 1 DEL D LGS N 36 DEL 2023 PER L'AFFIDAMENTO IN CONCESSIONE DEL SERVIZIO . [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B5B9DC5B57)  
  **Predicted** If a whole procedure ends not awarded or with no operator selected, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2025-09-10.  
  **Happened** 2025-05-13, 60 days later: COMANDO GENIO PRESSO LA CASERMA ETTORE ROSSO, PROCEDURA NEGOZIATA SENZA PUBBLICAZIONE DI UN BANDO DI GARA AI SENSI DELL ART 187 COMMA 1 DEL D LGS N 36 DEL 2023 PER L'AFFIDAMENTO IN CONCESSIONE DEL SERVIZIO DI FORNITURA E VENDITA, MEDIANTE APPARECCHI DI DISTRIBUZIONE AUTOMATICA, DI BEVANDE CALDE, FREDDE E SNACK, DI DURATA QUADRIENNALE, PRESSO IL. [anacg:CONSIP_RDO_5354268](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B6D4BF4B4E)
- **Saw** 2025-07-28: SCUOLA CIVICA DI MUSICA ALESSANDRA SABA, Procedure CONSIP_RDO_5493115 (1 lot) ended "not awarded": SERVIZIO DI GESTIONE DELL'ATTIVITÀ FORMATIVA, ORGANIZZATIVA E AMMINISTRATIVA DELL'ISTITUZIONE SCUOLA CIVICA DI MUSICA AA.SS. 2025-2026 - 2026-2027. [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B78CF1FFC4)  
  **Predicted** If a whole procedure ends not awarded or with no operator selected, expect a new procedure from the same buyer, same contract type, with at least 70% of the same words in the object (all words, and the words that are not routine wording of that buyer; codes and numbers, where both objects have them, must share one), within 365 days. Window closes 2026-01-24.  
  **Happened** 2025-11-11, 106 days later: SCUOLA CIVICA DI MUSICA ALESSANDRA SABA, SERVIZIO DI GESTIONE ATTIVITA FORMATIVA, ORGANIZZATIVA E AMMINISTRATIVA ISTITUZIONE SCUOLA CIVICA DI MUSICA AA.SS. 2025_2026 E 2026_2027. [anacg:CONSIP_RDO_5795691](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B90A121BFE)

Signals with no tender (false alarms): 2024-03-15 ASSOCIAZIONE CONSORTILE (EX ART. 30 TUEL) TRA I COMUNI DI ALBISOLA SUPERIORE (ENTE CAPOFILA), ALBISSOLA MARINA E CELLE LIGURE; 2025-02-21 AZIENDA OSPEDALIERA DI PERUGIA SANTA MARIA DELLA MISERICORDIA; 2025-06-23 COMUNE DI MONTESCAGLIOSO.
Tenders with no signal (misses): [anacg:531437_162745](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=BD9A447873) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-10-31; plus lab/corpus_extra/w4cd-ites-it-anac-procedures.jsonl (282624 tenders). Thresholds: lab/bench.py, top of file.
