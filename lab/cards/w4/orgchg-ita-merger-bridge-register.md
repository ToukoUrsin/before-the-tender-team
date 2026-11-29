# PARTIAL: Italy: a prolongation in the ANAC contract register tied to the buyer's own reorganisation

**Idea.** The same sentence as in the TED bridge signal, looked for in the Italian contract register (ANAC CIG open data): a 'proroga' or bridge contract whose object text names the buyer's own merger, founding or the transfer of the task, or the dissolved predecessor whose contract is carried on.
**Rule.** If an Italian buyer registers a prolongation or bridge contract for a service or supply contract (not an IT system) whose object names its own merger, founding, the transfer of the task or the dissolved predecessor, expect an open call from the same buyer or the named central body for the same object within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANAC open data, CIG records (dati.anticorruzione.it): object text of the procedure (oggetto_gara) of direct awards and negotiated procedures

**Verdict: PARTIAL.** fails: enough signals (19 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.21 to 4.67) over a baseline of 20%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.28 (95% interval 0.43 to 3.84) over a baseline of 20%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-04-24: before 38% (5 of 13), after 0% (0 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 32 in the file, 19 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 5 of 19 (95% interval 12% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 20%; n=10) |
| Baseline 2: matched organisations without the signal | 20% (74 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.00 (95% interval 0.21 to 4.67) |
| Lift over matched organisations | 1.28 (95% interval 0.43 to 3.84) |
| Lead time (signal to tender) | median 367.0 days; middle half 309.0 to 433.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 3343; caught 9 (0.3%); missed 3334 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: what kind of contract was prolonged or topped up
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["service or maintenance contract"] | 17 | 29% (5) | 0.3% (9 of 3343) | 1.00 |
| balanced | ["service or maintenance contract", "supply contract"] | 19 | 26% (5) | 0.3% (9 of 3343) | 1.00 |
| wide | ["service or maintenance contract", "supply contract", "IT system"] | 23 | 26% (6) | 0.3% (10 of 3343) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 19 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 12% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.21 to 4.67) over a baseline of 20%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.28 (95% interval 0.43 to 3.84) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 367.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-24: before 38% (5 of 13), after 0% (0 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-24: before 38% (5 of 13), after 0% (0 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (7 exact name, 1 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-01: AZIENDA USL TOSCANA NORD OVEST, Direct award or prolongation in the ANAC contract register tied to the buyer's own reorganisation (inherited contract of a dissolved predecessor): Sterilisation service for the former local health unit, awaiting the regional tender (PROROGA SERVIZIO DI STERILIZZAZIONE PER LA EX USL 12 PROROGA NELLE  (90427243E9). [source](https://dettaglio-cig.anticorruzione.it/cig/90427243E9)  
  **Predicted** If an Italian buyer registers a prolongation or bridge contract for a service or supply contract (not an IT system) whose object names its own merger, founding, the transfer of the task or the dissolved predecessor, expect an open call from the same buyer or the named central body for the same object within 730 days. Window closes 2024-01-01.  
  **Happened** 2023-01-03, 367 days later: ESTAR (ENTE DI SUPPORTO TECNICO AMMINISTRATIVO REGIONALE), FORNITURA DI MATERIALE PER STERILIZZAZIONE PER LE AZIENDE SANITARIE E OSPEDALIERO UNIVERSITARIE DELLA REGIONE TOSCANA. [anac:943115969C](https://dettaglio-cig.anticorruzione.it/cig/943115969C)
- **Saw** 2022-09-21: AZIENDA ULSS 9 SCALIGERA, Direct award or prolongation in the ANAC contract register tied to the buyer's own reorganisation (inherited contract of a dissolved predecessor): Energy / heat service for the sites of a former agency, awaiting the regional central contract (PROSECUZIONE DEL SERVIZIO CONSIP MIES 2 PER OSPEDALE S.BO (94158594A7). [source](https://dettaglio-cig.anticorruzione.it/cig/94158594A7)  
  **Predicted** If an Italian buyer registers a prolongation or bridge contract for a service or supply contract (not an IT system) whose object names its own merger, founding, the transfer of the task or the dissolved predecessor, expect an open call from the same buyer or the named central body for the same object within 730 days. Window closes 2024-09-20.  
  **Happened** 2023-11-28, 433 days later: AZIENDA ZERO, PROCEDURA APERTA TELEMATICA PER LA GESTIONE DEI VETTORI ENERGETICI DEGLI IMPIANTI DELLE AZIENDE SANITARIE DELLA REGIONE DEL VENETO (G.V.E.).. [anac:A02D9A71A2](https://dettaglio-cig.anticorruzione.it/cig/A02D9A71A2)
- **Saw** 2023-04-13: AZIENDA UNITA SANITARIA LOCALE UMBRIA N. 2, Direct award or prolongation in the ANAC contract register tied to the buyer's own reorganisation (inherited contract of a dissolved predecessor): Social and health care services for users of the former local agency territory (SERVIZI SOCIO SANITARI DI ASSISTENZA RESIDENZIALE, SEMIRESIDENZIALE E DOM (97598735FC). [source](https://dettaglio-cig.anticorruzione.it/cig/97598735FC)  
  **Predicted** If an Italian buyer registers a prolongation or bridge contract for a service or supply contract (not an IT system) whose object names its own merger, founding, the transfer of the task or the dissolved predecessor, expect an open call from the same buyer or the named central body for the same object within 730 days. Window closes 2025-04-12.  
  **Happened** 2023-06-30, 78 days later: AZIENDA UNITA SANITARIA LOCALE UMBRIA N. 2, SERVIZI DI ASSISTENZA RESIDENZIALE, SEMIRESIDENZIALE E DOMICILIARE DESTINATI A DIVERSE TIPOLOGIE DI UTENTI DELL'AZIENDA USL UMBRIA 2. [anac:9910202D64](https://dettaglio-cig.anticorruzione.it/cig/9910202D64)
- **Saw** 2023-08-17: AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE, Direct award or prolongation in the ANAC contract register tied to the buyer's own reorganisation (inherited contract of a dissolved predecessor): Transport of dialysis patients (convention of the former agency) (SERVIZIO DI TRASPORTO DI PAZIENTI IN TRATTAMENTO DIALITICO PRESSO LE STRUTTURE OSPEDALI (A00465E272). [source](https://dettaglio-cig.anticorruzione.it/cig/A00465E272)  
  **Predicted** If an Italian buyer registers a prolongation or bridge contract for a service or supply contract (not an IT system) whose object names its own merger, founding, the transfer of the task or the dissolved predecessor, expect an open call from the same buyer or the named central body for the same object within 730 days. Window closes 2025-08-16.  
  **Happened** 2025-07-04, 687 days later: AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE, FC24SER039 | PROCEDURA APERTA PER L'AFFIDAMENTO DEL SERVIZIO DI TRASPORTO DI PAZIENTI IN TRATTAMENTO DIALITICO DELL'AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE PER UN PERIODO DI 36 MESI.. [anac:B783556773](https://dettaglio-cig.anticorruzione.it/cig/B783556773)
- **Saw** 2024-03-12: AZIENDA SOCIO SANITARIA LOCALE N. 4 DELL'OGLIASTRA, Direct award or prolongation in the ANAC contract register tied to the buyer's own reorganisation (inherited contract of a dissolved predecessor): Temporary agency work for the local agencies and the regional agency (former single agency contract) (SERVIZIO DI SOMMINISTRAZIONE DI PRESTAZIONI DI LAVO (B0C5610F3B). [source](https://dettaglio-cig.anticorruzione.it/cig/B0C5610F3B)  
  **Predicted** If an Italian buyer registers a prolongation or bridge contract for a service or supply contract (not an IT system) whose object names its own merger, founding, the transfer of the task or the dissolved predecessor, expect an open call from the same buyer or the named central body for the same object within 730 days. Window closes 2026-03-12.  
  **Happened** 2025-01-15, 309 days later: AZIENDA REGIONALE DELLA SALUTE REGIONE SARDEGNA, AFFIDAMENTO DEL SERVIZIO DI SOMMINISTRAZIONE DI PRESTAZIONI DI LAVORO – A TEMPO DETERMINATO - DI PERSONALE APPARTENENTE A RUOLI E PROFILI PROFESSIONALI DIVERSI PER LE ESIGENZE DELLE AZIENDE DEL SSR. [anac:B4FBF0B867](https://dettaglio-cig.anticorruzione.it/cig/B4FBF0B867)

Signals with no tender (false alarms): 2023-02-10 AZIENDA SANITARIA TERRITORIALE DI ASCOLI PICENO (9652423770); 2023-12-22 AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE (A0547BEF00); 2024-06-18 AZIENDA SANITARIA UNIVERSITARIA FRIULI CENTRALE (B219FF32C7).
Tenders with no signal (misses): [anac:BD8D9985F2](https://dettaglio-cig.anticorruzione.it/cig/BD8D9985F2) 2026-10-29; [ted:748696-2026](https://ted.europa.eu/en/notice/-/detail/748696-2026) 2026-10-28; [anac:BD83D0C62F](https://dettaglio-cig.anticorruzione.it/cig/BD83D0C62F) 2026-10-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-10-30; plus lab/corpus_extra/w4oc-it-anac-open-calls.jsonl (130197 tenders). Thresholds: lab/bench.py, top of file.
