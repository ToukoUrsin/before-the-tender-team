# PARTIAL: Spain: state water project put on public display in the official gazette (project key)

**Idea.** When the water directorate or a river basin authority puts a project on public display in the BOE, a tender quoting the same key should follow.
**Rule.** If a BOE section V-B notice puts a state water project on public display and prints its project key (Clave), expect a tender quoting the same key within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: hit rate (10%, 95% interval 2.8% to 30% (lower end must reach 10%)); fails: holds after the cut date (cut 2022-02-15: before 0% (0 of 10), after 20% (2 of 10); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 51 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 2 of 20 (95% interval 2.8% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 0.91 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 2 codes ever seen in a notice |
| Lead time (signal to tender) | median 374.0 days; middle half 277.0 to 471.0; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 360; caught 2 (0.6%); missed 358 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 26 | 7.7% (2) | 0.6% (2 of 360) | 1.00 |
| balanced | 1095 | 20 | 10% (2) | 0.6% (2 of 360) | n/a |
| wide | 1460 | 17 | 5.9% (1) | 0.6% (2 of 360) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 2.8% to 30% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 2 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 374.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-02-15: before 0% (0 of 10), after 20% (2 of 10); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-02-15: before 0% (0 of 10), after 20% (2 of 10); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-14: Dirección General del Agua, Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la información pública del Proyecto Constructivo de Desdoblamiento del Túnel de San S (04.199-0042/2112). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-15281)  
  **Predicted** If a BOE section V-B notice puts a state water project on public display and prints its project key (Clave), expect a tender quoting the same key within 1095 days. Window closes 2025-05-13.  
  **Happened** 2022-11-10, 180 days later: Dirección General del Agua, Contratación de obra para proyecto de desdoblamiento túnel de San Silvestre (Huelva). Expediente: 04.199-0042/2112.. [boe:BOE-B-2022-34916](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-34916)
- **Saw** 2023-02-07: Dirección General del Agua, Anuncio de la Subdirección General de Protección de las Aguas y Gestión de Riesgos de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la información pública del "Proyecto de Construcción de Prevención de Inundaciones y A (06.435-0190/2111). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-3920)  
  **Predicted** If a BOE section V-B notice puts a state water project on public display and prints its project key (Clave), expect a tender quoting the same key within 1095 days. Window closes 2026-02-06.  
  **Happened** 2024-08-28, 568 days later: Dirección General del Agua, Contratación de obra para proyecto constructivo de prevención de inundaciones y adecuación del cauce del río Adra. Almería. Expediente: 06.435-0190/2111.. [boe:BOE-B-2024-30254](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-30254)

Signals with no tender (false alarms): 2021-01-29 Dirección General del Agua (13.338-0505/2111); 2021-11-25 Dirección General del Agua (06.329-616/2111); 2022-04-22 Dirección General del Agua (13.338-0507/2101).
Tenders with no signal (misses): [ted:817554-2026](https://ted.europa.eu/en/notice/-/detail/817554-2026) 2026-11-25; [ted:817765-2026](https://ted.europa.eu/en/notice/-/detail/817765-2026) 2026-11-25; [boe:BOE-B-2026-38856](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-38856) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pi-es-boe-va-infra.jsonl (16372 tenders). Thresholds: lab/bench.py, top of file.
