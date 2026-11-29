# PARTIAL: Romania: Health Programme list of contracted projects (SMIS code)

**Idea.** The Health Programme authority posts an Excel list of contracted projects with their SMIS codes; hospitals then tender equipment and works and quote "cod SMIS" plus the number.
**Rule.** If a project appears with its SMIS code on the Health Programme list of contracted projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Investments and European Projects, Health Programme 2021-27, list of contracted projects (13 dated xlsx)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (60 of 157 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.95 to 1.08) over a baseline of 91%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 467 in the file, 173 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 57 of 173 (95% interval 26% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 93%; n=150) |
| Baseline 2: matched organisations without the signal | 91% (445 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.01 (95% interval 0.95 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.96 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 61 of 157 codes ever seen in a notice |
| Lead time (signal to tender) | median 69.0 days; middle half 31.0 to 122.0; 79% at least 30 days ahead (n=57) |
| Real tenders in scope | 10160; caught 462 (4.5%); missed 9698 |
| Of those in Viran's dataset | 97 in scope, 3 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 227 | 28% (63) | 4.1% (414 of 10160) | 1.04 |
| balanced | 540 | 173 | 33% (57) | 4.5% (462 of 10160) | 1.01 |
| wide | 730 | 62 | 32% (20) | 5.0% (505 of 10160) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 173 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 26% to 40% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 60 of 157 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.95 to 1.08) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-31: before 37% (43 of 117), after 25% (14 of 56)

## Leakage
- Signals with any linked tender: 157. Tender on or before the signal (and none after): 28. Same procedure as the signal: 0. Share not ahead: 18%.
- Hits inside 7 days: 1 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 157; already in a notice on or before the signal date: 61; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-31: before 37% (43 of 117), after 25% (14 of 56). Holds.

## Organisations
- 264 organisations in the signals, 221 found as buyers in the corpus (166 exact name, 33 by name inside name, 22 by key words, 0 by national id); 43 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-03: INSTITUTUL CLINIC FUNDENI, ROCCAS 3: Consolidarea capacității sistemului de sănătate pentru implementarea sustenabilă a programului național organizat de screening în cancerul colorectal (SMIS 319263). [source](https://mfe.gov.ro/wp-content/uploads/2024/07/f1276c69b7e4fd1d698bbecd4feb2c23.xlsx)  
  **Predicted** If a project appears with its SMIS code on the Health Programme list of contracted projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2025-12-25.  
  **Happened** 2024-09-10, 69 days later: INSTITUTUL CLINIC FUNDENI, Echipamente medicale de endoscopie. [ted:542202-2024](https://ted.europa.eu/en/notice/-/detail/542202-2024)
- **Saw** 2024-12-24: SPITALUL CLINIC DE URGENTA PENTRU COPII "M.S.CURIE", pracTINNg : Progres în resurse și asistență clinică pentru Terapia Intensivă Nou-Născuți (SMIS 334162). [source](https://mfe.gov.ro/wp-content/uploads/2024/12/b57b4e9f082cf3bfd6dd4a882b299599.xlsx)  
  **Predicted** If a project appears with its SMIS code on the Health Programme list of contracted projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-06-17.  
  **Happened** 2025-09-03, 253 days later: SPITALUL CLINIC DE URGENTA PENTRU COPII ,,Maria Sklodowska Curie", Servicii de organizare evenimente/ sesiuni de cursuri destinate grupului țintă în cadrul proiectului „PracTINNg: Progres în resurse și asistență clinică pentru Terapia Intensivă Nou-Născuți” cod SMIS 334162. [seap:CN1085171](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100199826)
- **Saw** 2025-01-31: SPITALUL JUDETEAN DE URGENTA ALBA IULIA, DOTARE SERVICIUL DE ANATOMIE PATOLOGICĂ ȘI LABORATOR GENETICĂ ȘI DIAGNOSTIC MOLECULAR, PENTRU DIAGNOSTICUL CANCERULUI (SMIS 329100). [source](https://mfe.gov.ro/wp-content/uploads/2025/01/9ad3347c2d31e9150796621063f43e60.xlsx)  
  **Predicted** If a project appears with its SMIS code on the Health Programme list of contracted projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-07-25.  
  **Happened** 2025-03-03, 31 days later: Spitalul Judetean de Urgenta Alba Iulia, Achizitie dotari in cadrul proiectului „DOTAREA SERVICIULUI DE ANATOMIE PATOLOGICA SI LABORATOR GENETICA SI DIAGNOSTIC MOLECULAR, PENTRU DIAGNOSTICUL CANCERULUI -cod SMIS 329100”. [seap:CN1078411](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191685)
- **Saw** 2025-01-31: SPITALUL JUDETEAN DE URGENTA SLOBOZIA, Modernizarea infrastructurii Spitalului Județean de Urgență Slobozia cu echipamente pentru diagnosticarea și tratarea cancerului (SMIS 328928). [source](https://mfe.gov.ro/wp-content/uploads/2025/01/9ad3347c2d31e9150796621063f43e60.xlsx)  
  **Predicted** If a project appears with its SMIS code on the Health Programme list of contracted projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-07-25.  
  **Happened** 2025-06-02, 122 days later: Spitalul Judetean de Urgenta Slobozia, Modernizarea infrastructurii Spitalului Județean de Urgență Slobozia cu echipamente pentru diagnosticarea și tratarea cancerului” (cod SMIS 328928). [seap:CN1081779](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100196259)
- **Saw** 2025-01-31: SPITALUL JUDETEAN DE URGENTA ALBA IULIA, IMBUNATATIREA DOTARII TEHNICE LA NIVELUL SJU ALBA IULIA IN VEDEREA CREȘTERII CAPACITATII PENTRU DIAGNOSTICUL CANCERULUI (SMIS 328237). [source](https://mfe.gov.ro/wp-content/uploads/2025/01/9ad3347c2d31e9150796621063f43e60.xlsx)  
  **Predicted** If a project appears with its SMIS code on the Health Programme list of contracted projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-07-25.  
  **Happened** 2025-02-21, 21 days later: Spitalul Judetean de Urgenta Alba Iulia, Achizitie dotari in cadrul proiectului „IMBUNATATIREA DOTARII TEHNICE LA NIVELUL SJU ALBA IULIA IN VEDEREA CREȘTERII CAPACITATII PENTRU DIAGNOSTICUL CANCERULUI-cod SMIS 328237”. [seap:CN1078045](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191300)

Signals with no tender (false alarms): 2024-05-24 INSTITUTUL CLINIC FUNDENI (SMIS 317713); 2024-10-08 ORASUL HÂRSOVA (SMIS 324395); 2025-05-22 SPITALUL CLINIC JUDETEAN DE URGENTA CLUJ (SMIS 327983).
Tenders with no signal (misses): [ted:824678-2026](https://ted.europa.eu/en/notice/-/detail/824678-2026) 2026-11-27; [ted:824762-2026](https://ted.europa.eu/en/notice/-/detail/824762-2026) 2026-11-27; [ted:824784-2026](https://ted.europa.eu/en/notice/-/detail/824784-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, East part 4 and the SEAP section", "n_signals": 227, "hit_rate": 0.326, "median_lead_days": 77, "baseline": null, "verdict": "PROVEN", "text": "codes first listed by 2025-11-28: TED or SEAP 74 of 227; 47 of 136 tendered before the first listing"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4ca-ro-smis.jsonl (9665 tenders). Thresholds: lab/bench.py, top of file.
