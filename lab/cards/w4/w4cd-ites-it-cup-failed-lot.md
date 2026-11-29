# PARTIAL: Italy: a tender lot ends without a winner and the project code (CUP) comes back in a new lot

**Idea.** An Italian public investment keeps its project code when the tender fails; when the national register records a lot as deserted, cancelled or not awarded, the same buyer comes back with a new lot quoting the same code.
**Rule.** If the register records a lot as ended without a winner, expect a new call from the same buyer, in a different procedure, quoting the same CUP within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANAC open data (BDNCP): datasets cig (monthly) and cup

**Verdict: PARTIAL.** fails: lead time (median 20.0 days (need 30))

| | |
|---|---|
| Signals | 2267 in the file, 2267 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 719 of 2267 (95% interval 30% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 32%; n=2267) |
| Baseline 2: matched organisations without the signal | 0% (752 control organisations) |
| Same organisations, same length of time just before the signal | 58% |
| Lift over random days | 2.95 (95% interval 2.58 to 3.37) |
| Lift over matched organisations | 1439.00 (95% interval 89.97 to 23015.30) |
| Lead time (signal to tender) | median 20.0 days; middle half 6.0 to 52.0; 39% at least 30 days ahead (n=719) |
| Real tenders in scope | 225011; caught 1078 (0.5%); missed 223933 |
| Of those in Viran's dataset | 140 in scope, 0 caught |

## What to tune: how long we wait for the new lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2267 | 27% (619) | 0.4% (847 of 225011) | 4.00 |
| balanced | 180 | 2267 | 32% (719) | 0.5% (1078 of 225011) | 2.95 |
| wide | 365 | 2246 | 35% (777) | 0.6% (1357 of 225011) | 1.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2267 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 30% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.95 (95% interval 2.58 to 3.37) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1439.00 (95% interval 89.97 to 23015.30) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2267 of 2267 dates are estimates; scored 4 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 20.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-16: before 31% (500 of 1594), after 33% (219 of 673)

## Leakage
- Signals with any linked tender: 796. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 189 (26%). Signals dated by an archive copy or an estimate: 2267. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-16: before 31% (500 of 1594), after 33% (219 of 673). Holds.

## Organisations
- 1183 organisations in the signals, 1183 found as buyers in the corpus (560 exact name, 0 by name inside name, 0 by key words, 623 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-21: CAFC S.P.A., Lot B481D17468 ended "not awarded": MAPPATURA RETI IDRICHE REALIZZATE IN MATERIALI CONTENENTI AMIANTO (C23F23000070002). [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B481D17468)  
  **Predicted** If the register records a lot as ended without a winner, expect a new call from the same buyer, in a different procedure, quoting the same CUP within 365 days. Window closes 2025-07-20.  
  **Happened** 2025-01-27, 6 days later: CAFC S.P.A., MAPPATURA RETI IDRICHE REALIZZATE IN MATERIALI CONTENENTI AMIANTO / LOTTO 2: ACQUEDOTTO POIANA S.P.A. . [anac:B55B09FDC5](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B55B09FDC5)
- **Saw** 2025-01-28: AGENZIA DEL DEMANIO, Lot B275CF12F5 ended "cancelled before opening": PROCEDURA NEGOZIATA, AI SENSI DELL'ART. 50, COMMA 1, LETT. E), DEL D. LGS. N. 36/2023, PER L'AFFIDAMENTO, TRAMITE RDO SU MEPA, DEL SERVIZIO DI VERIFICA DELLA PR (G62D23000040001). [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B275CF12F5)  
  **Predicted** If the register records a lot as ended without a winner, expect a new call from the same buyer, in a different procedure, quoting the same CUP within 365 days. Window closes 2025-07-27.  
  **Happened** 2025-05-16, 108 days later: AGENZIA DEL DEMANIO, AFFIDAMENTO CONGIUNTO DELLA PROGETTAZIONE ESECUTIVA E DELLA REALIZZAZIONE DEI LAVORI DI MIGLIORAMENTO SISMICO ED EFFICIENTAMENTO ENERGETICO DELL'IMMOBILE NAB0152 -COMANDO LEGIONE DEI CARABINIERI- SITO IN NAPOLI ALLA VIA S. POTITO. [anac:B6E29F92B1](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B6E29F92B1)
- **Saw** 2025-05-12: AUTORITA' DI SISTEMA PORTUALE DEL MARE ADRIATICO CENTRO-SETTENTRIONALE, Lot B669CCD4E4 ended "cancelled before opening": OPERE DI URBANIZZAZIONE DELL'AREA SERVIZIO DEL TERMINAL CROCIERE A PORTO CORSINI - 1° STRALCIO (C61I21000000005). [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B669CCD4E4)  
  **Predicted** If the register records a lot as ended without a winner, expect a new call from the same buyer, in a different procedure, quoting the same CUP within 365 days. Window closes 2025-11-08.  
  **Happened** 2025-07-03, 52 days later: AUTORITA' DI SISTEMA PORTUALE DEL MARE ADRIATICO CENTRO-SETTENTRIONALE, OPERE DI URBANIZZAZIONE DELL'AREA SERVIZIO DEL TERMINAL CROCIERE A PORTO CORSINI - 1° STRALCIO - FASE A2/B. [anac:B780516642](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B780516642)
- **Saw** 2025-09-13: AZIENDA OSPEDALIERA SANTOBONO PAUSILIPON, Lot B7AFB64C18 ended "not awarded": FORNITURA CON POSA IN OPERA, SUDDIVISA IN QUATTRO DISTINTI LOTTI, DI N. 1 INFANTOMETRO, N. 1 BILANCIA DIGITALE - LOTTO 1 - BASE DI GARA EURO 1.500,00 OLTRE IVA, (H63C22000290001). [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B7AFB64C18)  
  **Predicted** If the register records a lot as ended without a winner, expect a new call from the same buyer, in a different procedure, quoting the same CUP within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-10-03, 20 days later: AZIENDA OSPEDALIERA SANTOBONO PAUSILIPON, FORNITURA CON POSA IN OPERA, DI N. 1 SISTEMA TAPSTATION 4150 COMPRENSIVA DI GARANZIA ED ASSISTENZA FULL RISK PER 12 MESI E DI UNA FORNITURA QUADRIENNALE IN SOMMINISTRAZIONE DI REAGENTI. [anac:B87F422910](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B87F422910)
- **Saw** 2025-09-23: AZIENDA OSPDALIERA UNIVERSITARIA POLICLINICO BARI, Lot B824F813D3 ended "cancelled before opening": PROCEDURA NEGOZIATA DA AVVIARE AI SENSI DELL' ART. 50 CO. 1 LETT. B) D. LGS. N. 36/2023 E S.M.I., PER L'ACQUISIZIONE DELLA FORNITURA MATERIALE DI LABORATORIO OC (C43C22001350007). [source](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B824F813D3)  
  **Predicted** If the register records a lot as ended without a winner, expect a new call from the same buyer, in a different procedure, quoting the same CUP within 365 days. Window closes 2026-03-22.  
  **Happened** 2025-09-25, 2 days later: AZIENDA OSPDALIERA UNIVERSITARIA POLICLINICO BARI, PROCEDURA NEGOZIATA DA AVVIARE AI SENSI DELL' ART. 50 CO. 1 LETT. B) D. LGS. N. 36/2023 E S.M.I., PER L'ACQUISIZIONE DELLA FORNITURA MATERIALE DI LABORATORIO OCCORRENTI PER IL PROGETTO TYPE 2 DIABETES, OBESITY AND CHRONIC STRESS AS PREDISPOSING NETWORK FORTUMORIGENESIS, CODICE PROGETTO PNRR-MAD-2022. [anac:B863C75418](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=B863C75418)

Signals with no tender (false alarms): 2024-03-06 ACCORDO CONSORTILE EX ART. 30 D.LGS. 267/00 BRA - BALDISSERO D'ALBA - MONTA' - MONTICELLO D'ALBA - SANFRE' - SANTA VITTORIA D'ALBA - SOMMARIVA PERNO (G72B22005240006); 2025-01-25 ACQUEDOTTO POIANA S.P.A. (J15H20000250005); 2025-06-02 COMUNE DI LEONFORTE (G92C25000090001).
Tenders with no signal (misses): [anac:BD9A447873](https://dati.anticorruzione.it/superset/dashboard/dettaglio_cig/?cig=BD9A447873) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4cd-ites-it-anac-lots.jsonl (333159 tenders). Thresholds: lab/bench.py, top of file.
