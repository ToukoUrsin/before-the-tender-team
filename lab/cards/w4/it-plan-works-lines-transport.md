# PROVEN: Italy: works programme lines for transport infrastructure, first year, not yet tendered

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a transport infrastructure works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12799 in the file, 12650 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 1948 of 12650 (95% interval 15% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 88%; n=10842) |
| Baseline 2: matched organisations without the signal | 74% (716 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.19 (95% interval 1.18 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 4380 codes ever seen in a notice |
| Lead time (signal to tender) | median 173.0 days; middle half 78.0 to 266.0; 90% at least 30 days ahead (n=1948) |
| Real tenders in scope | 49641; caught 1950 (3.9%); missed 47691 |
| Of those in Viran's dataset | 63 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 12729 | 8.0% (1019) | 2.1% (1022 of 49641) | 0.96 |
| balanced | 365 | 12650 | 15% (1948) | 3.9% (1950 of 49641) | 1.00 |
| wide | 540 | 12487 | 20% (2497) | 5.2% (2563 of 49641) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 12650 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 15% to 16% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 3250 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.00) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 173.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-10: before 14% (1274 of 8924), after 18% (674 of 3726)

## Leakage
- Signals with any linked tender: 3250. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 58 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4380; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 1130.

## Out of time
- cut 2024-06-10: before 14% (1274 of 8924), after 18% (674 of 3726). Holds.

## Organisations
- 2745 organisations in the signals, 2705 found as buyers in the corpus (1733 exact name, 8 by name inside name, 7 by key words, 957 by national id); 40 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-09: COMUNE DI PESCARA, COMPLETAMENTO RIFACIMENTO MARCIAPIEDI SAN SILVESTRO (L00124600685202000004). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=87950)  
  **Predicted** If a buyer lists a transport infrastructure works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2024-11-08.  
  **Happened** 2023-12-11, 32 days later: COMUNE DI PESCARA, LAVORI MESSA IN SICUREZZA E ADEGUAMENTO SAN SILVESTRO. [anac:A038899036](https://dettaglio-cig.anticorruzione.it/cig/A038899036)
- **Saw** 2023-12-21: COMUNE DI MODIGLIANA, Messa in sicurezza a seguito degli eventi del maggio 2023 mediante verifiche strutturali e ripristini dei ponti di Via Corbari, Via Colombarina, Via Torricelli, Via Gramsci, Via C.A. Dalla Chiesa, Via Don Giovanni Verità, Via Nenni, Via Marradese (L80002730408202400007). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=90486)  
  **Predicted** If a buyer lists a transport infrastructure works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2024-12-20.  
  **Happened** 2024-09-12, 266 days later: SOGESID SPA, PROCEDURA NEGOZIATA SENZA BANDO PER L'AFFIDAMENTO DEGLI INTERVENTI DI RICOSTRUZIONE DEL PONTE VIA CARLO ALBERTO DALLA CHIESA LOC. CA' STRONCHINO MODIGLIANA (FC), MEDIANTE DEMOLIZIONE DELLA SPALLA IN SINISTRA IDRAULICA E RIMOZIONE DELL'IMPALCATO COLLASSATO, RICOSTRUZIONE DI NUOVA CAMPATA E RAFFORZAME. [anac:B30384FA24](https://dettaglio-cig.anticorruzione.it/cig/B30384FA24)
- **Saw** 2024-01-04: COMUNE DI MATERA, PSR - BASILICATA 2014/2020 - MISURA 4 - INVESTIMENTI IN IMMOBIZZAZIONI MATERIALI. OPERAZIONE 4.3.1.: SOSTEGNO PER INVESTIMENTI IN INFRASTRUTTURE NECESSARIE ALL'ACCESSO AI TERRENI AGRICOLI. INTERVENTI DI RISTRUTTURAZIONE E MESSA IN SICUREZZA DELLA RETE VIARIA PUBBLICA DENOMINATA "STRADA VICINALE DELL (L80002870774202300002). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=91135)  
  **Predicted** If a buyer lists a transport infrastructure works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-03.  
  **Happened** 2024-03-22, 78 days later: COMUNE DI MATERA, PSR - BASILICATA 2014 - 2020 - MISURA 4 - OPERAZIONE 4.3.1. PROCEDURA NEGOZIATA SENZA PREVIA PUBBLICAZIONE DEL BANDO DI GARA AI SENSI DELL'ART. 50, COMMA 1, LETT. C, DEL D.LGS. N. 36/2023 PER L'AFFIDAMENTO DEI LAVORI AD OGGETTO:INTERVENTI DI RISTRUTTURAZIONE E MESSA IN SICUREZZA DELLA RETE VIARIA PU. [anac:B0F30A21FC](https://dettaglio-cig.anticorruzione.it/cig/B0F30A21FC)
- **Saw** 2024-01-22: COMUNE DI GORNO, FORMAZIONE AREA DI SOSTA AL SERVIZIO DEL POLO SOCIO CULTURALE E DELLE ATTIVITA' TURISTICO MUSEALI (L00652160169202400001). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92438)  
  **Predicted** If a buyer lists a transport infrastructure works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-21.  
  **Happened** 2024-12-11, 324 days later: PROVINCIA DI BERGAMO, INTERVENTO DI FORMAZIONE AREA DI SOSTA AL SERVIZIO DEL POLO SOCIO CULTURALE E ATTIVITÀ TURISTICO MUSEALI ECOMUSEO MINIERE DI GORNO. [anac:B4C1F4F136](https://dettaglio-cig.anticorruzione.it/cig/B4C1F4F136)
- **Saw** 2024-02-09: PROVINCIA DI REGGIO EMILIA, Intervento di manutenzione straordinaria del ponte sul Rio Groppo, sulla SP37 al km 1+400 in Comune di Albinea DM 225/2021. (L00209290352202400027). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=93574)  
  **Predicted** If a buyer lists a transport infrastructure works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-02-08.  
  **Happened** 2024-07-31, 173 days later: PROVINCIA DI REGGIO EMILIA, PONTE SP 37 RIO GROPPO. [anac:B2A8D0DC7C](https://dettaglio-cig.anticorruzione.it/cig/B2A8D0DC7C)

Signals with no tender (false alarms): 2023-07-06 COMUNE DI VILLANOVA DEL GHEBBO (L82000570299202200005); 2024-01-30 ROMA CAPITALE (L02438750586202300793); 2024-05-20 AUTORITA' DI SISTEMA PORTUALE DEL MARE ADRIATICO CENTRO-SETTENTRIONALE (L92033190395202400012).
Tenders with no signal (misses): [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30; [ted:753151-2026](https://ted.europa.eu/en/notice/-/detail/753151-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.
