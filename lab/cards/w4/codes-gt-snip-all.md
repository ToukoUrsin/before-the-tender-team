# DEAD: Guatemala: public investment project code (SNIP), then a Guatecompras tender tied to the same code (all works projects, any institution)

**Idea.** SEGEPLAN approves each public investment project under a SNIP code and lists it publicly; a buyer must attach the SNIP slip of the project to the tender on Guatecompras, and the register later lists the tender number (NOG) on the project row.
**Rule.** If SEGEPLAN approves a works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** SEGEPLAN, public project list of the national public investment system SNIP (apps.snip.gt)

**Verdict: DEAD.** not ahead of the tender: 68% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 37832 in the file, 24821 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.8%: 1445 of 24821 (95% interval 5.5% to 6.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 99%; n=22725) |
| Baseline 2: matched organisations without the signal | 99% (24 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3449 of 5091 codes ever seen in a notice |
| Lead time (signal to tender) | median 32.0 days; middle half 15.0 to 60.0; 53% at least 30 days ahead (n=1445) |
| Real tenders in scope | 38801; caught 1638 (4.2%); missed 37163 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 31396 | 4.5% (1405) | 4.0% (1563 of 38801) | 1.02 |
| balanced | 365 | 24821 | 5.8% (1445) | 4.2% (1638 of 38801) | 1.00 |
| wide | 730 | 19038 | 6.8% (1288) | 4.2% (1647 of 38801) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24821 scoreable signals (need 30)
- FAIL **hit rate**: 5.8%, 95% interval 5.5% to 6.1% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 3449 of 5091 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 37832 of 37832 dates are estimates; scored 2 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 68% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-26: before 6.6% (1151 of 17387), after 4.0% (294 of 7434)

## Leakage
- Signals with any linked tender: 5091. Tender on or before the signal (and none after): 3440. Same procedure as the signal: 0. Share not ahead: 68%.
- Hits inside 7 days: 138 (9.6%). Signals dated by an archive copy or an estimate: 37832. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5091; already in a notice on or before the signal date: 3449; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-05-26: before 6.6% (1151 of 17387), after 4.0% (294 of 7434). Holds.

## Organisations
- 393 organisations in the signals, 355 found as buyers in the corpus (22 exact name, 322 by name inside name, 11 by key words, 0 by national id); 38 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-28: MUNICIPALIDAD DE QUEZALTEPEQUE, MEJORAMIENTO CAMINO RURAL A TRAVES DE PAVIMENTO EN CASERIO PEDREGALITO ALDEA LA PENA QUEZALTEPEQUE CHIQUIMULA (GT-SNIP-275956). [source](https://apps.snip.gt/snipgt/Views/listado#snip=275956)  
  **Predicted** If SEGEPLAN approves a works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-01-28.  
  **Happened** 2021-06-04, 127 days later: MUNICIPALIDAD DE QUEZALTEPEQUE, CHIQUIMULA, MEJORAMIENTO CAMINO RURAL A TRAVÉS DE PAVIMENTO EN CASERÍO PEDREGALITO, ALDEA LA PEÑA, QUEZALTEPEQUE, CHIQUIMULA. [guatecompras:14654938](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=14654938&o=5)
- **Saw** 2021-11-07: MUNICIPALIDAD DE SAN BARTOLOME JOCOTENANGO, MEJORAMIENTO CAMINO RURAL ALDEA XETEMABAJ SAN BARTOLOME JOCOTENANGO QUICHE (GT-SNIP-282819). [source](https://apps.snip.gt/snipgt/Views/listado#snip=282819)  
  **Predicted** If SEGEPLAN approves a works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2022-11-07.  
  **Happened** 2021-12-09, 32 days later: MUNICIPALIDAD DE SAN BARTOLOMÉ JOCOTENANGO, QUICHÉ, MEJORAMIENTO CAMINO RURAL ALDEA XETEMABAJ, SAN BARTOLOME JOCOTENANGO, QUICHE. [guatecompras:16015444](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=16015444&o=5)
- **Saw** 2022-10-15: MUNICIPALIDAD DE CHIMALTENANGO, MEJORAMIENTO CALLE 5TA CALLE SAN JOSE BETHANIA CHIMALTENANGO CHIMALTENANGO (GT-SNIP-300839). [source](https://apps.snip.gt/snipgt/Views/listado#snip=300839)  
  **Predicted** If SEGEPLAN approves a works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2023-10-15.  
  **Happened** 2022-12-14, 60 days later: MUNICIPALIDAD DE CHIMALTENANGO, CHIMALTENANGO, MEJORAMIENTO CALLE 5TA CALLE SAN JOSE BETHANIA, CHIMALTENANGO, CHIMALTENANGO. [guatecompras:18785263](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=18785263&o=5)
- **Saw** 2023-10-06: MUNICIPALIDAD DE TACANA, MEJORAMIENTO CAMINO RURAL CASERIO VERACRUZ ALDEA SUJCHAY TACANA SAN MARCOS (GT-SNIP-305023). [source](https://apps.snip.gt/snipgt/Views/listado#snip=305023)  
  **Predicted** If SEGEPLAN approves a works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2024-10-05.  
  **Happened** 2023-10-13, 7 days later: MUNICIPALIDAD DE TACANÁ, SAN MARCOS, MEJORAMIENTO CAMINO RURAL CASERÍO VERACRUZ ALDEA SUJCHAY, TACANA, SAN MARCOS. [guatecompras:21342083](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=21342083&o=5)
- **Saw** 2024-06-21: MUNICIPALIDAD DE NUEVO SAN CARLOS, AMPLIACION ESCUELA PRIMARIA OFICIAL RURAL MIXTA NO 1 SECTOR EL CENTRO ALDEA BARRIOS NUEVO SAN CARLOS RETALHULEU (GT-SNIP-331759). [source](https://apps.snip.gt/snipgt/Views/listado#snip=331759)  
  **Predicted** If SEGEPLAN approves a works project (name starts with CONSTRUCCION, MEJORAMIENTO, AMPLIACION or REPOSICION) under a SNIP code, expect a Guatecompras tender tied to that code (SNIP slip attached, or the tender number listed in the register row) within 365 days. Window closes 2025-06-21.  
  **Happened** 2024-07-06, 15 days later: MUNICIPALIDAD DE NUEVO SAN CARLOS, RETALHULEU, AMPLIACION ESCUELA PRIMARIA OFICIAL RURAL MIXTA NO. 1, SECTOR EL CENTRO, ALDEA BARRIOS, NUEVO SAN CARLOS, RETALHULEU. [guatecompras:23489081](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=23489081&o=5)

Signals with no tender (false alarms): 2020-07-03 MUNICIPALIDAD DE ATESCATEMPA (GT-SNIP-258037); 2022-07-23 MUNICIPALIDAD DE SAN CARLOS SIJA (GT-SNIP-299606); 2024-03-28 MUNICIPALIDAD DE SANTA LUCIA LA REFORMA (GT-SNIP-285980).
Tenders with no signal (misses): [guatecompras:32366973](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32366973&o=5) 2026-11-02; [guatecompras:30775159](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=30775159&o=5) 2026-10-30; [guatecompras:32108958](https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32108958&o=5) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-02 to 2026-11-02; plus lab/corpus_extra/w4ca-gt-snip-all.jsonl (41041 tenders). Thresholds: lab/bench.py, top of file.
