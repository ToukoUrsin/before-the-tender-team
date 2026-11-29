# PARTIAL: Austria: environmental impact procedure of a public body or public company, step "application", then a works call from the same body naming the project

**Idea.** Motorways, railway lines, power lines, hydro plants and city development zones of Austrian public bodies need an environmental impact permit. The federal environment agency lists every procedure with the applicant and dated steps. The works tender of the same body for the same project should follow.
**Rule.** If the environmental impact procedure of an Austrian public body or public company reaches the step "application", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Datenbank (Umweltbundesamt), approval procedures

**Verdict: PARTIAL.** fails: hit rate (18%, 95% interval 9.2% to 33% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.40 (95% interval 0.42 to 4.64) over a baseline of 11%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 15.00 (95% interval 0.89 to 253.71) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 72 in the file, 38 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 7 of 38 (95% interval 9.2% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 16%; n=32) |
| Baseline 2: matched organisations without the signal | 0% (62 control organisations) |
| Same organisations, same length of time just before the signal | 8.7% |
| Lift over random days | 1.40 (95% interval 0.42 to 4.64) |
| Lift over matched organisations | 15.00 (95% interval 0.89 to 253.71) |
| Lead time (signal to tender) | median 352.0 days; middle half 73.0 to 484.5; 86% at least 30 days ahead (n=7) |
| Real tenders in scope | 2661; caught 23 (0.9%); missed 2638 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 50 | 8.0% (4) | 0.4% (11 of 2661) | 0.94 |
| balanced | 730 | 38 | 18% (7) | 0.9% (23 of 2661) | 1.40 |
| wide | 1095 | 22 | 27% (6) | 1.2% (33 of 2661) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 38 scoreable signals (need 30)
- FAIL **hit rate**: 18%, 95% interval 9.2% to 33% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 0.42 to 4.64) over a baseline of 11%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 15.00 (95% interval 0.89 to 253.71) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 72 of 72 dates are estimates; scored 151 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 352.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-02: before 19% (5 of 26), after 17% (2 of 12)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (14%). Signals dated by an archive copy or an estimate: 72. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-02: before 19% (5 of 26), after 17% (2 of 12). Holds.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-27: ÖBB-Infrastruktur AG, Application for the environmental impact permit (UVE / Genehmigungsantrag) filed: Streckenausbau der Nordbahn, Strecke 114.01 Wien Praterstern - Staatsgrenze nächst Bernhardsthal; Abschnitt Nord (Gänserndorf - Staatsgrenze); km 32,954 bis km 77,993; applicant OEBB-Infrastruktur; type §23b Hochleistu (UVP-611). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=611)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "application", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2024-09-26.  
  **Happened** 2022-09-30, 3 days later: ÖBB-Infrastruktur AG, PEJ307: Wien Süßenbrunn (e) - Gänserndorf (e); Streckenausbau, Bau; B18787 - SG2 - Stahl-Glasbau Haltestelle Helmahof. [ted:536142-2022](https://ted.europa.eu/en/notice/-/detail/536142-2022)
- **Saw** 2023-05-21: Salzburger Regionalstadtbahn Projektgesellschaft mbH, Application for the environmental impact permit (UVE / Genehmigungsantrag) filed: Verlängerung Salzburger Lokalbahn Salzburg Lokalbahnhof bis Mirabellplatz; applicant Salzburger Regionalstadtbahn Projektgesellschaft mbH; type Infrastrukturprojekte; UVP database record 582 (UVP-582). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=582)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "application", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2025-05-20.  
  **Happened** 2024-07-08, 414 days later: Salzburger Regionalstadtbahn Projektgesellschaft mbH, Bauvorhaben SALB-MIRA  - Kooperative Bau- und Projektabwicklung. [ted:405787-2024](https://ted.europa.eu/en/notice/-/detail/405787-2024)
- **Saw** 2023-07-31: ÖBB-Infrastruktur AG, Application for the environmental impact permit (UVE / Genehmigungsantrag) filed: Wiener Neustadt Hbf. Nordkopf. Errichtung 4-gleisige Einfahrt - ÖBB-Strecke 10501 (Südbahn) von km 46,5 – km 48,4; ÖBB-Strecke 10601 (Pottendorfer Linie) von km 48,4 – km 51,3; applicant OEBB-Infrastruktur; type §23b H (UVP-523). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=523)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "application", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2025-07-30.  
  **Happened** 2025-02-05, 555 days later: ÖBB-Infrastruktur AG, (ProVia-ID 126893) AMU212 – Südbahn; Nahverkehr, Bahnsteigverlängerungen, Bau; Wiener Neustadt Nordkopf, Kampfmittelerkundung und Vorarbeiten (Baugrubensicherung). [ted:78898-2025](https://ted.europa.eu/en/notice/-/detail/78898-2025)
- **Saw** 2024-05-11: ÖBB-Infrastruktur AG, Application for the environmental impact permit (UVE / Genehmigungsantrag) filed: Wien Meidling – Mödling, 4-gleisiger Ausbau an den ÖBB-Strecken (gem Konsens) Wien Hbf - Spielfeld - Strass Staatsgrenze - (Sentilj) km 3,010 - km 16,79; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; U (UVP-520). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=520)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "application", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2026-05-11.  
  **Happened** 2025-04-28, 352 days later: ÖBB-Infrastruktur AG, (ProVia-ID 135378) Wien Meidling - Mödling; 4-gleisiger Ausbau, vorgezogene Baumaßnahmen; Errichtung einer Infobox (Baumeisterarbeiten inkl. gebäudetechnischer Ausrüstung). [ted:270272-2025](https://ted.europa.eu/en/notice/-/detail/270272-2025)
- **Saw** 2024-11-08: ÖBB-Infrastruktur AG, Application for the environmental impact permit (UVE / Genehmigungsantrag) filed: Flughafen Wien – Ostbahn, Errichtung Verbindungsstrecke (Flughafenspange); Verbindungsstrecke Flughafen Wien - Bruck an der Leitha („Flughafenspange“) (ÖBB-Strecke Nr. 0342 - Bf. Flughafen Wien - Bf. ; applicant OEBB-I (UVP-540). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=540)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "application", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2026-11-08.  
  **Happened** 2024-12-19, 41 days later: ÖBB-Infrastruktur AG, (ProVia-ID 128668) Verbindung Ostbahn - Flughafenschnellbahn (Klederinger Schleifen); KLE: Niveaufreimachung Verbindung Ostbahn - Flughafenschnellbahn, Baumeisterarbeiten. [ted:778300-2024](https://ted.europa.eu/en/notice/-/detail/778300-2024)

Signals with no tender (false alarms): 2024-05-21 WIEN ENERGIE GmbH (UVP-630); 2024-05-20 ÖBB-Infrastruktur AG (UVP-591); 2022-12-06 Stadtentwicklungsfonds Korneuburg (UVP-551).
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:826447-2026](https://ted.europa.eu/en/notice/-/detail/826447-2026) 2026-11-27; [ted:823508-2026](https://ted.europa.eu/en/notice/-/detail/823508-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
