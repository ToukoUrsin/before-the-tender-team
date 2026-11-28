# PARTIAL: Stock-exchange releases about ended outsourcing contracts (matched pairs)

**Idea.** A listed provider must disclose at once when a public buyer ends an outsourcing contract; the buyer then tenders or insources.
**Rule.** If a listed provider discloses that a public buyer ends its contract, expect the buyer's competition within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Stock-exchange inside-information releases of listed care providers (Finland, Sweden)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (9 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 70% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.01 (95% interval 0.82 to 1.25) over a baseline of 99%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.82 to 1.22) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: lead time (median 6.0 days (need 30)); fails: holds after the cut date (cut 2025-01-28: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 9 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 9 of 9 (95% interval 70% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 100%; n=9) |
| Baseline 2: matched organisations without the signal | 100% (36 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.01 (95% interval 0.82 to 1.25) |
| Lift over matched organisations | 1.00 (95% interval 0.82 to 1.22) |
| Lead time (signal to tender) | median 6.0 days; middle half 3.0 to 9.0; 0% at least 30 days ahead (n=9) |
| Real tenders in scope | 2123; caught 687 (32%); missed 1436 |
| Of those in Viran's dataset | 68 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 9 | 100% (9) | 17% (371 of 2123) | 1.04 |
| balanced | 365 | 9 | 100% (9) | 32% (687 of 2123) | 1.01 |
| wide | 730 | 3 | 100% (3) | 64% (1353 of 2123) | 1.00 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 9 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 70% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.82 to 1.25) over a baseline of 99%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.82 to 1.22) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 6.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-28: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (56%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-28: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-23: Pirkanmaan hyvinvointialue, 2024-10-23 14:10 CET, Pihlajalinna insider info: Pirkanmaa proposes to terminate Kolmostien Terveys (Parkano, Kihniö) and "starts preparing a tender" for North Pirkanmaa | object: Osallistumispyyntö: Pohjois-Pirkanmaan sosiaali- ja terveyspalvelut. [source](https://news.cision.com/pihlajalinna-oyj/r/insider-information--the-wellbeing-services-county-of-pirkanmaa-proposes-to-terminate-pihlajalinna-s,c4055310)  
  **Predicted** If a listed provider discloses that a public buyer ends its contract, expect the buyer's competition within 365 days. Window closes 2025-10-23.  
  **Happened** 2024-10-24, 1 days later: Pirkanmaan hyvinvointialue, Striimauspalvelu. [ted:647082-2024](https://ted.europa.eu/en/notice/-/detail/647082-2024)
- **Saw** 2025-01-28: Universitätsklinikum Magdeburg A.ö.R, 4c | same | object: Rahmenvertrag für Herz-Lungen-Maschinen und Hypothermiegeräte. [source](https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524)  
  **Predicted** If a listed provider discloses that a public buyer ends its contract, expect the buyer's competition within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-02-03, 6 days later: EK-UNICO GmbH, Herzchirurgie. [ted:71787-2025](https://ted.europa.eu/en/notice/-/detail/71787-2025)
- **Saw** 2025-01-28: Universitätsklinikum Halle (Saale) AöR, 2025-01-28, Getinge Year-End Report: phase-out of surgical perfusion (HL 40 heart-lung machine, HCU 40) | object: Zwei typgleiche Herz-Lungen-Maschinen, vier ECMO-Systeme für die Klinik für Herzchirurgie am Universitätsklinikum Halle (Saale) [LOS1: 2 x Herz-Lungen-Maschine; LOS2: 2 x ECMO-System; LO. [source](https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524)  
  **Predicted** If a listed provider discloses that a public buyer ends its contract, expect the buyer's competition within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-01-31, 3 days later: Universitätsklinikum Halle (Saale) AöR, digitale Patientenaufklärung für das Universitätsklinikum Halle (Saale). [ted:70031-2025](https://ted.europa.eu/en/notice/-/detail/70031-2025)
- **Saw** 2025-01-28: AZ Delta vzw, 4f | same | object: Hart-long machines. [source](https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524)  
  **Predicted** If a listed provider discloses that a public buyer ends its contract, expect the buyer's competition within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-02-06, 9 days later: AZ Delta vzw, 3D ganganalyse. [ted:82173-2025](https://ted.europa.eu/en/notice/-/detail/82173-2025)
- **Saw** 2025-01-28: Hospital General Universitario Gregorio Marañón, 4d | same | object: SUMINISTRO, INSTALACIÓN Y PUESTA EN FUNCIONAMIENTO DE UNA PLATAFORMA DE PERFUSIÓN NORMOTÉRMICA PARA DONACIÓN EN ASISTOLIA CONTROLADA Y RECUPERACIÓN REGIONAL NORMOTÉRMICA PARA EL SERVICIO DE CIRUGÍA CARDIACA Y PROGRAMA DE TRANSPLANTES DEL HOSPITAL GENERAL UNIVERSITARIO GREGORIO MA. [source](https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524)  
  **Predicted** If a listed provider discloses that a public buyer ends its contract, expect the buyer's competition within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-02-11, 14 days later: Hospital General Universitario Gregorio Marañón, I. SUMINISTRO DE SISTEMAS, FILTROS Y ALARGADERAS DE INFUSIÓN, SISTEMAS DE BOMBEO DE SANGRE Y PERFORADOR TRANSFERENCIA DE FLUIDOS PARA DISTINTOS SERVICIOS  DEL HOSPITAL GENERAL UNIVERSITARIO GREGORIO MARAÑÓN
 (Lotes: 1- 17). [ted:91330-2025](https://ted.europa.eu/en/notice/-/detail/91330-2025)
Tenders with no signal (misses): [ted:826098-2026](https://ted.europa.eu/en/notice/-/detail/826098-2026) 2026-11-27; [ted:822035-2026](https://ted.europa.eu/en/notice/-/detail/822035-2026) 2026-11-26; [ted:822680-2026](https://ted.europa.eu/en/notice/-/detail/822680-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/stock-releases.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "3 checked pairs plus 1 statistical medtech case; in Finland the release usually comes the same day as the buyer's own minutes; half the terminations ended in insourcing, not a tender"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
