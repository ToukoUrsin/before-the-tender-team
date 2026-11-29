# PARTIAL: Italy: interior ministry reception project codes (financing decrees), then a TED competition notice quoting the code (150-day window, all five decrees scored)

**Idea.** The interior ministry finances each local reception project for asylum seekers and refugees for a fixed period under a project code like PROG-340-PR-4 (the last number counts the financing periods). When a decree lists the code for the next period, the municipality tenders the running of the project and quotes the code in the notice.
**Rule.** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 150 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero dell'interno, transparency section "Decreti, direttive e altri documenti": financing decrees of the reception and integration system with annexed project lists

**Verdict: PARTIAL.** fails: hit rate (5.9%, 95% interval 4.4% to 7.8% (lower end must reach 10%)); fails: holds after the cut date (cut 2026-01-31: before 6.4% (42 of 658), after 2.2% (2 of 89))

| | |
|---|---|
| Signals | 747 in the file, 747 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.9%: 44 of 747 (95% interval 4.4% to 7.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 35%; n=437) |
| Baseline 2: matched organisations without the signal | 20% (252 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.43 (95% interval 1.16 to 1.76) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.75 (95% interval 1.40 to 2.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 95 codes ever seen in a notice |
| Lead time (signal to tender) | median 78.5 days; middle half 68.8 to 97.0; 93% at least 30 days ahead (n=44) |
| Real tenders in scope | 44418; caught 45 (0.1%); missed 44373 |
| Of those in Viran's dataset | 407 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 747 | 0.9% (7) | 0.0% (7 of 44418) | 0.97 |
| balanced | 120 | 747 | 5.9% (44) | 0.1% (45 of 44418) | 1.43 |
| wide | 150 | 747 | 8.8% (66) | 0.2% (71 of 44418) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 747 scoreable signals (need 30)
- FAIL **hit rate**: 5.9%, 95% interval 4.4% to 7.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 94 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.43 (95% interval 1.16 to 1.76) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.5 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 6.4% (42 of 658), after 2.2% (2 of 89)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 3.2%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 95; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2026-01-31: before 6.4% (42 of 658), after 2.2% (2 of 89). Does not hold.

## Organisations
- 641 organisations in the signals, 389 found as buyers in the corpus (67 exact name, 134 by name inside name, 188 by key words, 0 by national id); 252 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-12-03: RAFFADALI, Interior ministry, national fund for asylum policies and services: project PROG-680-PR-4 (ordinary reception), RAFFADALI, SICILIA, 75 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-680-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 150 days. Window closes 2026-04-02.  
  **Happened** 2026-02-19, 78 days later: Comune di RAFFADALI, INDIV. DI ENTE ATTUATORE PER L’ORGANIZZAZIONE E GESTIONE DEI SERVIZI NELL’AMBITO DEL SERVIZIO DI GESTIONE DEL PROGETTO DI ACCOGLIENZA E BENEFICIARI DI PROT. INTERNAZIONALE E PER I TITOLARI DI PERMESSO UMANITARIO NELL’AMBITO DEL SISTEMA DI PROTEZIONE SAI PER N. 75 RICHIEDENTI (DI CUI 30 SUL TERR. DI RAFFADALI E N° 45 SUL TERR. DI RIBERA), CAT. ORD., COD. PROG-680-PR-4 MIN. INT.. [ted:118548-2026](https://ted.europa.eu/en/notice/-/detail/118548-2026)
- **Saw** 2025-12-03: BRONTE, Interior ministry, national fund for asylum policies and services: project PROG-699-PR-4 (ordinary reception), BRONTE, SICILIA, 321 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-699-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 150 days. Window closes 2026-04-02.  
  **Happened** 2026-02-09, 68 days later: COMUNE DI BRONTE, Procedura aperta ai sensi degli artt. 71 e 108, commi 1 e 5, D.Lgs. n. 36/2023, per l’individuazione di enti attuatori per la gestione di un programma territoriale di accoglienza integrata inserito nel sistema di accoglienza integrata (SAI) del Comune di Bronte (PROG-699-PR-4) per n. 321 posti categoria ordinari per il periodo dal 01/07/2026 al 31/12/2028 - D.M. 18 novembre 2019. [ted:92315-2026](https://ted.europa.eu/en/notice/-/detail/92315-2026)
- **Saw** 2025-12-03: FIDENZA, Interior ministry, national fund for asylum policies and services: project PROG-455-PR-4 (ordinary reception), FIDENZA, EMILIA ROMAGNA, 166 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-455-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 150 days. Window closes 2026-04-02.  
  **Happened** 2026-03-10, 97 days later: CENTRALE UNICA DI COMMITTENZA DEI COMUNI DI SALSOMAGGIORE TERME E FIDENZA, PROCEDURA TELEMATICA APERTA DIVISA IN DUE LOTTI PER L'AFFIDAMENTO DEI SERVIZI DI: ACCOGLIENZA, TUTELA ED E INTEGRAZIONE NELL’AMBITO DELLA RETE SAI PER CAT. ORDINARI E DISAGIO MENTALE. [ted:167061-2026](https://ted.europa.eu/en/notice/-/detail/167061-2026)
- **Saw** 2025-12-03: MESAGNE, Interior ministry, national fund for asylum policies and services: project PROG-618-PR-4 (unaccompanied minors), MESAGNE, PUGLIA, 20 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-618-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.2_graduatoria_msna.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 150 days. Window closes 2026-04-02.  
  **Happened** 2026-01-12, 40 days later: Comune di Mesagne, Procedura aperta ai sensi del D.Lgs. 36/2023 per l&#8217;affidamento del servizio di gestione del progetto SAI &#8211; categoria MSNA (minori stranieri non accompagnati) per il triennio 2026&#8211;2028, in conformit&#224; al D.M. Ministero dell&#8217;Interno 18 novembre 2019 e s.m.i.. [ted:18336-2026](https://ted.europa.eu/en/notice/-/detail/18336-2026)
- **Saw** 2025-12-03: POLLA, Interior ministry, national fund for asylum policies and services: project PROG-438-PR-4 (ordinary reception), POLLA, CAMPANIA, 35 places, status Autorizzato, listed in decree no. 53671 of 3 December 2025: 376 projects expiring 31 Dec 2025 continued for 1 Jan 2026 to 31 Dec 2028. (PROG-438-PR-4). [source](https://www.interno.gov.it/sites/default/files/2025-12/all.1_graduatoria_ordinari.pdf)  
  **Predicted** If the Italian interior ministry lists a reception project code in a decree that finances its next period, expect a TED competition notice quoting that code within 150 days. Window closes 2026-04-02.  
  **Happened** 2026-03-18, 105 days later: CUC APA - Centrale Unica di Committenza dei Comuni di Atena Lucana, Polla e Auletta, Affidamento del servizio di accoglienza integrata Progetto SAI – Categoria Ordinari del Comune di Polla (PROG-438-PR-4), a valere sul Fondo Nazionale per le Politiche e i Servizi dell’Asilo. Periodo Luglio 2026 – Dicembre 2028. [ted:187039-2026](https://ted.europa.eu/en/notice/-/detail/187039-2026)

Signals with no tender (false alarms): 2024-07-01 PALMOLI (PROG-10-PR-3); 2024-12-24 BERZANO DI SAN PIETRO (PROG-2047-PR-1); 2025-12-03 CORATO (PROG-603-PR-4).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
