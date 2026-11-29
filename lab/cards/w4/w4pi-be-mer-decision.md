# PARTIAL: Flanders: environmental impact dossier of a public body, step "decision", then a works call from the same body naming the project

**Idea.** Roads, waterways, sewers, railway works and water plants of Flemish public bodies need a project environmental impact report or an exemption from it. The Flemish environment department lists every dossier with the initiator and dated documents. The works tender of the same body for the same project should follow.
**Rule.** If an environmental impact dossier of a Flemish public body reaches the step "decision" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** MER-register (Departement Omgeving, Flanders): project EIA and exemption dossiers

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 5.1% to 22% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.63 (95% interval 0.25 to 1.56) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 13.00 (95% interval 0.75 to 225.31) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 130 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 6 of 55 (95% interval 5.1% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 11%; n=55) |
| Baseline 2: matched organisations without the signal | 0% (97 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 0.63 (95% interval 0.25 to 1.56) |
| Lift over matched organisations | 13.00 (95% interval 0.75 to 225.31) |
| Lead time (signal to tender) | median 277.5 days; middle half 216.2 to 494.8; 83% at least 30 days ahead (n=6) |
| Real tenders in scope | 2167; caught 41 (1.9%); missed 2126 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 104 | 6.7% (7) | 0.8% (18 of 2167) | 1.19 |
| balanced | 730 | 55 | 11% (6) | 1.9% (41 of 2167) | 0.63 |
| wide | 1095 | 17 | 18% (3) | 2.2% (47 of 2167) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 5.1% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.63 (95% interval 0.25 to 1.56) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 13.00 (95% interval 0.75 to 225.31) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 130 of 130 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 277.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-26: before 7.9% (3 of 38), after 18% (3 of 17)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 130. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-26: before 7.9% (3 of 38), after 18% (3 of 17). Holds.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (29 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-08: De Vlaamse Waterweg nv, Decision document of the Flemish environment department (exemption granted or refused, or project EIA approved or rejected) entered in the register: Seine-Schelde: Leie Doortocht Menen; initiator De Vlaamse Waterweg; dossier type PROJECT_MER; MER register dossier PR3203 (MER-PR3203). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3203)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "decision" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2025-09-07.  
  **Happened** 2024-05-24, 259 days later: De Vlaamse Waterweg nv, SEINE-SCHELDE. RAAMOVEREENKOMST STUDIE EN RUP-PLAN-PROJECT – MER KALIBRATIE LEIE PAND 160: HARELBEKE – MENEN.. [ted:306445-2024](https://ted.europa.eu/en/notice/-/detail/306445-2024)
- **Saw** 2024-02-27: De Werkvennootschap NV van publiek recht, Decision document of the Flemish environment department (exemption granted or refused, or project EIA approved or rejected) entered in the register: Complex R0 x A201; initiator De Werkvennootschap; dossier type PROJECT_MER; MER register dossier PR3434 (MER-PR3434). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3434)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "decision" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2026-02-26.  
  **Happened** 2024-09-16, 202 days later: De Werkvennootschap NV van publiek recht, DBFM “R0 Nord Zone Zaventem”. [ted:553907-2024](https://ted.europa.eu/en/notice/-/detail/553907-2024)
- **Saw** 2024-05-01: Aquafin NV, Decision document of the Flemish environment department (exemption granted or refused, or project EIA approved or rejected) entered in the register: Bemaling i.k.v. rioleringswerken Slagmolenstraat en  Steenweg op Zevendonk; initiator Aquafin; dossier type VERZOEK_TOT_ONTHEFFING; MER register dossie (MER-PR2839). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR2839)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "decision" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2026-05-01.  
  **Happened** 2025-02-21, 296 days later: Aquafin NV, TUR3032 - Turnhout, lagmolenstraat en deel Steenweg op Zevendonk Oud-Turnhout – deel Steenweg op Sevendonk. [ted:116762-2025](https://ted.europa.eu/en/notice/-/detail/116762-2025)
- **Saw** 2024-10-16: Aquafin NV, Decision document of the Flemish environment department (exemption granted or refused, or project EIA approved or rejected) entered in the register: Verbindingsriolering Meerhoutsebaan-Olmsebaan; initiator Aquafin; dossier type VERZOEK_TOT_ONTHEFFING; MER register dossier PR2877 (MER-PR2877). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR2877)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "decision" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2026-10-16.  
  **Happened** 2026-04-30, 561 days later: Aquafin NV, Project 23.035/1 - Balen, aanleg verbindingsriolering Kromstraat & Broekstraat. [ted:297270-2026](https://ted.europa.eu/en/notice/-/detail/297270-2026)
- **Saw** 2024-11-01: De Werkvennootschap NV van publiek recht, Decision document of the Flemish environment department (exemption granted or refused, or project EIA approved or rejected) entered in the register: Herinrichting R0 noord ; initiator De Werkvennootschap; dossier type PROJECT_MER; MER register dossier PR3557 (MER-PR3557). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3557)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "decision" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2026-11-01.  
  **Happened** 2024-11-15, 14 days later: De Werkvennootschap NV van publiek recht, DBFM “R0 North Zone Zaventem”. [ted:698489-2024](https://ted.europa.eu/en/notice/-/detail/698489-2024)

Signals with no tender (false alarms): 2024-11-21 Mobiliteit en Openbare Werken, Agentschap Wegen en Verkeer, Afdeling West-Vlaanderen (MER-PR2913); 2024-10-07 Vlaamse Maatschappij voor Watervoorziening cvba (De Watergroep) (MER-PR2858); 2023-11-17 Agentschap voor Natuur en Bos (MER-PR2812).
Tenders with no signal (misses): [ted:825658-2026](https://ted.europa.eu/en/notice/-/detail/825658-2026) 2026-11-27; [ted:827613-2026](https://ted.europa.eu/en/notice/-/detail/827613-2026) 2026-11-27; [ted:828067-2026](https://ted.europa.eu/en/notice/-/detail/828067-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
