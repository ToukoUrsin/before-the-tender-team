# PROVEN: Italy: interior ministry reception project codes (financing decrees), then a TED competition notice quoting the code

**Idea.** The interior ministry finances each local reception project for asylum seekers and refugees for a fixed period under a project code like PROG-340-PR-4 (the last number counts the financing periods). When a decree lists the code for the next period, the municipality tenders the running of the project and quotes the code in the notice.
**Rule.** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 350 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero dell'interno, transparency section "Decreti, direttive e altri documenti": financing decrees of the reception and integration system with annexed project lists

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 747 in the file, 658 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 82 of 658 (95% interval 10% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 56%; n=377) |
| Baseline 2: matched organisations without the signal | 31% (252 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.51 (95% interval 1.29 to 1.78) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.82 (95% interval 1.52 to 2.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 95 codes ever seen in a notice |
| Lead time (signal to tender) | median 116.5 days; middle half 78.2 to 148.2; 96% at least 30 days ahead (n=82) |
| Real tenders in scope | 44418; caught 91 (0.2%); missed 44327 |
| Of those in Viran's dataset | 407 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 747 | 5.9% (44) | 0.1% (45 of 44418) | 1.42 |
| balanced | 240 | 658 | 12% (82) | 0.2% (91 of 44418) | 1.51 |
| wide | 350 | 658 | 13% (87) | 0.2% (98 of 44418) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 658 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 94 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.51 (95% interval 1.29 to 1.78) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 116.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-30: before 6.0% (17 of 282), after 17% (65 of 376)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 3.2%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 95; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2025-09-30: before 6.0% (17 of 282), after 17% (65 of 376). Holds.

## Organisations
- 641 organisations in the signals, 389 found as buyers in the corpus (67 exact name, 134 by name inside name, 188 by key words, 0 by national id); 252 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-01: AMBITO TERRITORIALE SOCIALE DI CAMPOBASSO, Interior ministry, national fund for asylum policies and services: project PROG-1319-PR-2 (ordinary reception), AMBITO TERRITORIALE SOCIALE DI CAMPOBASSO, MOLISE, 80 places, status Autorizzato, listed in decree no. 29306 of 1 July 2024: projects expiring 30 June 2024 continued for 1 July 2024 to 31  (PROG-1319-PR-2). [source](https://www.interno.gov.it/sites/default/files/2024-07/all._1_fnpsa_-_prosecuzione_-_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 350 days. Window closes 2025-02-26.  
  **Happened** 2024-10-23, 114 days later: Comune di Campobasso, INDIVIDUAZIONE  ATTUATORE PER GESTIONE SERVIZI SISTEMA PROTEZIONE PER TITOLARI PROTEZIONE INTERNAZIONALE E MINORI STRANIERI NON ACCOMPAGNATI 2025-2026. PROG-1319-PR-2. [ted:642872-2024](https://ted.europa.eu/en/notice/-/detail/642872-2024)
- **Saw** 2025-12-03: RAFFADALI, Interior ministry, national fund for asylum policies and services: project PROG-680-PR-4 (ordinary reception), RAFFADALI, SICILIA, 75 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-680-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 350 days. Window closes 2026-07-31.  
  **Happened** 2026-02-19, 78 days later: Comune di RAFFADALI, INDIV. DI ENTE ATTUATORE PER L’ORGANIZZAZIONE E GESTIONE DEI SERVIZI NELL’AMBITO DEL SERVIZIO DI GESTIONE DEL PROGETTO DI ACCOGLIENZA E BENEFICIARI DI PROT. INTERNAZIONALE E PER I TITOLARI DI PERMESSO UMANITARIO NELL’AMBITO DEL SISTEMA DI PROTEZIONE SAI PER N. 75 RICHIEDENTI (DI CUI 30 SUL TERR. DI RAFFADALI E N° 45 SUL TERR. DI RIBERA), CAT. ORD., COD. PROG-680-PR-4 MIN. INT.. [ted:118548-2026](https://ted.europa.eu/en/notice/-/detail/118548-2026)
- **Saw** 2025-12-03: LUCERA, Interior ministry, national fund for asylum policies and services: project PROG-628-PR-4 (ordinary reception), LUCERA, PUGLIA, 35 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-628-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 350 days. Window closes 2026-07-31.  
  **Happened** 2026-04-28, 146 days later: PROVINCIA DI FOGGIA, GARA N. 2785/2026 - S.U.A. - COMUNE DI LUCERA - PROCEDURA APERTA, AI SENSI DELL'ART.71 DEL D. LGS N. 36/2023, PER L'AFFIDAMENTO DELL'APPALTO AVENTE AD OGGETTO IL SERVIZIO DI GESTIONE DEI SERVIZI DI ACCOGLIENZA, INTEGRAZIONE E TUTELA RIVOLTI A RICHIEDENTI ASILO, TITOLARI DI PROTEZIONE INTERNAZIONALE E UMANITARIA, NELL'AMBITO DEL PROGETTO TERRITORIALE SAI (EX SPRAR/SIPROIMI) COD. PROG-628-PR-4 N. 35. [ted:288434-2026](https://ted.europa.eu/en/notice/-/detail/288434-2026)
- **Saw** 2025-12-03: AGNONE, Interior ministry, national fund for asylum policies and services: project PROG-577-PR-4 (ordinary reception), AGNONE, MOLISE, 80 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-577-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 350 days. Window closes 2026-07-31.  
  **Happened** 2026-02-05, 64 days later: CUC Capofila Agnone, Bando di Gara - S.A.I. (Sistema Accoglienza Integrazione) - Progetto del Comune di Agnone (IS) Codice PROG-577-PR-4 - Categoria "Ordinari"-  Prosecuzione dal 1/1/2026 al  31/12/2028 per n&#176;80 posti e prosecuzione ampliamento Categoria "Ordinari" per emergenza Ucraina dal 1/1/2026 al 31/12/2026  per n&#176; 85 posti  CUP: C61H25001570001.. [ted:83392-2026](https://ted.europa.eu/en/notice/-/detail/83392-2026)
- **Saw** 2025-12-03: NARNI, Interior ministry, national fund for asylum policies and services: project PROG-791-PR-4 (mental or social distress), NARNI, UMBRIA, 6 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-791-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.3_graduatoria_dmds.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 350 days. Window closes 2026-07-31.  
  **Happened** 2026-06-08, 187 days later: CUC Provincia di Terni - Servizi, GARA EUROPEA A PROCEDURA APERTA SUDDIVISA IN TRE LOTTI, PER LINDIVIDUAZIONE DI UN SOGGETTO GESTORE DEI SERVIZI DI ACCOGLIENZA  E INTEGRAZIONE NELLAMBITO DEL SISTEMA DI ACCOGLIENZA E INTEGRAZIONE (SAI)- CATEGORIA ORDINARI (LOTTO1)- CATEGORIA MSNA (LOTTO2) -CATEGORIA DS/DM (LOTTO 3) DEL COMUNE DI NARNI TR.. [ted:390903-2026](https://ted.europa.eu/en/notice/-/detail/390903-2026)

Signals with no tender (false alarms): 2024-07-01 PALMOLI (PROG-10-PR-3); 2024-07-01 UNIONE DEI COMUNI VALLI TARO E CENO (PROG-84-PR-3); 2025-12-03 GENOVA (PROG-515-PR-4).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
