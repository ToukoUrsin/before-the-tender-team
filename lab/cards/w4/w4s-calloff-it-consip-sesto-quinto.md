# PARTIAL: Italy: Consip raises the ceiling of a convention lot by one fifth (the lot is running out)

**Idea.** Consip publishes, lot by lot, the ceiling of every national convention and framework agreement, how much of it is used, and the day the ceiling was raised by one fifth because orders ran ahead. A lot that runs out early should bring the next edition's tender forward.
**Rule.** If Consip raises the ceiling of a convention lot by one fifth, expect Consip's call for the next edition (same two name words) within 12 months.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Consip open data, dataset Bandi e gare del Programma (yearly files 2024, 2025, 2026: every lot published and not yet ended in the year)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.10 (95% interval 0.77 to 1.56) over a baseline of 62%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-05-21: before 68% (15 of 22), after 70% (7 of 10))

| | |
|---|---|
| Signals | 61 in the file, 32 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 22 of 32 (95% interval 51% to 82%) |
| Baseline 1: same organisations, random days away from the signal's own window | 62% (organisation level; after the signal: 69%; n=32) |
| Baseline 2: matched organisations without the signal | 2.5% (5 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.10 (95% interval 0.77 to 1.56) |
| Lift over matched organisations | 17.31 (95% interval 3.16 to 94.82) |
| Lead time (signal to tender) | median 164.0 days; middle half 94.8 to 211.2; 96% at least 30 days ahead (n=22) |
| Real tenders in scope | 526; caught 36 (6.8%); missed 490 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the next edition
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 32 | 41% (13) | 3.0% (16 of 526) | 1.12 |
| balanced | 365 | 32 | 69% (22) | 6.8% (36 of 526) | 1.10 |
| wide | 540 | 32 | 75% (24) | 7.4% (39 of 526) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 32 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 51% to 82% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 0.77 to 1.56) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.31 (95% interval 3.16 to 94.82) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 61 of 61 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 164.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-21: before 68% (15 of 22), after 70% (7 of 10)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 61. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-21: before 68% (15 of 22), after 70% (7 of 10). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 1 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-21: Consip S.p.A., VEICOLI IN NOLEGGIO PER LE FORZE DI SICUREZZA 2: the ceiling of lot 'VETTURE CON ALLESTIMENTO IN COLORI DI ISTITUTO' was raised by one fifth (sesto quinto) on 2021-04-21; lots of this edition with a raise: 1; planned end 2021-12-19; erosion now 100.8% (7552932CA6). [source](https://dati.consip.it/dataset/dataset-bandi-e-gare)  
  **Predicted** If Consip raises the ceiling of a convention lot by one fifth, expect Consip's call for the next edition (same two name words) within 12 months. Window closes 2022-05-21.  
  **Happened** 2021-07-05, 45 days later: Consip SpA a socio unico, Fornitura di veicoli per le forze di sicurezza ed.4 — ID 2374. [ted:336272-2021](https://ted.europa.eu/en/notice/-/detail/336272-2021)
- **Saw** 2021-11-03: Consip S.p.A., TECNOLOGIE SERVER 3: the ceiling of lot 'SERVER RACKABLE BI-PROCESSORE (PRESTAZIONALI)' was raised by one fifth (sesto quinto) on 2021-10-04; lots of this edition with a raise: 2; planned end 2022-05-04; erosion now 170.0% (8129704BF6). [source](https://dati.consip.it/dataset/dataset-bandi-e-gare)  
  **Predicted** If Consip raises the ceiling of a convention lot by one fifth, expect Consip's call for the next edition (same two name words) within 12 months. Window closes 2022-11-03.  
  **Happened** 2022-05-13, 191 days later: Consip S.p.A. a socio unico, Gara a procedura aperta, suddivisa in otto lotti, per l’appalto di fornitura in acquisto di Tecnologie Server e dei servizi connessi ed opzionali per le Pubbliche Amministrazioni 4° edizione - ID 2383. [ted:253511-2022](https://ted.europa.eu/en/notice/-/detail/253511-2022)
- **Saw** 2022-09-03: Consip S.p.A., ENERGIA ELETTRICA 19: the ceiling of lot 'PUGLIA, BASILICATA' was raised by one fifth (sesto quinto) on 2022-08-04; lots of this edition with a raise: 6; planned end 2022-12-16; erosion now 150.0% (8769262FEA). [source](https://dati.consip.it/dataset/dataset-bandi-e-gare)  
  **Predicted** If Consip raises the ceiling of a convention lot by one fifth, expect Consip's call for the next edition (same two name words) within 12 months. Window closes 2023-09-03.  
  **Happened** 2023-02-14, 164 days later: Consip S.p.A. a socio unico, Gara per la fornitura di energia elettrica e dei servizi connessi per le Pubbliche Amministrazioni - Edizione 20 bis - Sicilia - ID 2585. [ted:92782-2023](https://ted.europa.eu/en/notice/-/detail/92782-2023)
- **Saw** 2022-12-02: Consip S.p.A., GAS NATURALE 14: the ceiling of lot 'PUGLIA, BASILICATA' was raised by one fifth (sesto quinto) on 2022-11-02; lots of this edition with a raise: 5; planned end 2023-04-11; erosion now 149.51% (8789717FEA). [source](https://dati.consip.it/dataset/dataset-bandi-e-gare)  
  **Predicted** If Consip raises the ceiling of a convention lot by one fifth, expect Consip's call for the next edition (same two name words) within 12 months. Window closes 2023-12-02.  
  **Happened** 2023-03-03, 91 days later: Consip S.p.A. a socio unico, Gara comunitaria a procedura aperta, ai sensi dell’art. 60 del D.Lgs. n. 50/2016 per la fornitura di gas naturale e dei servizi connessi per le Pubbliche Amministrazioni - edizione 15bis - ID 2609. [ted:129181-2023](https://ted.europa.eu/en/notice/-/detail/129181-2023)
- **Saw** 2024-07-31: Consip S.p.A., GAS NATURALE 15: the ceiling of lot 'ABRUZZO, MOLISE' was raised by one fifth (sesto quinto) on 2024-07-01; lots of this edition with a raise: 1; planned end 2024-09-13; erosion now 91.12% (9385315EEF). [source](https://dati.consip.it/dataset/dataset-bandi-e-gare)  
  **Predicted** If Consip raises the ceiling of a convention lot by one fifth, expect Consip's call for the next edition (same two name words) within 12 months. Window closes 2025-07-31.  
  **Happened** 2025-03-21, 233 days later: Consip S.p.A., Gara a procedura aperta per la fornitura di gas naturale e dei servizi connessi per le Pubbliche Amministrazioni, ed. 17 - ID 2848. [ted:182949-2025](https://ted.europa.eu/en/notice/-/detail/182949-2025)

Signals with no tender (false alarms): 2022-12-14 Consip S.p.A. (90017059F4); 2022-05-14 Consip S.p.A. (845766806E); 2022-01-22 Consip S.p.A. (6036120BCA).
Tenders with no signal (misses): [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27; [ted:824813-2026](https://ted.europa.eu/en/notice/-/detail/824813-2026) 2026-11-27; [ted:826233-2026](https://ted.europa.eu/en/notice/-/detail/826233-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
