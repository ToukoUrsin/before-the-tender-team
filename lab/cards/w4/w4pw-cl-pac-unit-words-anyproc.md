# PROVEN: Chile: plan purchase of any planned procedure type, then licitacion of the same unit with the purchase's words

**Idea.** Every Chilean public body publishes its annual purchase plan in January with a planned month per purchase; the purchase's own words reappear in the tender title.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4053 in the file, 3305 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 423 of 3305 (95% interval 12% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.9% (organisation level; after the signal: 13%; n=3305) |
| Baseline 2: matched organisations without the signal | 1.1% (1297 control organisations) |
| Same organisations, same length of time just before the signal | 7.7% |
| Lift over random days | 1.61 (95% interval 1.39 to 1.87) |
| Lift over matched organisations | 11.06 (95% interval 7.97 to 15.34) |
| Lead time (signal to tender) | median 88.0 days; middle half 44.5 to 133.5; 83% at least 30 days ahead (n=423) |
| Real tenders in scope | 150809; caught 748 (0.5%); missed 150061 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which planned procedure types count
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned competitive"] | 2996 | 14% (405) | 0.5% (720 of 150809) | 1.64 |
| balanced | ["planned competitive", "planned special procedure"] | 3305 | 13% (423) | 0.5% (748 of 150809) | 1.61 |
| wide | ["planned competitive", "planned special procedure", "planned direct"] | 3448 | 12% (429) | 0.5% (754 of 150809) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3305 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 12% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.61 (95% interval 1.39 to 1.87) over a baseline of 7.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.06 (95% interval 7.97 to 15.34) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 13% (290 of 2249), after 13% (133 of 1056)

## Leakage
- Signals with any linked tender: 464. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 19 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 13% (290 of 2249), after 13% (133 of 1056). Holds.

## Organisations
- 1069 organisations in the signals, 954 found as buyers in the corpus (766 exact name, 0 by name inside name, 188 by key words, 0 by national id); 115 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-10: I MUNICIPALIDAD DE LAUTARO [unit 5098], REPUESTOS VEHICULOS EM GENERAL | largest line: REPUESTOS VEHICULOS EM GENERAL | [22-04-011] Repuestos y Accesorios para Mantenimiento y Repa | planned 2023-10 | Licitación | 1 lines | CLP 30000000 (5098-15-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2024-01-29.  
  **Happened** 2023-11-20, 133 days later: I MUNICIPALIDAD DE LAUTARO [unit 5098], SUMINISTRO REPUESTOS PARA VEHICULOS LIVIANOS Y CAM. [mercadopublico:4179-160-LE23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4179-160-LE23)
- **Saw** 2026-01-31: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4161], DISPOSITIVOS DE ORTODONCIA | largest line: DISPOSITIVOS DE ORTODONICA | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 60000000 (4161-31-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-04-29, 88 days later: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4161], DISPOSITIVOS DE ORTODONCIA. [mercadopublico:3240-9-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3240-9-LE26)
- **Saw** 2026-01-31: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4108], GAS PARA LA GOBERNACION MARITIMA DE PUNTA ARENAS Y UU.RR DEPENDIENTES | largest line: GAS PARA LA GOBERNACION MARITIMA DE PUNTA ARENAS Y UU.RR DEPENDIENTES | [22-05-003] Gas | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 37714000 (4108-55-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-03-16, 44 days later: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4108], MATERIALES ELÉCTRICOS PARA FARO SANTO.. [mercadopublico:3187-13-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3187-13-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550], Equipos e Insumos Clinicos 29 | largest line: Estanteria Farmacia | [29-05-002] Adquisición de Maquinarias y Equipos para la Pro | planned 2026-02 | Procedimiento concursal | 28 lines | CLP 59821660 (1057550-67-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-02-19, 19 days later: SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550], Mantencion a Central y Redes de Gases Clinicos. [mercadopublico:1057550-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057550-6-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057532], Convenio - COMPRA DE KITS PARA DETECCION DE VIRUS Y BACTERIAS RESPIRATORIAS POR METODO MOLECULAR RAPIDO (POC MOLECULAR) | largest line: Convenio Kit Point | [22-04-003] Productos Químicos | planned 2026-05 | Procedimiento concursal | 1 lines | CLP 35000000 (1057532-354-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-07-29, 179 days later: SERVICIO DE SALUD OSORNO [unit 1057532], ADQUISICIÓN DE KITS PARA DETECCIÓN DE VIRUS Y BACTERIAS RESPIRATORIAS POR MÉTODO INMUNOCROMATOGRÁFICO TEST RÁPIDO PARA EL SERVICIO DE SALUD OSORNO.. [mercadopublico:1057532-63-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-63-LE26)

Signals with no tender (false alarms): 2022-03-24 DIRECCION DE EDUCACION PUBLICA [unit 1002584] (1002584-19-PC22); 2022-03-24 I MUNICIPALIDAD DE CALLE LARGA [unit 4110] (4110-10-PC22); 2023-07-10 COMISION NACIONAL DE ACREDITACION [unit 6316] (6316-66-PC23).
Tenders with no signal (misses): [mercadopublico:1057509-412-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057509-412-LE26) 2026-11-20; [mercadopublico:1057931-25-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-25-LE26) 2026-11-20; [mercadopublico:1057931-26-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-26-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.
