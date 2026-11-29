# PROVEN: Italy: procurement-support contract with a project code (CUP), then the works tender with the same CUP (advertised or by invitation)

**Idea.** When an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4742 in the file, 3265 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 902 of 3265 (95% interval 26% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 85% (organisation level; after the signal: 84%; n=3112) |
| Baseline 2: matched organisations without the signal | 77% (1166 control organisations) |
| Same organisations, same length of time just before the signal | 85% |
| Lift over random days | 0.99 (95% interval 0.97 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.10 (95% interval 1.07 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 10 of 1377 codes ever seen in a notice |
| Lead time (signal to tender) | median 176.0 days; middle half 78.2 to 334.5; 91% at least 30 days ahead (n=902) |
| Real tenders in scope | 88218; caught 1314 (1.5%); missed 86904 |
| Of those in Viran's dataset | 59 in scope, 1 caught |

## What to tune: 0.9 = the support contract has an engineering CPV (71), 0.6 = any CPV
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 1938 | 36% (699) | 1.1% (1013 of 88218) | 1.04 |
| balanced | 0.6 | 3265 | 28% (902) | 1.5% (1314 of 88218) | 0.99 |
| wide | 0.6 | 3265 | 28% (902) | 1.5% (1314 of 88218) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3265 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 26% to 29% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1359 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.97 to 1.01) over a baseline of 85%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2901 of 4742 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 176.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-28: before 29% (654 of 2285), after 25% (248 of 980)

## Leakage
- Signals with any linked tender: 1359. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 16 (1.8%). Signals dated by an archive copy or an estimate: 2901. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1377; already in a notice on or before the signal date: 10; only ever in awards, direct awards or prior notices (no call): 18.

## Out of time
- cut 2023-08-28: before 29% (654 of 2285), after 25% (248 of 980). Holds.

## Organisations
- 2201 organisations in the signals, 2109 found as buyers in the corpus (2052 exact name, 38 by name inside name, 19 by key words, 0 by national id); 92 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-07: REGIONE AUTONOMA FRIULI-VENEZIA GIULIA, AFF. DIRETTO INCARICO SUPPORTO AL RUP VERIFICA 2 PROG. ESECUTIVI EVENTO EYOF FVG 2023 (D37G20000090002). [source](https://dettaglio-cig.anticorruzione.it/cig/8955751784)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2023-12-07.  
  **Happened** 2022-06-01, 176 days later: CENTRALE COMMITTENZA RETE DELLE STAZIONI APPALTANTI DEL FRIULI VENEZIA GIULIA, AFFIDAMENTO DEI LAVORI PER L’EVENTO EYOF FVG 2023 – INTERVENTO IN COMUNE DI PONTEBBA. [anac:92536311E0](https://dettaglio-cig.anticorruzione.it/cig/92536311E0)
- **Saw** 2022-11-18: COMUNE DI MONTALBANO IONICO, SUPPORTO AL RUP LAVORI DI MESSA IN SICUREZZA DI VIA ERACLEA MEDIANTE INTERVENTI DI REGIMENTAZIONE IDRAULICA SUPERFICIALE E PROFONDA (I37H22000620001). [source](https://dettaglio-cig.anticorruzione.it/cig/943842745B)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2024-11-17.  
  **Happened** 2023-10-17, 333 days later: CENTRALE UNICA COMMITTENZA C.U.C., LAVORI DI 'MESSA IN SICUREZZA DI VIA ERACLEA MEDIANTE INTERVENTI DI REGIMENTAZIONE IDRAULICA SUPERFICIALE E PROFONDA'. [anac:A01CD22AC1](https://dettaglio-cig.anticorruzione.it/cig/A01CD22AC1)
- **Saw** 2023-06-14: CTM SPA, SUPPORTO LEGALE AL RUP PER GESTIONE PROCEDURE PNRR (G20J22000000006). [source](https://dettaglio-cig.anticorruzione.it/cig/9795638034)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-06-13.  
  **Happened** 2024-10-16, 490 days later: CTM SPA, APPALTO INTEGRATO PER LA PROGETTAZIONE E REALIZZAZIONE DELLE INFRASTRUTTURE DI SUPPORTO ALL'ALIMENTAZIONE ELETTRICA DEGLI AUTOBUS ACQUISITI NELL'AMBITO DEL FINANZIAMENTO PNRR. [anac:B36F6906E4](https://dettaglio-cig.anticorruzione.it/cig/B36F6906E4)
- **Saw** 2023-08-29: COMUNE DI CASTEL SAN PIETRO ROMANO, SUPPORTO SPECIALISTICO AL RUP DI CARATTERE TECNICO- OPERATIVO COME CONSULENZA LEGALE ED AMMINISTRATIVA ESSENZIALE PER LA GESTIONE DEL PROGETTO (I61G22000000006). [source](https://dettaglio-cig.anticorruzione.it/cig/99702942E4)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-08-28.  
  **Happened** 2023-09-29, 31 days later: COMUNE DI CASTEL SAN PIETRO ROMANO, SISTEMAZIONE E COMPLETAMENTO DELL'OSTELLO DI GUADAGNOLO. [anac:A01735F7E3](https://dettaglio-cig.anticorruzione.it/cig/A01735F7E3)
- **Saw** 2023-10-05: COMUNE DI TEULADA, SERVIZI TECNICI PER LE FUNZIONI DI DIRETTORE OPERATIVO E SUPPORTO AL RUP IN FASE DI ESECUZIONE DEI LAVORI DI MANUTENZIONE STRAORDINARIA DEL FABBRICATO CASA EX COMBATTENTI DI VIA UMBERTO AL FINE DELLA RICONVERSIONE E ADEG (I32C22000880001). [source](https://dettaglio-cig.anticorruzione.it/cig/A007DFA65C)  
  **Predicted** If an Italian buyer registers a contract for support to the buyer's project officer (supporto al RUP), project management or help with the tender documents carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-10-04.  
  **Happened** 2023-12-22, 78 days later: COMUNE DI TEULADA, PROCEDURA NEGOZIATA AI SENSI DELL'ART. 51, COMMA 1, LETT. 2.2 DELLA LEGGE N. 108 DEL 29/07/2021 PER L'AFFIDAMENTO DEI LAVORI DI MANUTENZIONE STRAORDINARIA DEL FABBRICATO CASA EX COMBATTENTI DI VIA UMBERTO I^ A TEULADA, AL FINE DELLA RICONVERSIONE E ADEGUAMENTO A CENTRO AMBULATORIALE.. [anac:A0427FC7E7](https://dettaglio-cig.anticorruzione.it/cig/A0427FC7E7)

Signals with no tender (false alarms): 2020-02-19 COMUNE DI VALTORTA (D83B19000080002); 2023-03-02 COMUNE DI MONTEFORTE IRPINO (J46J22000020001); 2023-08-16 COMUNE DI PRATIGLIONE (F51F22009040006).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670900-2026](https://ted.europa.eu/en/notice/-/detail/670900-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.
