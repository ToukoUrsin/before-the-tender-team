# DEAD: Flanders: environmental impact dossier of a public body, step "display", then a works call from the same body naming the project

**Idea.** Roads, waterways, sewers, railway works and water plants of Flemish public bodies need a project environmental impact report or an exemption from it. The Flemish environment department lists every dossier with the initiator and dated documents. The works tender of the same body for the same project should follow.
**Rule.** If an environmental impact dossier of a Flemish public body reaches the step "display" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** MER-register (Departement Omgeving, Flanders): project EIA and exemption dossiers

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.65, interval 0.32 to 1.30, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 248 in the file, 133 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 14 of 133 (95% interval 6.4% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 9.4%; n=117) |
| Baseline 2: matched organisations without the signal | 0% (111 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 0.65 (95% interval 0.32 to 1.30) |
| Lift over matched organisations | 29.00 (95% interval 1.75 to 481.23) |
| Lead time (signal to tender) | median 590.5 days; middle half 166.8 to 641.2; 93% at least 30 days ahead (n=14) |
| Real tenders in scope | 2406; caught 43 (1.8%); missed 2363 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 174 | 4.6% (8) | 0.7% (17 of 2406) | 0.68 |
| balanced | 730 | 133 | 11% (14) | 1.8% (43 of 2406) | 0.65 |
| wide | 1095 | 89 | 17% (15) | 2.2% (54 of 2406) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 133 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 6.4% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.65 (95% interval 0.32 to 1.30) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.00 (95% interval 1.75 to 481.23) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 248 of 248 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 590.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-27: before 13% (12 of 93), after 5.0% (2 of 40)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 248. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-27: before 13% (12 of 93), after 5.0% (2 of 40). Does not hold.

## Organisations
- 42 organisations in the signals, 42 found as buyers in the corpus (42 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-20: De Vlaamse Waterweg nv, First public document of the dossier (notification "Aanmelding" of a project EIA, or request for exemption "Ontheffingsaanvraag") entered in the register: Kalibratie en oeverwerken Leie Pand 150 : Sint-Baafs-Vijve - Harelbeke; initiator De Vlaamse Waterweg; dossier type PROJECT_MER; MER register dos (MER-PR3345). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3345)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "display" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2023-01-20.  
  **Happened** 2021-06-04, 135 days later: De Vlaamse Waterweg nv, Seine-Schelde. Bouw van een nieuwe fietsbrug over de Leie te Waregem - Wielsbeke. [ted:278502-2021](https://ted.europa.eu/en/notice/-/detail/278502-2021)
- **Saw** 2021-02-09: Agentschap voor Natuur en Bos, First public document of the dossier (notification "Aanmelding" of a project EIA, or request for exemption "Ontheffingsaanvraag") entered in the register: Sigmaplan Mondingsgebied Grote Nete; initiator Agentschap voor Natuur en Bos; dossier type PROJECT_MER; MER register dossier PR3352 (MER-PR3352). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3352)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "display" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2023-02-09.  
  **Happened** 2022-11-22, 651 days later: Agentschap voor Natuur en Bos - Provinciale Dienst Oost-Vlaanderen, BLUE DEAL_Natuurtechnische graafwerkzaamheden, grondverzet en rooiwerken langs de Grote en Kleine Nete. [ted:648285-2022](https://ted.europa.eu/en/notice/-/detail/648285-2022)
- **Saw** 2021-05-19: Mobiliteit en Openbare Werken, Agentschap Wegen en Verkeer, Afdeling West-Vlaanderen, First public document of the dossier (notification "Aanmelding" of a project EIA, or request for exemption "Ontheffingsaanvraag") entered in the register: OMBOUW GEWESTWEG N42 TOT PRIMAIRE WEG II TYPE 3 – WEGVAK E40-N46; initiator Agentschap Wegen en Verkeer; dossier type PROJECT_MER; MER register d (MER-PR3380). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3380)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "display" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2023-05-19.  
  **Happened** 2021-07-16, 58 days later: Mobiliteit en Openbare Werken, Agentschap Wegen en Verkeer, Afdeling Vlaams-Brabant, Groen- en netheidsonderhoud op de autosnelwegen in de provincie Vlaams-Brabant: A-wegen Oost (D213, Leuven – D214, Aarschot). [ted:361594-2021](https://ted.europa.eu/en/notice/-/detail/361594-2021)
- **Saw** 2022-01-24: De Werkvennootschap NV van publiek recht, First public document of the dossier (notification "Aanmelding" of a project EIA, or request for exemption "Ontheffingsaanvraag") entered in the register: Complex R0 x A201; initiator De Werkvennootschap; dossier type PROJECT_MER; MER register dossier PR3434 (MER-PR3434). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR3434)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "display" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2024-01-24.  
  **Happened** 2023-10-19, 633 days later: De Werkvennootschap NV van publiek recht, Piste cyclable le long du ring de Bruxelles (R0) à Kraainem, Wezembeek-Oppem et Zaventem. [ted:633111-2023](https://ted.europa.eu/en/notice/-/detail/633111-2023)
- **Saw** 2023-07-26: Aquafin NV, First public document of the dossier (notification "Aanmelding" of a project EIA, or request for exemption "Ontheffingsaanvraag") entered in the register: Bemaling i.k.v. rioleringswerken Slagmolenstraat en  Steenweg op Zevendonk; initiator Aquafin; dossier type VERZOEK_TOT_ONTHEFFING; MER register  (MER-PR2839). [source](https://merregister.omgeving.vlaanderen.be/dossier/PR2839)  
  **Predicted** If an environmental impact dossier of a Flemish public body reaches the step "display" in the MER register, expect a works call from the same body naming two words of the project (place, road number, project name) within 730 days. Window closes 2025-07-25.  
  **Happened** 2025-02-21, 576 days later: Aquafin NV, TUR3032 - Turnhout, lagmolenstraat en deel Steenweg op Zevendonk Oud-Turnhout – deel Steenweg op Sevendonk. [ted:116762-2025](https://ted.europa.eu/en/notice/-/detail/116762-2025)

Signals with no tender (false alarms): 2024-11-27 Lantis (de naam waaronder BAM nv van publiek recht handelt) (MER-PR3708); 2023-11-03 Vlaamse Maatschappij voor Watervoorziening cvba (De Watergroep) (MER-PR3610); 2022-05-30 Infrabel nv (MER-PR3465).
Tenders with no signal (misses): [ted:825658-2026](https://ted.europa.eu/en/notice/-/detail/825658-2026) 2026-11-27; [ted:827613-2026](https://ted.europa.eu/en/notice/-/detail/827613-2026) 2026-11-27; [ted:828067-2026](https://ted.europa.eu/en/notice/-/detail/828067-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
