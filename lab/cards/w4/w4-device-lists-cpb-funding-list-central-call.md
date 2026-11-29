# PARTIAL: Recovery-plan annex or national list names a device type -> the central purchasing body's call for that device type

**Idea.** When a national funding plan names a device type and how many will be bought (340 CT scanners, 23 linear accelerators, 5 air ambulance helicopters), a central body often buys them for all hospitals in one framework or joint purchase. The plan is public months or years before that call.
**Rule.** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Annexes of the Commission proposals for Council implementing decisions approving the national recovery and resilience plans (2021-2022), read for all 27 member states; plus the two Portuguese heavy-equipment notices (annex II) of the recovery plan

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.56 (95% interval 0.82 to 2.98) over a baseline of 21%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-01-01: before 45% (15 of 33), after 11% (2 of 19))

| | |
|---|---|
| Signals | 52 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 17 of 52 (95% interval 22% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 33%; n=52) |
| Baseline 2: matched organisations without the signal | 2.7% (45 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.56 (95% interval 0.82 to 2.98) |
| Lift over matched organisations | 9.21 (95% interval 2.17 to 39.18) |
| Lead time (signal to tender) | median 167.0 days; middle half 146.0 to 307.0; 100% at least 30 days ahead (n=17) |
| Real tenders in scope | 1028; caught 17 (1.7%); missed 1011 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the central call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 52 | 23% (12) | 1.2% (12 of 1028) | 2.02 |
| balanced | 365 | 52 | 33% (17) | 1.7% (17 of 1028) | 1.56 |
| wide | 540 | 52 | 42% (22) | 1.9% (20 of 1028) | 1.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 22% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.56 (95% interval 0.82 to 2.98) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.21 (95% interval 2.17 to 39.18) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-01-01: before 45% (15 of 33), after 11% (2 of 19)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 6. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 45% (15 of 33), after 11% (2 of 19). Does not hold.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 4 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-16: Instituto Nacional de Gestión Sanitaria (INGESA), PRTR C18.I1 (Plan INVEAT): hemodynamic rooms (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/4f067743-ceb8-11eb-ac72-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days. Window closes 2022-06-16.  
  **Happened** 2021-11-09, 146 days later: Dirección del Instituto Nacional de Gestión Sanitaria (INGESA), Suministro, respetuoso con el medio ambiente, de equipos de cardiología intervencionista (Hemodinámica) para varias comunidades autónomas y organismos de la Administración General del Estado.. [ted:570517-2021](https://ted.europa.eu/en/notice/-/detail/570517-2021)
- **Saw** 2021-06-16: Instituto Nacional de Gestión Sanitaria (INGESA), PRTR C18.I1 (Plan INVEAT): linear accelerators (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/4f067743-ceb8-11eb-ac72-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days. Window closes 2022-06-16.  
  **Happened** 2021-10-22, 128 days later: Dirección del Instituto Nacional de Gestión Sanitaria (INGESA), Suministro, respetuoso con el medio ambiente, de equipos de aceleradores lineales para varias comunidades autónomas y organismos de la Administración del Estado. [ted:535640-2021](https://ted.europa.eu/en/notice/-/detail/535640-2021)
- **Saw** 2021-06-22: Consip S.p.A., PNRR M6C2 1.1.2: 928 ultrasound scanners (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/a811c054-d372-11eb-895a-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days. Window closes 2022-06-22.  
  **Happened** 2021-12-06, 167 days later: Consip S.p.A. a socio unico, Gara a procedura aperta per l'affidamento di AQ avente ad oggetto la fornitura di ecotomografi fissi, servizi connessi, dispositivi e servizi opzionali per le PP.AA- Ed. 2 - ID 2349. [ted:621161-2021](https://ted.europa.eu/en/notice/-/detail/621161-2021)
- **Saw** 2021-06-22: Consip S.p.A., PNRR M6C2 1.1.2: 34 PET/CT scanners (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/a811c054-d372-11eb-895a-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days. Window closes 2022-06-22.  
  **Happened** 2022-04-25, 307 days later: Consip S.p.A. a socio unico, Gara per l’affidamento di un AQ avente ad oggetto la fornitura di tomografi PET/CT, servizi connessi, dispositivi e servizi opzionali per le PA, ED 1 - ID 2487. [ted:214638-2022](https://ted.europa.eu/en/notice/-/detail/214638-2022)
- **Saw** 2021-06-22: Consip S.p.A., PNRR M6C2 1.1.2: 81 linear accelerators (named in the annex of the Commission proposal approving the recovery plan). [source](http://publications.europa.eu/resource/cellar/a811c054-d372-11eb-895a-01aa75ed71a1.0001.03/DOC_3)  
  **Predicted** If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days. Window closes 2022-06-22.  
  **Happened** 2022-06-10, 353 days later: Consip S.p.A. a socio unico, Gara a procedura aperta per l’affidamento di un Accordo Quadro avente ad oggetto la fornitura di acceleratori lineari sistemi per radioterapia, servizi connessi, dispositivi - ID 2488. [ted:310370-2022](https://ted.europa.eu/en/notice/-/detail/310370-2022)

Signals with no tender (false alarms): 2021-06-22 Consip S.p.A.; 2022-04-07 Министерство на здравеопазването; 2024-07-15 SPMS - Serviços Partilhados do Ministério da Saúde, E. P. E..
Tenders with no signal (misses): [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27; [ted:825403-2026](https://ted.europa.eu/en/notice/-/detail/825403-2026) 2026-11-27; [ted:825895-2026](https://ted.europa.eu/en/notice/-/detail/825895-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
