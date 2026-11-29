# PARTIAL: Recovery-plan annex or national list names a device type -> the central purchasing body's call for that device type (three-year window)

**Idea.** When a national funding plan names a device type and how many will be bought (340 CT scanners, 23 linear accelerators, 5 air ambulance helicopters), a central body often buys them for all hospitals in one framework or joint purchase. The plan is public months or years before that call.
**Rule.** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Annexes of the Commission proposals for Council implementing decisions approving the national recovery and resilience plans (2021-2022), read for all 27 member states; plus the two Portuguese heavy-equipment notices (annex II) of the recovery plan

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 52 in the file, 38 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 84%: 32 of 38 (95% interval 70% to 93%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 12% (45 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 6.37 (95% interval 2.80 to 14.49) |
| Lead time (signal to tender) | median 409.0 days; middle half 169.2 to 746.0; 100% at least 30 days ahead (n=32) |
| Real tenders in scope | 1028; caught 46 (4.5%); missed 982 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the central call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 44 | 55% (24) | 2.1% (22 of 1028) | 1.35 |
| balanced | 1095 | 38 | 84% (32) | 4.5% (46 of 1028) | n/a |
| wide | 1460 | 38 | 87% (33) | 5.8% (60 of 1028) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 38 scoreable signals (need 30)
- PASS **hit rate**: 84%, 95% interval 70% to 93% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 6.37 (95% interval 2.80 to 14.49) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 409.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-07-08: before 96% (27 of 28), after 50% (5 of 10)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 6. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-07-08: before 96% (27 of 28), after 50% (5 of 10). Holds.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 4 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-16: Instituto Nacional de Gestión Sanitaria (INGESA), PRTR C18.I1 (Plan INVEAT): neuroradiological angiography (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/4f067743-ceb8-11eb-ac72-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days. Window closes 2024-06-15.  
  **Happened** 2021-11-08, 145 days later: Dirección del Instituto Nacional de Gestión Sanitaria (INGESA), Suministro, respetuoso con el medio ambiente, de equipos de radiología vascular intervencionista y neurovascular intervencionista para varias comunidades autónomas y organismos de la Administración General del Estado. [ted:567774-2021](https://ted.europa.eu/en/notice/-/detail/567774-2021)
- **Saw** 2021-06-22: Consip S.p.A., PNRR M6C2 1.1.2: 53 gamma camera/CT systems (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/a811c054-d372-11eb-895a-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days. Window closes 2024-06-21.  
  **Happened** 2022-06-10, 353 days later: Consip S.p.A. a socio unico, Gara a procedura aperta per l’affidamento di un AQ avente ad oggetto la fornitura di Gamma Camere e Sistemi Gamma Camera/CT, servizi connessi, dispositivi e servizi opzionali per le PA ed.1 ID 2486. [ted:310818-2022](https://ted.europa.eu/en/notice/-/detail/310818-2022)
- **Saw** 2021-06-22: Consip S.p.A., PNRR M6C2 1.1.2: 928 ultrasound scanners (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/a811c054-d372-11eb-895a-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days. Window closes 2024-06-21.  
  **Happened** 2021-12-06, 167 days later: Consip S.p.A. a socio unico, Gara a procedura aperta per l'affidamento di AQ avente ad oggetto la fornitura di ecotomografi fissi, servizi connessi, dispositivi e servizi opzionali per le PP.AA- Ed. 2 - ID 2349. [ted:621161-2021](https://ted.europa.eu/en/notice/-/detail/621161-2021)
- **Saw** 2021-07-08: Ministarstvo zdravstva, NPOO C5.1 R1-I1: 4 mobile pharmacies (caravans) and 4 pharmacy boats (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/2158be29-dfe9-11eb-895a-01aa75ed71a1.0002.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days. Window closes 2024-07-07.  
  **Happened** 2023-07-24, 746 days later: MINISTARSTVO ZDRAVSTVA, Nabava vozila mobilnog auto kampera ljekarna s medicinskom opremom, uredskom opremom i softverom (Projekt C5.1. R1-I1 Uvođenje usluge mobilne ljekarne u primarnu zdravstvenu zaštitu). [ted:449167-2023](https://ted.europa.eu/en/notice/-/detail/449167-2023)
- **Saw** 2022-04-07: Министерство на здравеопазването, NPVU C12.I2: equipment for centres of interventional diagnosis and endovascular treatment (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/135367ac-b64e-11ec-b6f4-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days. Window closes 2025-04-06.  
  **Happened** 2024-08-09, 855 days later: МИНИСТЕРСТВО НА ЗДРАВЕОПАЗВАНЕТО, „Закупуване на медицинска апаратура, медицинско оборудване и специализиран диагностичен софтуер за създаване на центрове за интервенционална диагностика и ендоваскуларно лечение“.. [ted:481389-2024](https://ted.europa.eu/en/notice/-/detail/481389-2024)

Signals with no tender (false alarms): 2022-04-07 Министерство на здравеопазването; 2021-09-27 Oficiul Național pentru Achiziții Centralizate; 2021-06-21 Ministerstvo zdravotníctva Slovenskej republiky.
Tenders with no signal (misses): [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27; [ted:825403-2026](https://ted.europa.eu/en/notice/-/detail/825403-2026) 2026-11-27; [ted:825895-2026](https://ted.europa.eu/en/notice/-/detail/825895-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
