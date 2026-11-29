# PROVEN: Italy: works programme lines planned for the first year and not yet tendered

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 40959 in the file, 40487 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 5761 of 40487 (95% interval 14% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 87% (organisation level; after the signal: 88%; n=23018) |
| Baseline 2: matched organisations without the signal | 72% (950 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.21 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 12931 codes ever seen in a notice |
| Lead time (signal to tender) | median 170.0 days; middle half 78.0 to 266.0; 90% at least 30 days ahead (n=5761) |
| Real tenders in scope | 73625; caught 5939 (8.1%); missed 67686 |
| Of those in Viran's dataset | 159 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 40750 | 7.4% (3036) | 4.2% (3112 of 73625) | 0.95 |
| balanced | 365 | 40487 | 14% (5761) | 8.1% (5939 of 73625) | 1.00 |
| wide | 540 | 39925 | 18% (7381) | 10% (7730 of 73625) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40487 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 14% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 13 of 9629 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 87%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 170.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-17: before 13% (3723 of 28403), after 17% (2038 of 12084)

## Leakage
- Signals with any linked tender: 9629. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 152 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 12931; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 3302.

## Out of time
- cut 2024-06-17: before 13% (3723 of 28403), after 17% (2038 of 12084). Holds.

## Organisations
- 4323 organisations in the signals, 4230 found as buyers in the corpus (2668 exact name, 25 by name inside name, 18 by key words, 1519 by national id); 93 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-21: COMUNE DI MODIGLIANA, Messa in sicurezza a seguito degli eventi del maggio 2023 di strade vicinali vallata Acerreta (L80002730408202400017). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=90486)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2024-12-20.  
  **Happened** 2024-09-12, 266 days later: SOGESID SPA, PROCEDURA NEGOZIATA SENZA BANDO PER L'AFFIDAMENTO DEGLI INTERVENTI DI RICOSTRUZIONE DEL PONTE VIA CARLO ALBERTO DALLA CHIESA LOC. CA' STRONCHINO MODIGLIANA (FC), MEDIANTE DEMOLIZIONE DELLA SPALLA IN SINISTRA IDRAULICA E RIMOZIONE DELL'IMPALCATO COLLASSATO, RICOSTRUZIONE DI NUOVA CAMPATA E RAFFORZAME. [anac:B30384FA24](https://dettaglio-cig.anticorruzione.it/cig/B30384FA24)
- **Saw** 2024-01-16: COMUNE DI MONTEPULCIANO, AMPLIAMENTO CIMITERO DI GRACCIANO E MANUTENZIONE STRAORDINARIA COPERTURA LOCULI ESISTENTI (L00223000522201900014). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92000)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-15.  
  **Happened** 2024-12-05, 324 days later: COMUNE DI MONTEPULCIANO,  42.24.MON. LAVORI DI AMPLIAMENTO DEL CIMITERO DI GRACCIANO PER LA REALIZZAZIONE DI NUOVI LOCULI E RIFACIMENTO DELLA COPERTURA DI QUELLI ESISTENTI – CUP B78C22001070006. COMUNE DI MONTEPULCIANO. [anac:B49B190C6F](https://dettaglio-cig.anticorruzione.it/cig/B49B190C6F)
- **Saw** 2024-03-12: PROVINCIA DI PESARO E URBINO, MIT. DM 123/2020. ANNO 2024. LAVORI DI STRAORDINARIA MANUTENZIONE PER IL RIPRISTINO DELLA SICUREZZA STRADALE INTERVENTI SUI PIANI VIABILI ,PERTINENZE E DISSESTI DELLA PIATTAFORMA STRADALE ZONA V3A (L00212000418202200019). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=95191)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-03-12.  
  **Happened** 2024-08-29, 170 days later: PROVINCIA DI PESARO E URBINO, MIT 02604.20.PU - D.M. N° 123 DEL 19/03/2020. LAVORI DI STRAORDINARIA MANUTENZIONE PER IL RIPRISTINO DELLA SICUREZZA STRADALE INTERVENTI SUI PIANI VIABILI, PERTINENZE, OPERE D'ARTE E DISSESTI DELLA PIATTAFORMA STRADALE ZONA V3A PARTE SUD (CUP B27H20012030001) - ANNO 2024. [anac:B2E1891453](https://dettaglio-cig.anticorruzione.it/cig/B2E1891453)
- **Saw** 2024-03-27: COMUNE DI CERNOBBIO, BRIGLIA E LAMINAZIONE TORRENTE GREGGIO E TORRENTE COLETTA E RIPRISTINO TRATTI ARGINATURA (L00432060135202300006). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=96030)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-03-27.  
  **Happened** 2024-06-13, 78 days later: STAZIONE APPALTANTE PROVINCIALE DI COMO, SAP/COMO - COMUNE DI CERNOBBIO. LAVORI DI BRIGLIA E LAMINAZIONE TORRENTE GREGGIO E TORRENTE COLETTA ERIPRISTINO TRATTI ARGINATURA LOTTO II - FINANZIATO DALL'UNIONE EUROPEA NEXT GENERATION EU (PNRR) MISSIONE 2COMPONENTE 4 SUB-INVESTIMENTO 2.1B. [anac:B21152BC22](https://dettaglio-cig.anticorruzione.it/cig/B21152BC22)
- **Saw** 2024-07-11: ENTE DI GESTIONE DELLE AREE PROTETTE DEI PARCHI REALI, LAVORI DI RIPRISTINO SITUAZIONI DI DISSESTO E MIGLIORAMENTO DELLA SENTIERISTICA NELL'AREA REGIONALE DEL PARCO NATURALE LA MANDRIA (L01699930010202400003). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100218)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-07-11.  
  **Happened** 2024-08-09, 29 days later: ENTE DI GESTIONE DELLE AREE PROTETTE DEI PARCHI REALI, LAVORI DI RIPRISTINO SITUAZIONI DI DISSESTO E MIGLIORAMENTO DELLA SENTIERISTICA NELL'AREA REGIONALE DEL PARCO NATURALE LA MANDRIA. [anac:B2A5246B4F](https://dettaglio-cig.anticorruzione.it/cig/B2A5246B4F)

Signals with no tender (false alarms): 2023-07-03 COMUNE DI VILLACHIARA (L00883000176202400001); 2024-02-06 COMUNE DI CORTINA D'AMPEZZO (L00087640256202100006); 2024-05-30 COMUNE DI DUINO-AURISINA (L00157190323202400006).
Tenders with no signal (misses): [anac:BD9A3FEC34](https://dettaglio-cig.anticorruzione.it/cig/BD9A3FEC34) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.
