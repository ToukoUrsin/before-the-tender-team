# PARTIAL: Spain: a health service buys a Plan INVEAT device (award notice on TED) -> its maintenance call for that device type 24 to 36 months later

**Idea.** The 2022 award notices of the national renewal plan for scanners and linear accelerators give a dated installed base; when the two-year warranty runs out the health service has to tender maintenance for the device.
**Rule.** If a Spanish health service publishes an award notice for a Plan INVEAT device (CT, MRI, PET-CT, gamma camera, angiography room, linear accelerator, brachytherapy unit), expect a call for tenders for maintenance (CPV 504 or "mantenimiento") naming that device type from the same health service or one of its hospitals between 24 and 36 months later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract award notices whose text names "INVEAT" (TED search API, full text)

**Verdict: PARTIAL.** fails: hit rate (9.2%, 95% interval 5.2% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.83 (95% interval 0.40 to 1.74) over a baseline of 11%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-09-01: before 17% (9 of 52), after 2.9% (2 of 68))

| | |
|---|---|
| Signals | 120 in the file, 120 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.2%: 11 of 120 (95% interval 5.2% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 9.2%; n=120) |
| Baseline 2: matched organisations without the signal | 0.2% (26 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 0.83 (95% interval 0.40 to 1.74) |
| Lift over matched organisations | 16.43 (95% interval 1.49 to 181.04) |
| Lead time (signal to tender) | median 794.0 days; middle half 746.0 to 976.5; 100% at least 30 days ahead (n=11) |
| Real tenders in scope | 945; caught 7 (0.7%); missed 938 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how wide the window around the end of the warranty is
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [820, 1005] | 120 | 1.7% (2) | 0.3% (3 of 945) | 0.26 |
| balanced | 1095 | 120 | 9.2% (11) | 0.7% (7 of 945) | 0.83 |
| wide | [545, 1280] | 119 | 23% (27) | 1.4% (13 of 945) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 120 scoreable signals (need 30)
- FAIL **hit rate**: 9.2%, 95% interval 5.2% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.83 (95% interval 0.40 to 1.74) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.43 (95% interval 1.49 to 181.04) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 794.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-09-01: before 17% (9 of 52), after 2.9% (2 of 68)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 120.

## Out of time
- cut 2022-09-01: before 17% (9 of 52), after 2.9% (2 of 68). Does not hold.

## Organisations
- 17 organisations in the signals, 17 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-24: Gerencia de Asistencia Sanitaria del Bierzo, TED award notice naming Plan INVEAT: CT scanner bought (Suministro, respetuoso con el medio ambiente, de un equipo de tomografía computarizada, correspondiente al lote 2-Equipo de TC Tipo 2, del Acuerdo Marco nº 2021) (338775-2022). [source](https://ted.europa.eu/en/notice/-/detail/338775-2022)  
  **Predicted** If a Spanish health service publishes an award notice for a Plan INVEAT device (CT, MRI, PET-CT, gamma camera, angiography room, linear accelerator, brachytherapy unit), expect a call for tenders for maintenance (CPV 504 or "mantenimiento") naming that device type from the same health service or one of its hospitals between 24 and 36 months later. Window closes 2025-06-23.  
  **Happened** 2024-08-26, 794 days later: Gerencia de Asistencia Sanitaria de Palencia, mantenimiento tomografo computerizado. [ted:510301-2024](https://ted.europa.eu/en/notice/-/detail/510301-2024)
- **Saw** 2022-07-29: Consejería de Sanidad del Gobierno de Canarias, TED award notice naming Plan INVEAT: gamma camera / SPECT-CT bought (Suministro de un equipo Equipo Spect-TC banda 2 del lote 2 del Acuerdo Marco AM 2021/105 para el Suministro, respetuoso con el medio ambiente, de equipos SPECT-) (413266-2022). [source](https://ted.europa.eu/en/notice/-/detail/413266-2022)  
  **Predicted** If a Spanish health service publishes an award notice for a Plan INVEAT device (CT, MRI, PET-CT, gamma camera, angiography room, linear accelerator, brachytherapy unit), expect a call for tenders for maintenance (CPV 504 or "mantenimiento") naming that device type from the same health service or one of its hospitals between 24 and 36 months later. Window closes 2025-07-28.  
  **Happened** 2024-08-12, 745 days later: Dirección del Servicio Canario de Salud, Suministro respetuoso con el medio ambiente con instalación, puesta en marcha, formación y mantenimiento durante el periodo de garantía, de un sistema de Tomografía Axial Computarizada con capacidad de detección de imagen espectral. [ted:484154-2024](https://ted.europa.eu/en/notice/-/detail/484154-2024)
- **Saw** 2022-07-29: Consejería de Sanidad del Gobierno de Canarias, TED award notice naming Plan INVEAT: CT scanner bought (Suministro de un Equipo de TC de Simulación de Radioterapia del lote 4 del Acuerdo Marco AM 2021/102 para el Suministro, respetuoso con el medio ambiente, de eq) (413007-2022). [source](https://ted.europa.eu/en/notice/-/detail/413007-2022)  
  **Predicted** If a Spanish health service publishes an award notice for a Plan INVEAT device (CT, MRI, PET-CT, gamma camera, angiography room, linear accelerator, brachytherapy unit), expect a call for tenders for maintenance (CPV 504 or "mantenimiento") naming that device type from the same health service or one of its hospitals between 24 and 36 months later. Window closes 2025-07-28.  
  **Happened** 2024-08-12, 745 days later: Dirección del Servicio Canario de Salud, Suministro respetuoso con el medio ambiente con instalación, puesta en marcha, formación y mantenimiento durante el periodo de garantía, de un sistema de Tomografía Axial Computarizada con capacidad de detección de imagen espectral. [ted:484154-2024](https://ted.europa.eu/en/notice/-/detail/484154-2024)
- **Saw** 2022-08-19: Servicio de Salud de las Illes Balears, TED award notice naming Plan INVEAT: CT scanner bought (Suministro, respetuoso con el medio ambiente, de un equipo de TC Tipo 2, LOTE 2 AM 2021/102 del Plan INVEAT, con destino al servicio de Radiología del Hospital ) (452959-2022). [source](https://ted.europa.eu/en/notice/-/detail/452959-2022)  
  **Predicted** If a Spanish health service publishes an award notice for a Plan INVEAT device (CT, MRI, PET-CT, gamma camera, angiography room, linear accelerator, brachytherapy unit), expect a call for tenders for maintenance (CPV 504 or "mantenimiento") naming that device type from the same health service or one of its hospitals between 24 and 36 months later. Window closes 2025-08-18.  
  **Happened** 2025-07-09, 1055 days later: Servicio de Salud de las Illes Balears, Servicio de mantenimiento integral del equipo de tomografía computarizada PHILIPS Incisive CT Premium del Hospital Can Misses.. [ted:447586-2025](https://ted.europa.eu/en/notice/-/detail/447586-2025)
- **Saw** 2022-12-07: Servicio de Salud de las Illes Balears, TED award notice naming Plan INVEAT: CT scanner bought (Suministro e instalación de un TAC Intraoperatorio con destino al área quirúrgica HUSE) (679801-2022). [source](https://ted.europa.eu/en/notice/-/detail/679801-2022)  
  **Predicted** If a Spanish health service publishes an award notice for a Plan INVEAT device (CT, MRI, PET-CT, gamma camera, angiography room, linear accelerator, brachytherapy unit), expect a call for tenders for maintenance (CPV 504 or "mantenimiento") naming that device type from the same health service or one of its hospitals between 24 and 36 months later. Window closes 2025-12-06.  
  **Happened** 2025-07-09, 945 days later: Servicio de Salud de las Illes Balears, Servicio de mantenimiento integral del equipo de tomografía computarizada PHILIPS Incisive CT Premium del Hospital Can Misses.. [ted:447586-2025](https://ted.europa.eu/en/notice/-/detail/447586-2025)

Signals with no tender (false alarms): 2022-06-20 Servicio de Salud de las Illes Balears (329920-2022); 2022-08-30 Gerencia Regional de Salud de Castilla y León (470972-2022); 2022-11-11 SERVICIO ANDALUZ DE SALUD (628600-2022).
Tenders with no signal (misses): [ted:819621-2026](https://ted.europa.eu/en/notice/-/detail/819621-2026) 2026-11-25; [ted:819668-2026](https://ted.europa.eu/en/notice/-/detail/819668-2026) 2026-11-25; [ted:819975-2026](https://ted.europa.eu/en/notice/-/detail/819975-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
