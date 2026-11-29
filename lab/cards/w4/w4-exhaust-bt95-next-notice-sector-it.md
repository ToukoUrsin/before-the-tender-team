# DEAD: TED next-notice field, sector it

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.14, interval 1.00 to 1.32, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1974 in the file, 1165 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 318 of 1165 (95% interval 25% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 27%; n=1165) |
| Baseline 2: matched organisations without the signal | 7.3% (2447 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.14 (95% interval 1.00 to 1.32) |
| Lift over matched organisations | 3.73 (95% interval 2.98 to 4.67) |
| Lead time (signal to tender) | median 1094.0 days; middle half 681.8 to 1423.5; 99% at least 30 days ahead (n=318) |
| Real tenders in scope | 133342; caught 715 (0.5%); missed 132627 |
| Of those in Viran's dataset | 541 in scope, 17 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1214 | 21% (256) | 0.4% (512 of 133342) | 1.14 |
| balanced | 90 | 1165 | 27% (318) | 0.5% (715 of 133342) | 1.14 |
| wide | 270 | 832 | 41% (341) | 0.8% (1121 of 133342) | 1.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1165 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 25% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 1.00 to 1.32) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.73 (95% interval 2.98 to 4.67) over a baseline of 7.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1094.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-08: before 25% (204 of 815), after 33% (114 of 350)

## Leakage
- Signals with any linked tender: 475. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1974.

## Out of time
- cut 2022-07-08: before 25% (204 of 815), after 33% (114 of 350). Holds.

## Organisations
- 1067 organisations in the signals, 1067 found as buyers in the corpus (771 exact name, 2 by name inside name, 0 by key words, 294 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-10: c.n.r.s. - Délégation Midi-Pyrénées, tma reseda | Estimated timing for further notices: 6 à 12 mois avant la fin de l'exécution du marché objet de la consultation | parsed window 2022-09-10..2023-03-10 (relative) (631770-2021). [source](https://ted.europa.eu/en/notice/-/detail/631770-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-03-09.  
  **Happened** 2022-10-31, 325 days later: c.n.r.s. - Délégation Midi-Pyrénées, tma ged. [ted:602952-2022](https://ted.europa.eu/en/notice/-/detail/602952-2022)
- **Saw** 2021-12-15: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, Подновяване на лицензи за облачна платформа ServiceNow | Estimated timing for further notices: Ноември 2023 г. | parsed window 2023-11-01..2023-11-30 (month) (640056-2021). [source](https://ted.europa.eu/en/notice/-/detail/640056-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-10-27, 681 days later: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, Подновяване на лицензи за облачна платформа ServiceNow. [ted:656683-2023](https://ted.europa.eu/en/notice/-/detail/656683-2023)
- **Saw** 2022-03-07: Vergabe und Beschaffungszentrum Dortmund, Handelspartnerermittlung RV über den Bezug von Adobe Produkten | Estimated timing for further notices: 03/2026 | parsed window 2026-03-01..2026-03-31 (month) (118889-2022). [source](https://ted.europa.eu/en/notice/-/detail/118889-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-04-10, 1495 days later: Vergabe und Beschaffungszentrum Dortmund, Bewerbermanagementsoftware. [ted:245904-2026](https://ted.europa.eu/en/notice/-/detail/245904-2026)
- **Saw** 2022-04-27: RADIO FRANCE, Prestations intellectuelles techniques sur les environnements et produits numériques de Radio France | Estimated timing for further notices: Juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (221270-2022). [source](https://ted.europa.eu/en/notice/-/detail/221270-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-03-19, 1422 days later: RADIO FRANCE, PI techniques environnement et produits numériques. [ted:191934-2026](https://ted.europa.eu/en/notice/-/detail/191934-2026)
- **Saw** 2022-05-03: Servicio Riojano de Salud, Servicios de evolución, operación y soporte del proyecto de historia clínica electrónica (SELENE) y sus integraciones en el Sistema Público de Salud d | Estimated timing for further notices: A la finalización del contrato, estimado 36 meses. | parsed window 2025-02-03..2025-08-03 (relative) (233409-2022). [source](https://ted.europa.eu/en/notice/-/detail/233409-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-02.  
  **Happened** 2025-04-30, 1093 days later: Servicio Riojano de Salud, Contratación de una solución que permita la incorporación de documentos con firma electrónica biométrica a la historia clínica electrónica de Atención Primaria y Atención Hospitalaria del Servicio Riojano de Salud, así como el suministro de 350 dispositivos para la firma biométrica. Contrato incluido en el Plan de Recuperación, Transformación y Resiliencia. Next Generation EU.. [ted:278125-2025](https://ted.europa.eu/en/notice/-/detail/278125-2025)

Signals with no tender (false alarms): 2023-01-30 crcdc Nouvelle-Aquitaine (59027-2023); 2021-06-25 Groupe CCIR Paris Île-de-France (319823-2021); 2022-02-18 grand port fluvio-maritime de L'Axe S (89656-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824628-2026](https://ted.europa.eu/en/notice/-/detail/824628-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
