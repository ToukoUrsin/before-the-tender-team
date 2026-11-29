# PARTIAL: Spain, DANA of October 2024: listed municipality, emergency or direct award naming the DANA

**Idea.** A municipality in the decree annex buys clean-up and repairs without a tender in the first weeks.
**Rule.** If a municipality is in the annex of the DANA decree-laws, expect an emergency procedure, negotiated procedure without publicity or minor contract from it that names the DANA within 180 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Real Decreto-ley 6/2024 (BOE 6 Nov 2024) annex and Real Decreto-ley 7/2024 (BOE 12 Nov 2024) annex: municipalities hit by the DANA of 28 Oct to 4 Nov 2024

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 0.58 (95% interval 0.45 to 0.77) over a baseline of 68%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-11-06: before 51% (40 of 78), after 3.9% (1 of 26))

| | |
|---|---|
| Signals | 112 in the file, 104 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 41 of 104 (95% interval 31% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.4% (organisation level; after the signal: 39%; n=104) |
| Baseline 2: matched organisations without the signal | 68% (40 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 8.13 (95% interval 3.38 to 19.56) |
| Lift over matched organisations | 0.58 (95% interval 0.45 to 0.77) |
| Lead time (signal to tender) | median 44.0 days; middle half 35.0 to 82.0; 76% at least 30 days ahead (n=41) |
| Real tenders in scope | 1645; caught 895 (54%); missed 750 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 104 | 31% (32) | 37% (602 of 1645) | 6.25 |
| balanced | 180 | 104 | 39% (41) | 54% (895 of 1645) | 8.13 |
| wide | 365 | 104 | 53% (55) | 73% (1201 of 1645) | 58.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 104 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 31% to 49% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.13 (95% interval 3.38 to 19.56) over a baseline of 4.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.58 (95% interval 0.45 to 0.77) over a baseline of 68%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 44.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-06: before 51% (40 of 78), after 3.9% (1 of 26)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (7.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-06: before 51% (40 of 78), after 3.9% (1 of 26). Does not hold.

## Organisations
- 112 organisations in the signals, 104 found as buyers in the corpus (96 exact name, 6 by name inside name, 2 by key words, 0 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-06: Ayuntamiento de Mislata, RDL 6/2024, annex of municipalities hit by the DANA of 28 October to 4 November 2024: Mislata. [source](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-22928)  
  **Predicted** If a municipality is in the annex of the DANA decree-laws, expect an emergency procedure, negotiated procedure without publicity or minor contract from it that names the DANA within 180 days. Window closes 2025-05-05.  
  **Happened** 2024-12-20, 44 days later: Ayuntamiento de Mislata, Reparación de vehículos Policiales por DANA. [placsp:16334124](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=qU02yEkGQ61%2BF6L2uCfUWg%3D%3D)
- **Saw** 2024-11-06: Ayuntamiento de Sueca, RDL 6/2024, annex of municipalities hit by the DANA of 28 October to 4 November 2024: Sueca. [source](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-22928)  
  **Predicted** If a municipality is in the annex of the DANA decree-laws, expect an emergency procedure, negotiated procedure without publicity or minor contract from it that names the DANA within 180 days. Window closes 2025-05-05.  
  **Happened** 2024-12-11, 35 days later: Ayuntamiento de Sueca, Servicio de trabajos de limpieza de  fango y reparaciones en la estación de bombeo "Pozo de Sant Roc". [placsp:16254955](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1frV7nArvZbN3k3tjedSGw%3D%3D)
- **Saw** 2024-11-06: Ayuntamiento de València, RDL 6/2024, annex of municipalities hit by the DANA of 28 October to 4 November 2024: València - PEDANÍAS SUR: Faitanar, La Torre, Forn d'Alcedo, Castellar-Oliveral, Pinedo, El Saler, El Perellonet y El Palmar. [source](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-22928)  
  **Predicted** If a municipality is in the annex of the DANA decree-laws, expect an emergency procedure, negotiated procedure without publicity or minor contract from it that names the DANA within 180 days. Window closes 2025-05-05.  
  **Happened** 2025-01-27, 82 days later: Ayuntamiento de València, contrato de servicios de Alojamiento del personal de limpieza y recogida de residuos de empresas y trabajadores/as procedente de otras ciudades (Madrid/Bilbao), hospedados en distintas fechas, comprendidas todas ellas entre el 18 y el 29 de noviembre de 2024 dada la imperiosa necesidad derivada de los efectos de la DANA del 29 de octubre.. [placsp:16551758](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Kk3Vo2GNrF2S81gZFETWmA%3D%3D)
- **Saw** 2024-11-06: Ayuntamiento de Torrent, RDL 6/2024, annex of municipalities hit by the DANA of 28 October to 4 November 2024: Torrent. [source](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-22928)  
  **Predicted** If a municipality is in the annex of the DANA decree-laws, expect an emergency procedure, negotiated procedure without publicity or minor contract from it that names the DANA within 180 days. Window closes 2025-05-05.  
  **Happened** 2024-11-19, 13 days later: Ayuntamiento de Torrent, Contrato de emergencia consistente en la adquisición de terminales TETRA para los voluntarios de Protección Civil, para la reposición de los que con motivo de los servicios realizados con motivo de la DANA han quedado inservibles (10 terminales radio portátil con encriptación TEA y GPS, batería, antena, cargador y funda de piel).. [placsp:16101713](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=bnbtSCVSLlAadbH3CysQuQ%3D%3D)
- **Saw** 2024-11-06: Ayuntamiento de Pedralba, RDL 6/2024, annex of municipalities hit by the DANA of 28 October to 4 November 2024: Pedralba. [source](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-22928)  
  **Predicted** If a municipality is in the annex of the DANA decree-laws, expect an emergency procedure, negotiated procedure without publicity or minor contract from it that names the DANA within 180 days. Window closes 2025-05-05.  
  **Happened** 2025-03-09, 123 days later: Ayuntamiento de Pedralba, adquisición de electrodomésticos para afectados por la DANA. [placsp:16865752](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=j%2BpjGkOwq52HCIsjvJ3rhQ%3D%3D)

Signals with no tender (false alarms): 2024-11-06 Ayuntamiento de Albal; 2024-11-06 Ayuntamiento de Letur; 2024-11-12 Ayuntamiento de Bayarque.
Tenders with no signal (misses): [placsp:21022486](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=KOiMB09bEnecCF8sV%2BqtYA%3D%3D) 2026-11-27; [placsp:21013668](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=6rJMaDsxUB%2BAAM7L03kM8A%3D%3D) 2026-11-26; [placsp:21013966](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Ypzr%2Fphgkj9LAIVZdUs8KA%3D%3D) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-27 to 2026-11-27; plus lab/corpus_extra/w4sa-disasters-es-placsp.jsonl (52346 tenders). Thresholds: lab/bench.py, top of file.
