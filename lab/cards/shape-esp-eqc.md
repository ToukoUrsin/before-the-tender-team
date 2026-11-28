# DEAD: ESP: codes of prefix EQC (shape AAA9999-999999-A) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of ESP, prefix EQC (shape AAA9999-999999-A)

**Verdict: DEAD.** not ahead of the tender: 90% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 361 in the file, 312 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.8%: 18 of 312 (95% interval 3.7% to 8.9%) |
| Baseline 1: same organisations, random days | 94% (organisation level; after the signal: 94%; n=312) |
| Baseline 2: matched organisations without the signal | 90% (277 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.00 (95% interval 0.96 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.05 (95% interval 1.00 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 240 of 273 codes ever seen in a notice |
| Lead time (signal to tender) | median 36.0 days; middle half 13.2 to 64.8; 67% at least 30 days ahead (n=18) |
| Real tenders in scope | 4731; caught 28 (0.6%); missed 4703 |
| Of those in Viran's dataset | 11 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 341 | 5.9% (20) | 0.6% (27 of 4731) | 1.03 |
| balanced | 365 | 312 | 5.8% (18) | 0.6% (28 of 4731) | 1.00 |
| wide | 730 | 292 | 4.5% (13) | 0.7% (32 of 4731) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 312 scoreable signals (need 30)
- FAIL **hit rate**: 5.8%, 95% interval 3.7% to 8.9% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 240 of 251 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.96 to 1.04) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 90% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-13: before 2.8% (6 of 218), after 13% (12 of 94)

## Leakage
- Signals with any linked tender: 251. Tender on or before the signal (and none after): 226. Same procedure as the signal: 0. Share not ahead: 90%.
- Hits inside 7 days: 1 (5.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 361.
- Codes seen in any notice: 273; already in a notice on or before the signal date: 240; only ever in awards, direct awards or prior notices (no call): 22.

## Out of time
- cut 2023-01-13: before 2.8% (6 of 218), after 13% (12 of 94). Holds.

## Organisations
- 77 organisations in the signals, 77 found as buyers in the corpus (77 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-27: FUNDACION CENTRO DE REGULACIÓN GENÓMICA, SUMINISTRO E INSTALACIÓN DE UN SECUENCIADOR DE ADN A GRAN ESCALA PARA EL CENTRO DE REGULACIÓN GENÓMICA (CRG) (EQC2021-006925-P). [source](https://ted.europa.eu/en/notice/-/detail/727322-2022)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2023-12-27.  
  **Happened** 2023-04-28, 122 days later: FUNDACION CENTRO DE REGULACIÓN GENÓMICA, SUM. E INST. DE UN SISTEMA DE ALTO RENDIMENTO DE CÓDIGOS DE BARRA PARA MICROFLUÍDICA DE CÉLULA Y MOLÉCULA ÚNICA Y UN CLÚSTER DE ANÁLISIS DE DATOS DE SECUENCIACIÓN PARA EL CRG. [ted:259569-2023](https://ted.europa.eu/en/notice/-/detail/259569-2023)
- **Saw** 2023-03-03: Rectorado de la Universidad de Zaragoza, Suministro de equipamiento: Lote1: Máquina de fabricación aditiva de componentes metálicos, Lote 2: Equipo de tomografía computarizada por rayos X como parte del proyecto EQC2021-007097-P financiado p (EQC2021-007097-P). [source](https://ted.europa.eu/en/notice/-/detail/132561-2023)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2024-03-02.  
  **Happened** 2023-03-10, 7 days later: Rectorado de la Universidad de Zaragoza, Suministro de equipamiento: Lote1: Máquina de fabricación aditiva de componentes metálicos, Lote 2: Equipo de tomografía computarizada por rayos X como parte del proyecto EQC2021-007097-P financiado por MCIN/AEI/10.13039/501100011033 y por la Unión Europea NextGenerationEU/PRTR, en el marco del Plan de Recuperación, Transformación y Resiliencia - Financiado por la Unión Europea- NextGenerationEU.. [ted:148637-2023](https://ted.europa.eu/en/notice/-/detail/148637-2023)
- **Saw** 2025-05-16: Rectorado de la Universidad Miguel Hernández de Elche, Suministro de renovación y mejora de los equipamientos de limpieza, desinfección y esterilización ( (PROYECTO EQC2024-008827-P) para el Servicio de Experimentación Animal de la Universidad Miguel Hern (EQC2024-008827-P). [source](https://ted.europa.eu/en/notice/-/detail/316237-2025)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-07-07, 52 days later: Rectorado de la Universidad Miguel Hernández de Elche, Suministro de renovación y mejora de los equipamientos de limpieza, desinfección y esterilización ( (PROYECTO EQC2024-008827-P financiada por MICIU/AEI /10.13039/501100011033 y por “FEDER, UE”) para el Servicio de Experimentación Animal de la Universidad Miguel Hernández de Elche.. [ted:440555-2025](https://ted.europa.eu/en/notice/-/detail/440555-2025)
- **Saw** 2025-09-17: Rectorado de la Universidad Miguel Hernández de Elche, Contrato de suministro e instalación de un laboratorio de medidas electromagnéticas para caracterización de dispositivos de radiofrecuencia y medidas de compatibilidad electromagnética para la Univers (EQC2024-007981-P). [source](https://ted.europa.eu/en/notice/-/detail/607240-2025)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2026-09-17.  
  **Happened** 2025-10-22, 35 days later: Rectorado de la Universidad Miguel Hernández de Elche, Contrato de suministro e instalación de un laboratorio de medidas electromagnéticas para caracterización de dispositivos de radiofrecuencia y medidas de compatibilidad electromagnética para la Universidad Miguel Hernández de Elche. (Proyecto EQC2024-007981-P).. [ted:694309-2025](https://ted.europa.eu/en/notice/-/detail/694309-2025)
- **Saw** 2025-10-29: Rectorado de la Universidad de les Illes Balears, Adquisicion de un equipo compacto de analisis de interacciones moleculares y parametros cineticos asociados, basado en SPR para la Universidad de las Illes Balears, financiado con cargo al proyecto EQ (EQC2024-008200-P). [source](https://ted.europa.eu/en/notice/-/detail/714164-2025)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2026-10-29.  
  **Happened** 2025-11-10, 12 days later: Rectorado de la Universidad de les Illes Balears, Adquisicion de un equipo compacto de analisis de interacciones moleculares y parametros cineticos asociados, basado en SPR para la Universidad de las Illes Balears, financiado con cargo al proyecto EQC2024-008200-P, Subprograma Estatal de Infraestructuras de investigacion y Equipamiento Cientifico-Tecnico en el marco del plan estatal de investigacion cientifica y tecnica y de innovacion 2021-2023. [ted:743719-2025](https://ted.europa.eu/en/notice/-/detail/743719-2025)

Signals with no tender (false alarms): 2021-01-12 Rectorado de la Universidad de Cádiz (EQC2018-004147-P); 2021-08-27 UNIVERSIDADE DA CORUÑA (EQC2019-006022-P); 2022-12-23 Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P. (EQC2021-007200-P).
Tenders with no signal (misses): [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27; [ted:825368-2026](https://ted.europa.eu/en/notice/-/detail/825368-2026) 2026-11-27; [ted:825815-2026](https://ted.europa.eu/en/notice/-/detail/825815-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
