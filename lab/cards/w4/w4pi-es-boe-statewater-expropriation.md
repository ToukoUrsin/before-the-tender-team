# PARTIAL: Spain: land of a state water project called for occupation or payment (BOE)

**Idea.** A state water project must be put on public display (project, environmental study, list of affected land) and approved before its works can be tendered; the notices are in the state gazette months to years before the works call.
**Rule.** If the BOE publishes an expropriation step of a Spanish state water project (occupation records, payments, need of occupation), expect a works tender for the same project from a state water body within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado (BOE), section V-B (other official notices), daily summaries from the BOE open-data API

**Verdict: PARTIAL.** fails: hit rate (8.1%, 95% interval 4.8% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.86 (95% interval 1.03 to 7.97) over a baseline of 2.6%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-06-04: before 9.8% (11 of 112), after 4.2% (2 of 48))

| | |
|---|---|
| Signals | 195 in the file, 160 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.1%: 13 of 160 (95% interval 4.8% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 8.1%; n=160) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 2.86 (95% interval 1.03 to 7.97) |
| Lift over matched organisations | 27.00 (95% interval 1.62 to 450.38) |
| Lead time (signal to tender) | median 42.0 days; middle half 17.0 to 85.0; 62% at least 30 days ahead (n=13) |
| Real tenders in scope | 1007; caught 27 (2.7%); missed 980 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 176 | 8.0% (14) | 2.4% (24 of 1007) | 3.70 |
| balanced | 365 | 160 | 8.1% (13) | 2.7% (27 of 1007) | 2.86 |
| wide | 730 | 131 | 11% (14) | 3.1% (31 of 1007) | 2.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 160 scoreable signals (need 30)
- FAIL **hit rate**: 8.1%, 95% interval 4.8% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.86 (95% interval 1.03 to 7.97) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.00 (95% interval 1.62 to 450.38) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-06-04: before 9.8% (11 of 112), after 4.2% (2 of 48)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-04: before 9.8% (11 of 112), after 4.2% (2 of 48). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-11: Organismos estatales del agua (España), Confederación Hidrográfica del Cantábrico: Anuncio de la Confederación Hidrográfica del Cantábrico, O.A. para el Levantamiento de Actas Previas a la ocupación de los bienes afectados por las obras del "Proyecto de recuperación medioambiental del río Saja entre los puentes de Santa Lucía y Virgen de  (BOE-B-2022-24878). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-24878)  
  **Predicted** If the BOE publishes an expropriation step of a Spanish state water project (occupation records, payments, need of occupation), expect a works tender for the same project from a state water body within 365 days. Window closes 2023-08-11.  
  **Happened** 2022-11-04, 85 days later: Organismos estatales del agua (España), Proyecto de recuperación medioambiental del río Saja entre los puentes de Santa Lucía y Virgen de la Peña, en los términos municipales de Cabezón de la Sal y Mazcuerras (Cantabria).. [placsp:S2817039G:01.415-0039/2111](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=KfJk%2Bmc7FLUuf4aBO%2BvQlQ%3D%3D)
- **Saw** 2023-10-07: Organismos estatales del agua (España), Mancomunidad de los Canales del Taibilla: Anuncio de la Mancomunidad de los Canales del Taibilla sobre levantamiento de actas previas a la ocupación de fincas afectadas por las obras del "Proyecto 05/22 de renovación de la red de Torrealta en la zona norte de Orihuela. Conducción principal (Ac/Vario (BOE-B-2023-29015). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-29015)  
  **Predicted** If the BOE publishes an expropriation step of a Spanish state water project (occupation records, payments, need of occupation), expect a works tender for the same project from a state water body within 365 days. Window closes 2024-10-06.  
  **Happened** 2023-10-24, 17 days later: Organismos estatales del agua (España), Obras correspondientes al proyecto de renovación de la red de Torrealta en la zona norte de Orihuela. Ramales de Cox y Redován (AC/VARIOS). [placsp:Q3017002A:O-05/22-05](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=OnAOMSFe6JfXOjazN1Dw9Q%3D%3D)
- **Saw** 2024-04-02: Organismos estatales del agua (España), Confederación Hidrográfica del Miño-Sil: Anuncio de la Confederación Hidrográfica del Miño-Sil, O.A. de convocatoria para el levantamiento de las actas previas a la ocupación y actas de ocupación relativas a bienes y derechos afectados por expropiación forzosa para la ejecución de las obras del "Pro (BOE-B-2024-11798). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-11798)  
  **Predicted** If the BOE publishes an expropriation step of a Spanish state water project (occupation records, payments, need of occupation), expect a works tender for the same project from a state water body within 365 days. Window closes 2025-04-02.  
  **Happened** 2024-04-08, 6 days later: Organismos estatales del agua (España), Proyecto de actuaciones para reducir el riesgo de inundación del río Rato en el entorno de la glorieta de la calle Serra de Meira. T.M. Lugo. PDM MIÑO-SIL ALCH0ICET29UR2380. [placsp:Q3200109A:40/24/DT/PAS/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=KVBkDuWmEnCcTfjQf3USOg%3D%3D)
- **Saw** 2024-06-04: Organismos estatales del agua (España), Mancomunidad de los Canales del Taibilla: Anuncio de la Mancomunidad de los Canales del Taibilla sobre levantamiento de actas previas a la ocupación de fincas afectadas por las obras del proyecto de nueva conducción de Lorquí a Ceutí (Mu/Varios). (BOE-B-2024-20501). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-20501)  
  **Predicted** If the BOE publishes an expropriation step of a Spanish state water project (occupation records, payments, need of occupation), expect a works tender for the same project from a state water body within 365 days. Window closes 2025-06-04.  
  **Happened** 2024-07-16, 42 days later: Organismos estatales del agua (España), Obras correspondientes al proyecto 05/23 de nueva conducción de Lorquí a Ceutí (MU/VARIOS). [placsp:Q3017002A:O-05/23-09](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=xVbIHrWBnUaP66GS%2BONYvQ%3D%3D)
- **Saw** 2024-10-03: Organismos estatales del agua (España), Confederación Hidrográfica del Miño-Sil: Anuncio de la Confederación Hidrográfica del Miño-Sil, O.A. de convocatoria para el levantamiento de las actas previas a la ocupación y actas de ocupación relativas a bienes y derechos afectados por expropiación forzosa para la ejecución de las obras del "Pro (BOE-B-2024-35145). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-35145)  
  **Predicted** If the BOE publishes an expropriation step of a Spanish state water project (occupation records, payments, need of occupation), expect a works tender for the same project from a state water body within 365 days. Window closes 2025-10-03.  
  **Happened** 2024-12-30, 88 days later: Organismos estatales del agua (España), Proyecto de actuaciones de mejora de la accesibilidad y recuperación ambiental del rio Caselas en el término municipal de Tui (Pontevedra).. [placsp:Q3200109A:113/24/DT/PAS/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ktddXNKLJYB4zIRvjBVCSw%3D%3D)

Signals with no tender (false alarms): 2021-01-05 Organismos estatales del agua (España) (BOE-B-2021-507); 2022-06-27 Organismos estatales del agua (España) (BOE-B-2022-20901); 2024-05-07 Organismos estatales del agua (España) (BOE-B-2024-16442).
Tenders with no signal (misses): [placsp:Q3017002A:O-12/24-08](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=tQFGILHe0x6AAM7L03kM8A%3D%3D) 2026-11-27; [placsp:Q3200109A:178/26/DT/PAS/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ez34SOL3qEhSYrkJkLlFdw%3D%3D) 2026-11-26; [ted:817554-2026](https://ted.europa.eu/en/notice/-/detail/817554-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-05-23 to 2026-11-27; plus lab/corpus_extra/w4pi-es-placsp-statewater.jsonl (3640 tenders). Thresholds: lab/bench.py, top of file.
