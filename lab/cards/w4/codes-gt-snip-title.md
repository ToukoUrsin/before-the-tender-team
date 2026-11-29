# PROVEN: Guatemala: public investment project code (SNIP), then a Guatecompras tender tied to the same code (Development Council projects of one budget year; title-rule links counted)

**Idea.** SEGEPLAN approves each public investment project under a SNIP code and lists it publicly; a buyer must attach the SNIP slip of the project to the tender on Guatecompras, and the register later lists the tender number (NOG) on the project row.
**Rule.** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** SEGEPLAN, public project list of the national public investment system SNIP (apps.snip.gt)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5850 in the file, 5850 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 4530 of 5850 (95% interval 76% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 99%; n=5807) |
| Baseline 2: matched organisations without the signal | 99% (20 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 475 of 5011 codes ever seen in a notice |
| Lead time (signal to tender) | median 33.0 days; middle half 19.0 to 53.0; 56% at least 30 days ahead (n=4530) |
| Real tenders in scope | 38205; caught 4660 (12%); missed 33545 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5850 | 75% (4409) | 12% (4533 of 38205) | 1.05 |
| balanced | 365 | 5850 | 77% (4530) | 12% (4660 of 38205) | 1.00 |
| wide | 730 | 5533 | 79% (4376) | 12% (4689 of 38205) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5850 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 76% to 78% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 475 of 5011 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5850 of 5850 dates are estimates; scored 2 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 9.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-28: before 80% (3296 of 4100), after 71% (1234 of 1750)

## Leakage
- Signals with any linked tender: 5011. Tender on or before the signal (and none after): 458. Same procedure as the signal: 0. Share not ahead: 9.1%.
- Hits inside 7 days: 216 (4.8%). Signals dated by an archive copy or an estimate: 5850. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5011; already in a notice on or before the signal date: 475; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-04-28: before 80% (3296 of 4100), after 71% (1234 of 1750). Holds.

## Organisations
- 334 organisations in the signals, 330 found as buyers in the corpus (14 exact name, 307 by name inside name, 9 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-07: MUNICIPALIDAD DE ZACUALPA, MEJORAMIENTO ESCUELA PRIMARIA ALDEA SAN JOSE SINACHE IV CENTRO ZACUALPA QUICHE (GT-SNIP-260037). [source](https://apps.snip.gt/snipgt/Views/listado#snip=260037)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-04-07.  
  **Happened** 2021-06-30, 84 days later: MUNICIPALIDAD DE ZACUALPA, QUICHÉ, MEJORAMIENTO ESCUELA PRIMARIA ALDEA SAN JOSE SINACHE IV CENTRO, ZACUALPA, QUICHE. [guatecompras:14887045](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=14887045&o=5)
- **Saw** 2021-05-02: MUNICIPALIDAD DE EL CHOL, CONSTRUCCION CAMINO RURAL DESDE CASERIO TRAPICHE VIEJO HASTA CASERIO EL PENASCO EL CHOL BAJA VERAPAZ (GT-SNIP-260486). [source](https://apps.snip.gt/snipgt/Views/listado#snip=260486)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-05-02.  
  **Happened** 2021-05-21, 19 days later: MUNICIPALIDAD DE EL CHOL, BAJA VERAPAZ, CONSTRUCCION CAMINO RURAL DESDE CASERIO TRAPICHE VIEJO HASTA CASERIO EL PEÑASCO EL CHOL, BAJA VERAPAZ. [guatecompras:14554992](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=14554992&o=5)
- **Saw** 2021-11-04: MUNICIPALIDAD DE ZARAGOZA, MEJORAMIENTO CALLE SECTOR EL POTRERO ALDEA RINCON GRANDE ZARAGOZA CHIMALTENANGO (GT-SNIP-281834). [source](https://apps.snip.gt/snipgt/Views/listado#snip=281834)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-11-04.  
  **Happened** 2021-12-07, 33 days later: MUNICIPALIDAD DE ZARAGOZA, CHIMALTENANGO, MEJORAMIENTO CALLE SECTOR EL POTRERO, ALDEA RINCON GRANDE ZARAGOZA, CHIMALTENANGO. [guatecompras:15993361](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=15993361&o=5)
- **Saw** 2021-11-06: MUNICIPALIDAD DE TACANA, MEJORAMIENTO CALLE CON EMPEDRADO Y CARRILERAS DE CONCRETO ALDEA CHANJULE TACANA SAN MARCOS (GT-SNIP-279786). [source](https://apps.snip.gt/snipgt/Views/listado#snip=279786)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-11-06.  
  **Happened** 2021-11-17, 11 days later: MUNICIPALIDAD DE TACANÁ, SAN MARCOS, MEJORAMIENTO CALLE CON EMPEDRADO Y CARRILERAS DE CONCRETO ALDEA CHANJULÉ, TACANÁ, SAN MARCOS. [guatecompras:15861775](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=15861775&o=5)
- **Saw** 2023-06-11: MUNICIPALIDAD DE HUITAN, MEJORAMIENTO CAMINO RURAL BARRIO LA FLORIDA Y BARRIO LOMA LINDA HUITAN QUETZALTENANGO (GT-SNIP-312490). [source](https://apps.snip.gt/snipgt/Views/listado#snip=312490)  
  **Predicted** If SEGEPLAN approves a Development Council works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2024-06-10.  
  **Happened** 2023-08-03, 53 days later: MUNICIPALIDAD DE HUITAN, QUETZALTENANGO, MEJORAMIENTO CAMINO RURAL BARRIO LA FLORIDA Y BARRIO LOMA LINDA, HUITAN, QUETZALTENANGO. [guatecompras:20270704](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=20270704&o=5)

Signals with no tender (false alarms): 2020-07-03 MUNICIPALIDAD DE ATESCATEMPA (GT-SNIP-258037); 2022-03-12 MUNICIPALIDAD DE SAN JUAN CHAMELCO (GT-SNIP-281189); 2023-07-06 MUNICIPALIDAD DE MORAZAN (GT-SNIP-310500).
Tenders with no signal (misses): [guatecompras:32366973](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32366973&o=5) 2026-11-02; [guatecompras:32458487](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32458487&o=5) 2026-11-02; [guatecompras:30775159](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=30775159&o=5) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-02 to 2026-11-02; plus lab/corpus_extra/w4ca-gt-snip-title.jsonl (41041 tenders). Thresholds: lab/bench.py, top of file.
