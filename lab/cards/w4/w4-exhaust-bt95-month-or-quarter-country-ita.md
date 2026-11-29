# DEAD: TED next-notice field (day, month or quarter stated), buyers in ITA

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.90, interval 0.59 to 1.38, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 313 in the file, 233 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 34 of 233 (95% interval 11% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 15%; n=233) |
| Baseline 2: matched organisations without the signal | 5.0% (438 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 0.90 (95% interval 0.59 to 1.38) |
| Lift over matched organisations | 2.85 (95% interval 1.52 to 5.35) |
| Lead time (signal to tender) | median 784.0 days; middle half 582.0 to 1102.8; 100% at least 30 days ahead (n=34) |
| Real tenders in scope | 4825; caught 45 (0.9%); missed 4780 |
| Of those in Viran's dataset | 28 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 240 | 7.9% (19) | 0.5% (24 of 4825) | 0.68 |
| balanced | 90 | 233 | 15% (34) | 0.9% (45 of 4825) | 0.90 |
| wide | 270 | 191 | 31% (59) | 1.8% (89 of 4825) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 233 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 11% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.90 (95% interval 0.59 to 1.38) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.85 (95% interval 1.52 to 5.35) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 784.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-05: before 14% (22 of 163), after 17% (12 of 70)

## Leakage
- Signals with any linked tender: 82. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 313.

## Out of time
- cut 2022-12-05: before 14% (22 of 163), after 17% (12 of 70). Holds.

## Organisations
- 166 organisations in the signals, 166 found as buyers in the corpus (147 exact name, 0 by name inside name, 0 by key words, 19 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-21: Trapani Servizi S.p.A., Servizio di prelievo, trasporto e smaltimento presso impianti all'uopo autorizzati del percolato (EER 19.07.03) e delle soluzioni acquose (EER 16.10.0 | Estimated timing for further notices: Maggio 2023 | parsed window 2023-05-01..2023-05-31 (month) (653431-2021). [source](https://ted.europa.eu/en/notice/-/detail/653431-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-07-05, 561 days later: Trapani Servizi S.p.A., Servizio di prelievo, trasporto e conferimento c/o impianti di recupero regionali e/o extra regionali, ovvero c/o impianti di smaltimento extraregionali all’uopo autorizzati, dei rifiuti EER 19.12.12. [ted:402568-2023](https://ted.europa.eu/en/notice/-/detail/402568-2023)
- **Saw** 2022-03-18: SISTEMA AMBIENTE PROVINCIA DI NAPOLI SPA, ACCORDO QUADRO PER IL SERVIZIO DI RECUPERO E RELATIVO TRASPORTO A DESTINO IN AMBITO NAZIONALE/COMUNITARIO DEI RIFIUTI AVENTI CODICI EER 19.12.12 | Estimated timing for further notices: Gennaio 2023 | parsed window 2023-01-01..2023-01-31 (month) (142505-2022). [source](https://ted.europa.eu/en/notice/-/detail/142505-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-04-16.  
  **Happened** 2022-12-28, 285 days later: SISTEMA AMBIENTE PROVINCIA DI NAPOLI SPA, PROCEDURA APERTA, SUDDIVISA IN 4 LOTTI, PER CONCLUSIONE ACCORDO QUADRO PER IL SERVIZIO DI RECUPERO E TARSPORTO IN AMBITO NAZIONALE E COMUNITARIO DI RIFIUTI EER 19.12.12. [ted:730226-2022](https://ted.europa.eu/en/notice/-/detail/730226-2022)
- **Saw** 2022-05-13: Comune di Reggio nell'Emilia, Procedura aperta per l’affidamento dei servizi di supporto alle attivita’ pomeridiane all’interno dei nidi e delle scuole dell’infanzia comunali - CPV | Estimated timing for further notices: entro 01/08/2025 | parsed window 2025-08-01..2025-08-01 (date) (255757-2022). [source](https://ted.europa.eu/en/notice/-/detail/255757-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-30.  
  **Happened** 2025-05-13, 1096 days later: COMUNE DI REGGIO NELL'EMILIA, APPALTO PER L’ACQUISTO DI POSTI NIDO D'INFANZIA. [ted:305757-2025](https://ted.europa.eu/en/notice/-/detail/305757-2025)
- **Saw** 2023-04-05: COVAR14, servizio di TRASPORTO, TRATTAMENTO E RECUPERO DELLA FRAZIONE VERDE (COD. CER 20 02 01) RACCOLTA NEL TERRITORIO DEL CO.VA.R 14 nel rispetto dei CAM. | Estimated timing for further notices: MARZO 2026 | parsed window 2026-03-01..2026-03-31 (month) (203528-2023). [source](https://ted.europa.eu/en/notice/-/detail/203528-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-05-29, 1150 days later: COVAR14, PROCEDURA APERTA DEL SERVIZIO DI RECUPERO E/O RECUPERO E TRATTAMENTO DEL RIFIUTO ORGANICO ( CER 20 01 08) RACCOLTO NEL TERRITORIO DEL COVAR 14 NEL RISPETTO DEI CAM.. [ted:367730-2026](https://ted.europa.eu/en/notice/-/detail/367730-2026)
- **Saw** 2023-09-19: Agenzia Territoriale per la Casa del Piemonte Sud, Servizio di conduzione e manutenzione ordinaria e lavori di manutenzione straordinaria degli impianti ascensore nei fabbricati di proprietà o in gesti | Estimated timing for further notices: settembre 2025 | parsed window 2025-09-01..2025-09-30 (month) (562483-2023). [source](https://ted.europa.eu/en/notice/-/detail/562483-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-14.  
  **Happened** 2025-10-21, 763 days later: Agenzia Territoriale per la Casa del Piemonte Sud, Servizio di conduzione e manutenzione ordinaria e lavori di manutenzione straordinaria degli impianti ascensore nei fabbricati di proprietà o in gestione all'A.T.C. per il biennio 2025-2027. [ted:690530-2025](https://ted.europa.eu/en/notice/-/detail/690530-2025)

Signals with no tender (false alarms): 2023-01-27 A.Se.R. S.p.A. - Azienda Servizi del Rhodense (55879-2023); 2021-03-17 Unione delle Terre d'Argine (133502-2021); 2022-02-16 SISTEMA AMBIENTE PROVINCIA DI NAPOLI SPA (83878-2022).
Tenders with no signal (misses): [ted:824816-2026](https://ted.europa.eu/en/notice/-/detail/824816-2026) 2026-11-27; [ted:825951-2026](https://ted.europa.eu/en/notice/-/detail/825951-2026) 2026-11-27; [ted:826364-2026](https://ted.europa.eu/en/notice/-/detail/826364-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
