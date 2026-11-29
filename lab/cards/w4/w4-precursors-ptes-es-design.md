# PROVEN: Spain: minor contract for the design of a named project, then the tender (PLACSP)

**Idea.** A town hall that pays an architect a few thousand euros to draw up the project will tender the works some months later.
**Rule.** If a Spanish public buyer publishes on PLACSP a minor contract for the design of a named project (redacción de proyecto, proyecto básico y de ejecución, anteproyecto, memoria valorada), expect that buyer's tender call naming the same project on PLACSP within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 1143 (minor contracts of buyer profiles hosted on PLACSP), monthly archives

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 26006 in the file, 11897 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 1996 of 11897 (95% interval 16% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 19%; n=1899) |
| Baseline 2: matched organisations without the signal | 0.1% (1283 control organisations) |
| Same organisations, same length of time just before the signal | 5.0% |
| Lift over random days | 4.96 (95% interval 3.89 to 6.32) |
| Lift over matched organisations | 327.30 (95% interval 147.89 to 724.33) |
| Lead time (signal to tender) | median 212.0 days; middle half 102.0 to 362.0; 94% at least 30 days ahead (n=1996) |
| Real tenders in scope | 273486; caught 3668 (1.3%); missed 269818 |
| Of those in Viran's dataset | 75 in scope, 0 caught |

## What to tune: how many distinctive words of the project name must all be in the tender title (0.5 = 2 words, 0.75 = 3, 1.0 = 4)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 9900 | 16% (1562) | 1.0% (2805 of 273486) | 5.87 |
| balanced | 0.75 | 11897 | 17% (1996) | 1.3% (3668 of 273486) | 4.96 |
| wide | 0.5 | 13689 | 18% (2525) | 1.8% (4918 of 273486) | 4.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 11897 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 16% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.96 (95% interval 3.89 to 6.32) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 327.30 (95% interval 147.89 to 724.33) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 212.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-09: before 16% (1301 of 8330), after 19% (695 of 3567)

## Leakage
- Signals with any linked tender: 4225. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-09: before 16% (1301 of 8330), after 19% (695 of 3567). Holds.

## Organisations
- 2854 organisations in the signals, 2789 found as buyers in the corpus (1496 exact name, 5 by name inside name, 20 by key words, 1268 by national id); 65 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-23: Consejería Delegada de Agua y Residuos del Campo de Gibraltar, S.A. (ARCGISA) (NIF A11758546), Aprobar la adjudicación de la contratación de consultora técnica para la redacción del proyecto “Renovación del abastecimiento y saneamiento en la calle San Roque, San Martín del Tesorillo, Cádiz”, por cuantía de 11.000, (PLACSP-MENOR-10490703). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=5BvXas5nXfSXQV0WE7lYPw%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for the design of a named project (redacción de proyecto, proyecto básico y de ejecución, anteproyecto, memoria valorada), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2024-06-22.  
  **Happened** 2022-10-03, 102 days later: Consejería Delegada de Agua y Residuos del Campo de Gibraltar, S.A. (ARCGISA) (NIF A11758546), Obra de renovación de la red de Abastecimiento y Saneamiento en la calle San Roque de San Martín del Tesorillo (Cádiz) para la Sociedad Agua y Residuos del Campo de Gibraltar (ARCGISA). [placsp:11284666](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Z11u2HwKq6Wrz3GQd5r6SQ%3D%3D)
- **Saw** 2022-11-16: Servicio Cántabro de Salud (NIF Q3900738J), Contrato menor de servicios scs2022/95, redacción del proyecto básico y de ejecución, dirección de obra y coordinación de seguridad y salud, para el refuerzo estructural del centro de salud covadonga. (PLACSP-MENOR-11556762). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=S7lFp5OT3Hwuf4aBO%2BvQlQ%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for the design of a named project (redacción de proyecto, proyecto básico y de ejecución, anteproyecto, memoria valorada), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2024-11-15.  
  **Happened** 2024-04-29, 530 days later: Servicio Cántabro de Salud (NIF Q3900738J), Obra de refuerzo estructural del Centro de Salud Covadonga. [placsp:14819363](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=qXzdHuPx863CfVQHDepjGQ%3D%3D)
- **Saw** 2023-02-10: Junta de Gobierno Local del Ayuntamiento de Gallur (NIF P5011900G), Redacción del proyecto de la obra "Renovación de redes de abastecimiento y saneamiento y reposición de pavimentos en calle Cristóbal Colón" (PLACSP-MENOR-12115458). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=53%2FyHQkwTRhvYnTkQN0%2FZA%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for the design of a named project (redacción de proyecto, proyecto básico y de ejecución, anteproyecto, memoria valorada), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2025-02-09.  
  **Happened** 2023-03-28, 46 days later: Junta de Gobierno Local del Ayuntamiento de Gallur (NIF P5011900G), Renovación de redes de abastecimiento y saneamiento y reposición de pavimentos en calle Cristóbal Colón. [placsp:12443454](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1zm1YGzaZpESugstABGr5A%3D%3D)
- **Saw** 2023-10-17: Junta de Gobierno Local del Ayuntamiento de Nava de la Asunción (NIF P4016200J), Contrato menor. Servicio de redacción de Proyecto técnico, Dirección de obra y Coordinación de Seguridad y Salud proyecto "Reducción de la demanda y del consumo energético Casa Consistorial y Centro Cultural". Financiado (PLACSP-MENOR-13535170). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=JiKNFGJOoMWP66GS%2BONYvQ%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for the design of a named project (redacción de proyecto, proyecto básico y de ejecución, anteproyecto, memoria valorada), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2025-10-16.  
  **Happened** 2024-05-16, 212 days later: Junta de Gobierno Local del Ayuntamiento de Nava de la Asunción (NIF P4016200J), Contratación de las obras de -Reducción de la demanda y del consumo energético de la Casa Consistorial y del Centro Cultural-, - R.D. 692/2021, de 3 de agosto, (Programa DUS 5000) en el marco del programa de Regeneración y Reto Demográfico del Plan de Recuperación, Transformación y Resiliencia -Fina. [placsp:14930631](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=lhihZpvuiLXmnwcj%2BxbdTg%3D%3D)
- **Saw** 2024-05-24: Alcaldía del Ayuntamiento de Montitxelvo (NIF P4617700B), Redacción del proyecto básico y de ejecución de la obra "Cubierta para pista preexistente de frontón en el polideportivo municipal de Montitxelvo" (PLACSP-MENOR-14995428). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Q4F1x%2BD%2FoaiExvMJXBMHHQ%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for the design of a named project (redacción de proyecto, proyecto básico y de ejecución, anteproyecto, memoria valorada), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-05-24.  
  **Happened** 2025-05-21, 362 days later: Alcaldía del Ayuntamiento de Montitxelvo (NIF P4617700B), Cubierta para pista preexistente de frontón en el polideportivo municipal . [placsp:17319473](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=bmX3GMVZXeH5Rey58Yagpg%3D%3D)

Signals with no tender (false alarms): 2022-04-01 Presidencia de la Confederación Hidrográfica del Ebro (NIF Q5017001H) (PLACSP-MENOR-9648725); 2023-02-16 Consejo de Gobierno Insular del Cabildo Insular de Tenerife (NIF P3800001D) (PLACSP-MENOR-12156891); 2023-12-30 Alcaldía del Ayuntamiento de Gaibiel (NIF P1206500I) (PLACSP-MENOR-14051687).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824726-2026](https://ted.europa.eu/en/notice/-/detail/824726-2026) 2026-11-27; [ted:824787-2026](https://ted.europa.eu/en/notice/-/detail/824787-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-precursors-ptes-placsp-calls.jsonl (467766 tenders). Thresholds: lab/bench.py, top of file.
