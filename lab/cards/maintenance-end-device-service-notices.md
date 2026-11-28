# DEAD: TED: a maintenance or service notice that names a big device

**Idea.** A hospital that buys maintenance for a named MRI, CT, linac or lab instrument will tender its replacement next.
**Rule.** If a buyer publishes a maintenance or service notice naming a device class, expect a supply competition from the same buyer for the same device class within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Local TED mirror (maintenance/service notices whose text names a device class) plus 173 direct-award maintenance notices from the TED search API

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.09, interval 0.96 to 1.25, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2777 in the file, 535 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 248 of 535 (95% interval 42% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 46%; n=535) |
| Baseline 2: matched organisations without the signal | 22% (1389 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.09 (95% interval 0.96 to 1.25) |
| Lift over matched organisations | 2.13 (95% interval 1.77 to 2.57) |
| Lead time (signal to tender) | median 160.5 days; middle half 50.0 to 359.5; 84% at least 30 days ahead (n=248) |
| Real tenders in scope | 63270; caught 1304 (2.1%); missed 61966 |
| Of those in Viran's dataset | 834 in scope, 29 caught |

## What to tune: how long we wait for the replacement tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1510 | 37% (559) | 1.7% (1066 of 63270) | 1.14 |
| balanced | 730 | 535 | 46% (248) | 2.1% (1304 of 63270) | 1.09 |
| wide | 1100 | 1 | 0% (0) | 2.1% (1336 of 63270) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 535 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 42% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.96 to 1.25) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.13 (95% interval 1.77 to 2.57) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 160.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-26: before 44% (164 of 376), after 53% (84 of 159)

## Leakage
- Signals with any linked tender: 1100. Tender on or before the signal (and none after): 0. Same procedure as the signal: 132. Share not ahead: 7.4%.
- Hits inside 7 days: 13 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2777.

## Out of time
- cut 2024-08-26: before 44% (164 of 376), after 53% (84 of 159). Holds.

## Organisations
- 774 organisations in the signals, 774 found as buyers in the corpus (233 exact name, 0 by name inside name, 0 by key words, 541 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-05: Dirección General de Gestión Económica, Contratación e Infraestructuras de la Conselleria de Sanidad, Maintenance/service notice naming SEQ: Servicio de Mantenimiento preventivo y correctivo de equipos para secuenciación genómica y pequeños equipos para los Laboratorios de Salud Pública de la Conselleria de Sanidad de la Generalitat Valenciana. || Servicio de  (135000-2024). [source](https://ted.europa.eu/en/notice/-/detail/135000-2024)  
  **Predicted** If a buyer publishes a maintenance or service notice naming a device class, expect a supply competition from the same buyer for the same device class within 730 days. Window closes 2026-03-05.  
  **Happened** 2024-08-06, 154 days later: Dirección General de Gestión Económica, Contratación e Infraestructuras de la Conselleria de Sanidad, Suministro e instalación del equipamiento necesario para la ejecución del programa para la consolidación de la medicina personalizada de precisión del sistema nacional de Salud en la Comunitat Valenciana. [ted:472093-2024](https://ted.europa.eu/en/notice/-/detail/472093-2024)
- **Saw** 2024-04-23: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, Maintenance/service notice naming MRI: Servicio de ampliación de versión de software y mantenimiento integral/preventivo de las instalaciones de radiodiagnóstico del Hospital de MAZ M.C.S.S Nº 11 en Zaragoza || Servicio de mto de instalaciones de radiodiagnóst (238843-2024). [source](https://ted.europa.eu/en/notice/-/detail/238843-2024)  
  **Predicted** If a buyer publishes a maintenance or service notice naming a device class, expect a supply competition from the same buyer for the same device class within 730 days. Window closes 2026-04-23.  
  **Happened** 2025-04-16, 358 days later: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, Suministro de equipos de protección individual EPIs y otros productos de protección radiológica, protección sanitaria y protección frente a virus para uso de MAZ M.C.S.S. nº 11. [ted:247076-2025](https://ted.europa.eu/en/notice/-/detail/247076-2025)
- **Saw** 2024-06-20: 7 Szpital Marynarki Wojennej z Przychodnią Samodzielny Publiczny Zakład Opieki Zdrowotnej im. kontradm. prof. Wiesława Łasińskiego, Maintenance/service notice naming CT: Usługa serwisowa tomografu komputerowego ze stacją opisową oraz aparatów RTG ze skanerami || Usługa serwisowa tomografu komputerowego ze stacją opisową oraz aparatów RTG ze skanerami w II pakietach || Pakiet 1 | Pakiet 2 (365237-2024). [source](https://ted.europa.eu/en/notice/-/detail/365237-2024)  
  **Predicted** If a buyer publishes a maintenance or service notice naming a device class, expect a supply competition from the same buyer for the same device class within 730 days. Window closes 2026-06-20.  
  **Happened** 2024-08-09, 50 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Kompleksowa dostawa Tomografu Komputerowego i aparatu RTG wraz z adaptacją pomieszczeń. [ted:480831-2024](https://ted.europa.eu/en/notice/-/detail/480831-2024)
- **Saw** 2024-06-28: SPITALUL UNIVERSITAR DE URGENTA ELIAS, Maintenance/service notice naming LINAC: Servicii de intreținere, reparații și verificări pentru Acceleratorul liniar medical ELEKTA Synergy Platform cu componentele și sistemele conexe || Achizitie de servicii de intreținere, reparații și verificări pentru Ac (384374-2024). [source](https://ted.europa.eu/en/notice/-/detail/384374-2024)  
  **Predicted** If a buyer publishes a maintenance or service notice naming a device class, expect a supply competition from the same buyer for the same device class within 730 days. Window closes 2026-06-28.  
  **Happened** 2025-12-11, 531 days later: SPITALUL UNIVERSITAR DE URGENTA ELIAS, CONSUMABILE MEDICALE. [ted:823995-2025](https://ted.europa.eu/en/notice/-/detail/823995-2025)
- **Saw** 2024-11-07: ONKOLOŠKI INŠTITUT LJUBLJANA, Maintenance/service notice naming CT: Pogarancijsko vzdrževanje in servisiranje CT aparata Big Bore RT Premium || Pogarancijsko vzdrževanje in servisiranje CT aparata Big Bore RT Premium || Pogarancijsko vzdrževanje in servisiranje CT aparata Big Bore RT Premi (680184-2024). [source](https://ted.europa.eu/en/notice/-/detail/680184-2024)  
  **Predicted** If a buyer publishes a maintenance or service notice naming a device class, expect a supply competition from the same buyer for the same device class within 730 days. Window closes 2026-11-07.  
  **Happened** 2024-11-20, 13 days later: ONKOLOŠKI INŠTITUT LJUBLJANA, Nakup CT aparata s pripadajočo opremo, ureditvijo prostora ter vzdrževanjem. [ted:708226-2024](https://ted.europa.eu/en/notice/-/detail/708226-2024)

Signals with no tender (false alarms): 2023-08-24 sihtasutus Tartu Ülikooli Kliinikum (511198-2023); 2024-04-25 Innovhub Stazioni Sperimentali per l'industria S.r.l. (246533-2024); 2024-08-06 СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ ПО ОНКОЛОГИЯ"СВЕТИ МИНА" ЕООД (472704-2024).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/maintenance-end.md, Measured numbers", "n_signals": 2777, "hit_rate": 0.33, "median_lead_days": null, "baseline": null, "verdict": "DEAD", "text": "929 of 2,777 signals had a later same-class tender by the same buyer, but hand-checked nearly all are the same procedure re-published, multi-device frameworks or unrelated devices; strict same-model test: 5 hits, none a true maintenance-then-replacement pair. Original rule 'not supported' (the family verdict PARTIAL rests on install-year clocks, which are not events here)."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
