# PARTIAL: A national screening or equipment programme names its partners (matched pairs)

**Idea.** When a national body approves a named programme that equips named hospitals, each partner tenders its equipment within months.
**Rule.** If a national programme names a hospital or region as partner, expect its equipment competition within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National programme announcements (Romania CLARA cervical screening, Spain Plan INVEAT)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.14 (95% interval 0.59 to 2.17) over a baseline of 86%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.21 (95% interval 0.59 to 2.45) over a baseline of 80%; need 1.5 with the lower end above 1.2); fails: lead time (median 3.0 days (need 30)); fails: holds after the cut date (cut 2021-06-22: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 10 in the file, 3 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 3 of 3 (95% interval 44% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 100%; n=3) |
| Baseline 2: matched organisations without the signal | 80% (43 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.14 (95% interval 0.59 to 2.17) |
| Lift over matched organisations | 1.21 (95% interval 0.59 to 2.45) |
| Lead time (signal to tender) | median 3.0 days; middle half 3.0 to 23.0; 33% at least 30 days ahead (n=3) |
| Real tenders in scope | 1469; caught 295 (20%); missed 1174 |
| Of those in Viran's dataset | 14 in scope, 11 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 10 | 90% (9) | 12% (171 of 1469) | 1.14 |
| balanced | 365 | 3 | 100% (3) | 20% (295 of 1469) | 1.14 |
| wide | 730 | 3 | 100% (3) | 25% (361 of 1469) | 1.00 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.59 to 2.17) over a baseline of 86%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.21 (95% interval 0.59 to 2.45) over a baseline of 80%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 3.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-22: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (67%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-22: before 100% (3 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 10 organisations in the signals, 10 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-22: Servicio de Salud de las Illes Balears, 2021-06-22 | [link](https://www.lamoncloa.gob.es/consejodeministros/referencias/documents/2021/refc20210622.pdf) | object: Spain-Palma: Radiotherapy devices and supplies. [source](https://www.lamoncloa.gob.es/consejodeministros/referencias/documents/2021/refc20210622.pdf)  
  **Predicted** If a national programme names a hospital or region as partner, expect its equipment competition within 365 days. Window closes 2022-06-22.  
  **Happened** 2021-06-25, 3 days later: Servicio de Salud de las Illes Balears, Acuerdo Marco cerrado múltiple para la adquisición de implantes para procedimientos de embolización y filtros para vena cava inferior para los centros dependientes del Servicio de Salud de las Islas Baleares. [ted:318473-2021](https://ted.europa.eu/en/notice/-/detail/318473-2021)
- **Saw** 2021-06-22: SERVICIO CATALÁN DE LA SALUD, 2021-06-22 | [link](https://www.lamoncloa.gob.es/consejodeministros/referencias/documents/2021/refc20210622.pdf) | object: Spain-Barcelona: Medical equipments. [source](https://www.lamoncloa.gob.es/consejodeministros/referencias/documents/2021/refc20210622.pdf)  
  **Predicted** If a national programme names a hospital or region as partner, expect its equipment competition within 365 days. Window closes 2022-06-22.  
  **Happened** 2021-06-25, 3 days later: Servicio Catalán de la Salud, Adquisición de tres microscopios quirúrgicos para los quirófanos del CS Granollers. [ted:318337-2021](https://ted.europa.eu/en/notice/-/detail/318337-2021)
- **Saw** 2021-06-22: Consorci Mar Parc de Salut de Barcelona, 2021-06-22 | [link](https://www.lamoncloa.gob.es/consejodeministros/referencias/documents/2021/refc20210622.pdf) | object: Spain-Barcelona: Gamma cameras. [source](https://www.lamoncloa.gob.es/consejodeministros/referencias/documents/2021/refc20210622.pdf)  
  **Predicted** If a national programme names a hospital or region as partner, expect its equipment competition within 365 days. Window closes 2022-06-22.  
  **Happened** 2021-08-04, 43 days later: Consorci Mar Parc de Salut de Barcelona, Exp. 339/2021-SSC-PORH: Contratación del suministro sucesivo y continuado de prótesis de rodilla y cimentación con destino al Servicio de Cirugía Ortopédica y Traumatología del CMPSB.. [ted:396081-2021](https://ted.europa.eu/en/notice/-/detail/396081-2021)
Tenders with no signal (misses): [ted:825743-2026](https://ted.europa.eu/en/notice/-/detail/825743-2026) 2026-11-27; [ted:791509-2026](https://ted.europa.eu/en/notice/-/detail/791509-2026) 2026-11-13; [ted:792196-2026](https://ted.europa.eu/en/notice/-/detail/792196-2026) 2026-11-13.

## Earlier claim
- {"where": "signals/proof/hta-coverage.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "proven for named funded programmes (CLARA: first tenders 3 to 4 months after the announcement, the rest within 9 months; INVEAT); dead as a generic HTA or screening decision (Germany lung CT screening: zero tenders cite it)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
