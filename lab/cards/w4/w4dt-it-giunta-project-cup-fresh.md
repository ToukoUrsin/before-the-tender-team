# PROVEN: Italy: the town executive approves a design for a CUP not yet tendered, then the tender with that code

**Idea.** Same as the design-approval rule, but only for project codes that have not appeared in any competitive procedure up to the signal day. This drops projects whose tender is already out.
**Rule.** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of the decisions of the political bodies (giunta and council: Provvedimenti organi indirizzo politico) of Italian municipalities and provinces

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2297 in the file, 1687 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 414 of 1687 (95% interval 23% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 95%; n=1683) |
| Baseline 2: matched organisations without the signal | 81% (187 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.00 (95% interval 0.98 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.17 (95% interval 1.14 to 1.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 760 of 1618 codes ever seen in a notice |
| Lead time (signal to tender) | median 56.0 days; middle half 21.0 to 145.5; 68% at least 30 days ahead (n=414) |
| Real tenders in scope | 4624; caught 461 (10.0%); missed 4163 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2002 | 20% (405) | 8.2% (378 of 4624) | 1.00 |
| balanced | 365 | 1687 | 25% (414) | 10.0% (461 of 4624) | 1.00 |
| wide | 540 | 1321 | 28% (370) | 11% (489 of 4624) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1687 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 23% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 629 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.98 to 1.01) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2297 of 2297 dates are estimates; scored 15 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 56.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-03: before 25% (295 of 1184), after 24% (119 of 503)

## Leakage
- Signals with any linked tender: 629. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 38 (9.2%). Signals dated by an archive copy or an estimate: 2297. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1618; already in a notice on or before the signal date: 760; only ever in awards, direct awards or prior notices (no call): 989.

## Out of time
- cut 2025-01-03: before 25% (295 of 1184), after 24% (119 of 503). Holds.

## Organisations
- 91 organisations in the signals, 91 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 47 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-24: COMUNE DI FIORANO MODENESE, PROGETTO PNRR M5C2 – LINEA DI INVESTIMENTO 1.3.1 - HOUSING FIRST. APPROVAZIONE ACCORDO EX ART. 15 L. 241/1990, TRA L’UNIONE DEI COMUNI DEL DISTRETTO CERAMICO ED IL COMUNE DI FIORANO MODENESE, FINALIZZATO ALLA REALIZZAZIONE DI UNITA’ ABITATIVE, IN IMMOBILE DI PROPRIETA’ DEL COMUNE, DESTINATE AD INTER (J64H22000410005). [source](https://www.opendata.maggioli.cloud/dataset/4b5e896b-9f85-4130-a828-b61cc544f1bd/resource/2dcc0e3d-90a5-4491-80b2-2d3e8c14dc61/download/comune-di-fiorano-modenese-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2025-05-24.  
  **Happened** 2025-01-27, 248 days later: COMUNE DI FIORANO MODENESE, GARA A PROCEDURA TELEMATICA APERTA PER L'APPALTO DEI LAVORI RELATIVI ALLA REALIZZAZIONE DI UNITA' ABITATIVE, IN IMMOBILE DI PROPRIETA' DEL COMUNE DI FIORANO MODENESE, DESTINATE AD INTERVENTI DI HOUSING FIRST E HOUSING TEMPORANEO GESTITI DALL'UNIONE DEI COMUNI DEL DISTRETTO CERAMICO – CUP J64H22000410005 – M5 C2 – INVESTIMENTO 1.3.1 HOUSING FIRST, FINANZIATO CON LE RISORSE DELL'UNIONE EUROPEA – NEXT GENERATION EU  | LAVORI RELATIVI ALLA REALIZZAZIONE DI UNITA' ABITATIVE, IN IMMOBILE DI PROPRIETA' DEL COMUNE, DESTINATE AD INTERVENTI DI HOUSING FIRST E HOUSING TEMPORANEO GESTITI DALL'UNIONE. [anac:B5576E281C](https://dettaglio-cig.anticorruzione.it/cig/B5576E281C)
- **Saw** 2024-09-13: COMUNE DI DIANO MARINA, DECRETO DIRIGENZIALE N. 6542-2023 DEL 5/10/2023 - LAVORI COMPLEMENTARI ALLA REALIZZAZIONE DELLA CICLOVIA TIRRENICA IN DIANO MARINA CENTRO ABITATO - INSERIMENTO NEL TESSUTO URBANO (CUP E11B23000010006). APPROVAZIONE DEL PROGETTO ESECUTIVO. (E11B23000010006). [source](https://www.opendata.maggioli.cloud/dataset/62227a40-6b25-48ac-b522-5284cf1583ac/resource/98cca077-d87e-404a-9cc8-98628af65258/download/comune-di-diano-marina-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2025-09-13.  
  **Happened** 2024-11-08, 56 days later: COMUNE DI DIANO MARINA, PROVINCIA DI IMPERIA/COMUNE DI DIANO MARINA. PROCEDURA NEGOZIATA SENZA BANDO PER AFFIDAMENTO LAVORI COMPLEMENTARI ALLA REALIZZAZIONE DELLA CICLOVIA TIRRENICA IN DIANO MARINA CENTRO ABITATO - INSERIMENTO NEL TESSUTO URBANO.. [anac:B431F9BDC0](https://dettaglio-cig.anticorruzione.it/cig/B431F9BDC0)
- **Saw** 2024-12-11: COMUNE DI GARBAGNATE MILANESE, APPROVAZIONE PROGETTO ESECUTIVO RELATIVO ALL’ INSTALLAZIONE DI IMPIANTO DI VIDEOSORVEGLIANZA E TRASMISSIONE DEI SEGNALI CON PONTI RADIO NEL COMUNE DI GARBAGNATE MILANESE ALL’INTERNO DEL BANDO MINISTERIALE “FINANZIAMENTO STATALE PER LA REALIZZAZIONE DI SISTEMI DI VIDEOSORVEGLIANZA URBANA PER L’ANNO 2 (C87H24001380005). [source](https://www.opendata.maggioli.cloud/dataset/baea5100-c38d-4122-a4c4-fd74833a9d41/resource/6ed1ce3a-32d0-4315-bcfa-d0400400a391/download/comune-di-garbagnate-milanese-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2025-12-11.  
  **Happened** 2024-12-18, 7 days later: COMUNE DI GARBAGNATE MILANESE, INSTALLAZIONE DI IMPIANTO DI VIDEOSORVEGLIANZA E TRASMISSIONE DEI SEGNALI CON PONTI RADIO NEL COMUNE DI GARBAGNATE MILANESE ALL'INTERNO DEL BANDO MINISTERIALE FINANZIAMENTO STATALE PER LA REALIZZAZIONE DI SISTEMI DI VIDEOSERVEGLIANZA URBANA PER L'ANNO 2023. [anac:B4E5EF182C](https://dettaglio-cig.anticorruzione.it/cig/B4E5EF182C)
- **Saw** 2024-12-20: COMUNE DI MARSALA, APPROVAZIONE – EX ART. 38 DEL D. LGS. N. 36/2023 – DEL PROGETTO ESECUTIVO –MEDIANTE ACCORDO QUADRO – EX ART- 59 DEL D. LGS. N. 36/2023 – "INTERVENTI URGENTI DI MANUTENZIONE STRAORDINARIA RETE FOGNARIA COMUNALE " - CUP: B88B24000940004 . (B88B24000940004). [source](https://www.opendata.maggioli.cloud/dataset/36a087c6-cc79-4274-8761-7284a1684da1/resource/a422efd9-451a-4f42-b016-628a7d0b8cae/download/comune-di-marsala-provvedimenti-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2025-12-20.  
  **Happened** 2025-05-13, 144 days later: COMUNE DI MARSALA, ACCORDO QUADRO PER INTERVENTI URGENTI DI MANUTENZIONE STRAORDINARIA RETE FOGNARIA COMUNALE. [anac:B6CE1B3C54](https://dettaglio-cig.anticorruzione.it/cig/B6CE1B3C54)
- **Saw** 2024-12-24: COMUNE DI BAISO, REALIZZAZIONE DI OPERE PER IL SOSTEGNO DELLA CARREGGIATA DI VALLE IN VIA SERRA DI SOTTO – APPROVAZIONE PROGETTO ESECUTIVO - CUP E57H24001200001 (E57H24001200001). [source](https://www.opendata.maggioli.cloud/dataset/242c1515-9903-4479-9b3c-c4eb53f6789f/resource/4aed52b7-8456-4ed9-b106-ffc7e2f3bf40/download/comune-di-baiso-provvedimenti-degli-organi-di-indirizzo-politico.csv)  
  **Predicted** If a giunta or council decision approves a design and quotes a CUP project code that has not yet appeared in any competitive procedure in the national contract register (ANAC), expect a competitive procedure quoting that exact CUP within 365 days. Window closes 2025-12-24.  
  **Happened** 2025-01-14, 21 days later: COMUNE DI BAISO, LAVORI DI REALIZZAZIONE DI OPERE PER IL SOSTEGNO DELLA CARREGGIATA DI VALLE IN VIA SERRA DI SOTTO. [anac:B52D7FF601](https://dettaglio-cig.anticorruzione.it/cig/B52D7FF601)

Signals with no tender (false alarms): 2023-06-15 COMUNE DI VALMADRERA (G67I21000010006); 2024-07-13 COMUNE DI FLERO (I63D23000000004); 2023-11-01 COMUNE DI DESENZANO DEL GARDA (I17H23001900004).
Tenders with no signal (misses): [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
