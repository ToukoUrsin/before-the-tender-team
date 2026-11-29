# PARTIAL: Austria: environmental impact procedure of a public body or public company, step "decision", then a works call from the same body naming the project

**Idea.** Motorways, railway lines, power lines, hydro plants and city development zones of Austrian public bodies need an environmental impact permit. The federal environment agency lists every procedure with the applicant and dated steps. The works tender of the same body for the same project should follow.
**Rule.** If the environmental impact procedure of an Austrian public body or public company reaches the step "decision", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Datenbank (Umweltbundesamt), approval procedures

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.21 (95% interval 0.63 to 2.33) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 62 in the file, 31 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 11 of 31 (95% interval 21% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 46%; n=24) |
| Baseline 2: matched organisations without the signal | 0% (62 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.21 (95% interval 0.63 to 2.33) |
| Lift over matched organisations | 23.00 (95% interval 1.41 to 374.00) |
| Lead time (signal to tender) | median 274.0 days; middle half 168.5 to 499.0; 100% at least 30 days ahead (n=11) |
| Real tenders in scope | 2637; caught 32 (1.2%); missed 2605 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 38 | 18% (7) | 0.6% (17 of 2637) | 1.32 |
| balanced | 730 | 31 | 35% (11) | 1.2% (32 of 2637) | 1.21 |
| wide | 1095 | 19 | 37% (7) | 1.6% (42 of 2637) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 21% to 53% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.21 (95% interval 0.63 to 2.33) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.00 (95% interval 1.41 to 374.00) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 62 of 62 dates are estimates; scored 19 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 274.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-03: before 30% (6 of 20), after 45% (5 of 11)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 62. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-03: before 30% (6 of 20), after 45% (5 of 11). Holds.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-28: ÖBB-Infrastruktur AG, First-instance decision (Genehmigungsbescheid) issued: Hl-Strecke Wien-Salzburg, viergleisiger Ausbau der Westbahn. Abschnitt Marchtrenk-Wels Vbf.-Wels Hbf. km 205.700 - km 212.135; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 501 (UVP-501). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=501)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "decision", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2023-03-28.  
  **Happened** 2021-06-28, 92 days later: ÖBB-Infrastruktur AG, Bauleistungen BL 5.2 Oberbauarbeiten Linz Wels. [ted:324465-2021](https://ted.europa.eu/en/notice/-/detail/324465-2021)
- **Saw** 2021-07-31: ÖBB-Infrastruktur AG, First-instance decision (Genehmigungsbescheid) issued: Eisenbahnachse Brenner; Zulaufstrecke Nord; 4-gleisiger Ausbau Unterinntal 4-gleisiger Ausbau Schaftenau - Knoten Radfeld; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 504 (UVP-504). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=504)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "decision", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2023-07-31.  
  **Happened** 2023-01-20, 538 days later: ÖBB -Infrastruktur AG, Vertiefende Bodenerkundungen Talflur Langkampfen / Angerberg / Talflur Kundl. [ted:41320-2023](https://ted.europa.eu/en/notice/-/detail/41320-2023)
- **Saw** 2021-09-04: ÖBB-Infrastruktur AG, First-instance decision (Genehmigungsbescheid) issued: Zweigleisiger Ausbau der Pottendorfer Linie Abschnitt Wien Meidling - Abzweigung Altmannsdorf (ÖBB Strecken, 10601, 10615, 10616); applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 479 (UVP-479). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=479)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "decision", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2023-09-04.  
  **Happened** 2022-12-09, 461 days later: ÖBB-Infrastruktur AG, Zweigleisiger Ausbau der Pottendorfer Linie, Wien Meidling - Abzw. Altmannsdorf; B18815 - PODOMEI UVP Aufzüge Bau. [ted:686817-2022](https://ted.europa.eu/en/notice/-/detail/686817-2022)
- **Saw** 2021-11-08: ÖBB-Infrastruktur AG, First-instance decision (Genehmigungsbescheid) issued: Streckenausbau Nordbahn, Strecke 11401, Wien Praterstern - Staatsgrenze nächst Bernhardsthal Fbf. - (Breclav), Abschnitt Süd, Süssenbrunn-Angern; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 476 (UVP-476). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=476)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "decision", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2023-11-08.  
  **Happened** 2022-08-09, 274 days later: ÖBB-Infrastruktur AG, PEJ307: Wien Süßenbrunn (e) - Gänserndorf (e); Streckenausbau, Bau; B18589: SH1 - Technikgebäude. [ted:435794-2022](https://ted.europa.eu/en/notice/-/detail/435794-2022)
- **Saw** 2023-06-24: Stadt Wien - Wiener Gesundheitsverbund, First-instance decision (Genehmigungsbescheid) issued: Erweiterung Speicher Wasserfallboden, Erhöhung Talsperre Limberg; applicant VERBUND; type Wasserwirtschaft; UVP database record 548 (UVP-548). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=548)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "decision", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2025-06-23.  
  **Happened** 2023-10-06, 104 days later: VERBUND Hydro Power GmbH, VHP Erhöhung Talsperre Limberg Baumeisterarbeiten. [ted:603102-2023](https://ted.europa.eu/en/notice/-/detail/603102-2023)

Signals with no tender (false alarms): 2024-08-18 KELAG-Kärntner Elektrizitäts-Aktiengesellschaft (UVP-612); 2024-01-08 Autobahnen- und Schnellstraßen-Finanzierungs-Aktiengesellschaft (UVP-544); 2022-02-14 ÖBB-Infrastruktur AG (UVP-522).
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:826447-2026](https://ted.europa.eu/en/notice/-/detail/826447-2026) 2026-11-27; [ted:823508-2026](https://ted.europa.eu/en/notice/-/detail/823508-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
