# PARTIAL: Austria: environmental impact procedure of a public body or public company, step "display", then a works call from the same body naming the project

**Idea.** Motorways, railway lines, power lines, hydro plants and city development zones of Austrian public bodies need an environmental impact permit. The federal environment agency lists every procedure with the applicant and dated steps. The works tender of the same body for the same project should follow.
**Rule.** If the environmental impact procedure of an Austrian public body or public company reaches the step "display", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Datenbank (Umweltbundesamt), approval procedures

**Verdict: PARTIAL.** fails: enough signals (14 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.59 (95% interval 0.59 to 4.26) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 15.00 (95% interval 0.94 to 239.82) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-10-02: before 60% (6 of 10), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 31 in the file, 14 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 7 of 14 (95% interval 27% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 46%; n=13) |
| Baseline 2: matched organisations without the signal | 0% (37 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.59 (95% interval 0.59 to 4.26) |
| Lift over matched organisations | 15.00 (95% interval 0.94 to 239.82) |
| Lead time (signal to tender) | median 206.0 days; middle half 185.0 to 370.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 2579; caught 18 (0.7%); missed 2561 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 19 | 26% (5) | 0.2% (6 of 2579) | 1.49 |
| balanced | 730 | 14 | 50% (7) | 0.7% (18 of 2579) | 1.59 |
| wide | 1095 | 11 | 64% (7) | 1.0% (25 of 2579) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 14 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 27% to 73% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.59 (95% interval 0.59 to 4.26) over a baseline of 28%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 15.00 (95% interval 0.94 to 239.82) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 206.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-02: before 60% (6 of 10), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-02: before 60% (6 of 10), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-19: ÖBB-Infrastruktur AG, First public notice (Kundmachung) in the procedure: Streckenausbau Nordbahn, Strecke 11401, Wien Praterstern - Staatsgrenze nächst Bernhardsthal Fbf. - (Breclav), Abschnitt Süd, Süssenbrunn-Angern; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 476 (UVP-476). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=476)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "display", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2023-01-19.  
  **Happened** 2021-08-13, 206 days later: ÖBB-Infrastruktur AG, PEJ307: Wien Süßenbrunn (e) - Gänserndorf (e); Streckenausbau, Bau; B18076: SU1 - Unterbau - Betonbau Bf. Wien - Süßenbrunn. [ted:414510-2021](https://ted.europa.eu/en/notice/-/detail/414510-2021)
- **Saw** 2021-02-15: ÖBB-Infrastruktur AG, First public notice (Kundmachung) in the procedure: Zweigleisiger Ausbau der Pottendorfer Linie Abschnitt Wien Meidling - Abzweigung Altmannsdorf (ÖBB Strecken, 10601, 10615, 10616); applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 479 (UVP-479). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=479)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "display", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2023-02-15.  
  **Happened** 2021-08-06, 172 days later: ÖBB-Infrastruktur AG, Zweigleisiger Ausbau der Pottendorfer Linie, Wien Meidling - Abzw. Altmannsdorf; B17266_PODOMEI-Hauptbaumaßnahmen. [ted:402950-2021](https://ted.europa.eu/en/notice/-/detail/402950-2021)
- **Saw** 2022-03-02: TIWAG-Tiroler Wasserkraft AG und weitere Auftraggeber gemäß Ausschreibungsunterlagen, First public notice (Kundmachung) in the procedure: Kraftwerk Innstufe Imst-Haiming; applicant TIWAG; type Wasserwirtschaft; UVP database record 446 (UVP-446). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=446)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "display", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2024-03-01.  
  **Happened** 2022-11-28, 271 days later: TIWAG-Tiroler Wasserkraft AG, IH-Innstufe Imst-Haiming: Baumeisterarbeiten Hauptbaulos. [ted:660655-2022](https://ted.europa.eu/en/notice/-/detail/660655-2022)
- **Saw** 2023-08-28: ÖBB-Infrastruktur AG, First public notice (Kundmachung) in the procedure: HL-Strecke Linz Hbf. – Selzthal Ausbau der Pyhrnbahn Abschnitt Hinterstoder – Pießling Vorderstoder km 67,418 bis km 76,530; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 565 (UVP-565). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=565)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "display", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2025-08-27.  
  **Happened** 2024-12-10, 470 days later: ÖBB-Infrastruktur AG, (ProVia-ID 126729) Hinterstoder - Pießling-Vorderstoder; 2-gleisiger Ausbau, Bau; Hinterstoder - Pießling-Vorderstoder, Abschnitt Süd, GU Leistungen. [ted:753594-2024](https://ted.europa.eu/en/notice/-/detail/753594-2024)
- **Saw** 2024-11-07: ÖBB-Infrastruktur AG, First public notice (Kundmachung) in the procedure: Wien Meidling – Mödling, 4-gleisiger Ausbau an den ÖBB-Strecken (gem Konsens) Wien Hbf - Spielfeld - Strass Staatsgrenze - (Sentilj) km 3,010 - km 16,79; applicant OEBB-Infrastruktur; type §23b Hochleistungsstrecken; UVP database record 520 (UVP-520). [source](https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=520)  
  **Predicted** If the environmental impact procedure of an Austrian public body or public company reaches the step "display", expect a works call from the same body naming two words of the project (place, road or line number, project name) within 730 days. Window closes 2026-11-07.  
  **Happened** 2025-04-28, 172 days later: ÖBB-Infrastruktur AG, (ProVia-ID 135378) Wien Meidling - Mödling; 4-gleisiger Ausbau, vorgezogene Baumaßnahmen; Errichtung einer Infobox (Baumeisterarbeiten inkl. gebäudetechnischer Ausrüstung). [ted:270272-2025](https://ted.europa.eu/en/notice/-/detail/270272-2025)

Signals with no tender (false alarms): 2024-08-05 Energienetze Steiermark GmbH (UVP-623); 2023-11-02 Amt der Oberösterreichischen Landesregierung (UVP-552); 2023-05-03 ÖBB-Infrastruktur AG (UVP-519).
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:826447-2026](https://ted.europa.eu/en/notice/-/detail/826447-2026) 2026-11-27; [ted:823508-2026](https://ted.europa.eu/en/notice/-/detail/823508-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
