# PROVEN: Guatemala: public investment project code (SNIP), then a Guatecompras tender tied to the same code (Development Council projects of one budget year)

**Idea.** SEGEPLAN approves each public investment project under a SNIP code and lists it publicly; a buyer must attach the SNIP slip of the project to the tender on Guatecompras, and the register later lists the tender number (NOG) on the project row.
**Rule.** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** SEGEPLAN, public project list of the national public investment system SNIP (apps.snip.gt)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5850 in the file, 5850 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 687 of 5850 (95% interval 11% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 99%; n=5807) |
| Baseline 2: matched organisations without the signal | 99% (20 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 40 of 732 codes ever seen in a notice |
| Lead time (signal to tender) | median 33.0 days; middle half 19.0 to 54.0; 56% at least 30 days ahead (n=687) |
| Real tenders in scope | 38205; caught 700 (1.8%); missed 37505 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5850 | 11% (658) | 1.8% (671 of 38205) | 1.05 |
| balanced | 365 | 5850 | 12% (687) | 1.8% (700 of 38205) | 1.00 |
| wide | 730 | 5533 | 12% (662) | 1.8% (705 of 38205) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5850 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 13% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 40 of 732 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5850 of 5850 dates are estimates; scored 2 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 5.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-28: before 11% (471 of 4100), after 12% (216 of 1750)

## Leakage
- Signals with any linked tender: 732. Tender on or before the signal (and none after): 40. Same procedure as the signal: 0. Share not ahead: 5.5%.
- Hits inside 7 days: 35 (5.1%). Signals dated by an archive copy or an estimate: 5850. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 732; already in a notice on or before the signal date: 40; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-04-28: before 11% (471 of 4100), after 12% (216 of 1750). Holds.

## Organisations
- 334 organisations in the signals, 330 found as buyers in the corpus (14 exact name, 307 by name inside name, 9 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-19: MUNICIPALIDAD DE SAN JOSE LA ARADA, AMPLIACION SISTEMA DE AGUA POTABLE CON PERFORACION DE POZO EN CABECERA MUNICIPAL SAN JOSE LA ARADA CHIQUIMULA (GT-SNIP-276168). [source](https://apps.snip.gt/snipgt/Views/listado#snip=276168)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-05-19.  
  **Happened** 2021-08-12, 85 days later: MUNICIPALIDAD DE SAN JOSÉ LA ARADA, CHIQUIMULA, AMPLIACION SISTEMA DE AGUA POTABLE CON PERFORACION DE POZO EN CABECERA MUNICIPAL SAN JOSE LA ARADA,CHIQUIMULA. [guatecompras:15158403](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=15158403&o=5)
- **Saw** 2021-11-04: MUNICIPALIDAD DE YEPOCAPA, MEJORAMIENTO CAMINO RURAL COMUNIDAD EL CEDRO SAN PEDRO YEPOCAPA CHIMALTENANGO (GT-SNIP-282907). [source](https://apps.snip.gt/snipgt/Views/listado#snip=282907)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-11-04.  
  **Happened** 2021-12-07, 33 days later: MUNICIPALIDAD DE SAN PEDRO YEPOCAPA, CHIMALTENANGO, MEJORAMIENTO CAMINO RURAL COMUNIDAD EL CEDRO SAN PEDRO YEPOCAPA, CHIMALTENANGO. [guatecompras:16004159](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=16004159&o=5)
- **Saw** 2022-05-26: MUNICIPALIDAD DE ATESCATEMPA, MEJORAMIENTO ESCUELA PRIMARIA CASERIO LA GLORIA ATESCATEMPA JUTIAPA (GT-SNIP-277435). [source](https://apps.snip.gt/snipgt/Views/listado#snip=277435)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2023-05-26.  
  **Happened** 2022-06-14, 19 days later: MUNICIPALIDAD DE ATESCATEMPA, JUTIAPA, MEJORAMIENTO ESCUELA PRIMARIA CASERIO LA GLORIA ATESCATEMPA, JUTIAPA. [guatecompras:17427010](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=17427010&o=5)
- **Saw** 2022-06-16: MUNICIPALIDAD DE CAMOTAN, MEJORAMIENTO ESCUELA PRIMARIA ALDEA SHUPA CAMOTAN CHIQUIMULA (GT-SNIP-263042). [source](https://apps.snip.gt/snipgt/Views/listado#snip=263042)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2023-06-16.  
  **Happened** 2022-08-09, 54 days later: MUNICIPALIDAD DE CAMOTAN, CHIQUIMULA, MEJORAMIENTO ESCUELA PRIMARIA ALDEA SHUPA, CAMOTAN, CHIQUIMULA. [guatecompras:17672929](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=17672929&o=5)
- **Saw** 2024-06-08: MUNICIPALIDAD DE ZUNILITO, CONSTRUCCION SISTEMA DE ALCANTARILLADO PLUVIAL DE FAMILIA IXQUIACTAP A FAMILIA PEREZ ALDEA SAN ANTONIO ZUNILITO SUCHITEPEQUEZ (GT-SNIP-313067). [source](https://apps.snip.gt/snipgt/Views/listado#snip=313067)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2025-06-08.  
  **Happened** 2024-06-19, 11 days later: MUNICIPALIDAD DE ZUNILITO, SUCHITEPÉQUEZ, CONSTRUCCION SISTEMA DE ALCANTARILLADO PLUVIAL DE FAMILIA IXQUIACTAP A FAMILIA PEREZ, ALDEA SAN ANTONIO, ZUNILITO, SUCHITEPEQUEZ. [guatecompras:23369078](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=23369078&o=5)

Signals with no tender (false alarms): 2020-07-03 MUNICIPALIDAD DE ATESCATEMPA (GT-SNIP-258037); 2021-12-12 MUNICIPALIDAD DE PAJAPITA (GT-SNIP-262746); 2022-11-06 MUNICIPALIDAD DE EL TEJAR (GT-SNIP-300785).
Tenders with no signal (misses): [guatecompras:32366973](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32366973&o=5) 2026-11-02; [guatecompras:32458487](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32458487&o=5) 2026-11-02; [guatecompras:30775159](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=30775159&o=5) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-02 to 2026-11-02; plus lab/corpus_extra/w4ca-gt-snip.jsonl (41041 tenders). Thresholds: lab/bench.py, top of file.
