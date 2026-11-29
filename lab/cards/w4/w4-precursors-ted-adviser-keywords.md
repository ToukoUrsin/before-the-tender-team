# PARTIAL: EU (TED): an adviser or study contract found by key words names a project, then the main tender

**Idea.** When a buyer buys a procurement adviser, a feasibility study, a market analysis, a requirements specification, an owner's assistant, a cost consultant or a legal adviser for a purchase, and the title names the project, the main tender carrying that name follows.
**Rule.** If a buyer's adviser or study contract, found by key words, names a project for the first time, expect a tender that is not itself design or advice from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED service notices whose title holds an adviser or study key word (procurement support, feasibility study, market analysis, requirements, owner's assistant, cost consultant, legal advice on a purchase), local mirror of TED bulk packages

**Verdict: PARTIAL.** fails: signal really ahead of the tender (16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3716 in the file, 1540 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 179 of 1540 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.1% (organisation level; after the signal: 12%; n=1293) |
| Baseline 2: matched organisations without the signal | 0.3% (4825 control organisations) |
| Same organisations, same length of time just before the signal | 2.5% |
| Lift over random days | 2.85 (95% interval 2.11 to 3.86) |
| Lift over matched organisations | 32.64 (95% interval 14.01 to 76.02) |
| Lead time (signal to tender) | median 251.0 days; middle half 112.5 to 433.5; 88% at least 30 days ahead (n=179) |
| Real tenders in scope | 211651; caught 654 (0.3%); missed 210997 |
| Of those in Viran's dataset | 1410 in scope, 2 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 752 | 11% (81) | 0.1% (315 of 211651) | 2.31 |
| balanced | 0.67 | 1540 | 12% (179) | 0.3% (654 of 211651) | 2.85 |
| wide | 0.34 | 2201 | 13% (288) | 0.5% (987 of 211651) | 2.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1540 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.85 (95% interval 2.11 to 3.86) over a baseline of 4.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 32.64 (95% interval 14.01 to 76.02) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 251.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-13: before 11% (123 of 1079), after 12% (56 of 461)

## Leakage
- Signals with any linked tender: 466. Tender on or before the signal (and none after): 0. Same procedure as the signal: 84. Share not ahead: 16%.
- Hits inside 7 days: 4 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3713.

## Out of time
- cut 2024-02-13: before 11% (123 of 1079), after 12% (56 of 461). Holds.

## Organisations
- 2467 organisations in the signals, 2467 found as buyers in the corpus (2467 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-14: Taipalsaaren Kunta, Kutilan kanavahankkeen rakennuttajakonsultti palvelut. [source](https://ted.europa.eu/en/notice/-/detail/354489-2023)  
  **Predicted** If a buyer's adviser or study contract, found by key words, names a project for the first time, expect a tender that is not itself design or advice from the same buyer carrying that project name within 730 days. Window closes 2025-06-13.  
  **Happened** 2024-08-19, 432 days later: Taipalsaaren Kunta, Kutilan kanavahankkeen pumppaamojen pumppujen hankinta. [ted:497535-2024](https://ted.europa.eu/en/notice/-/detail/497535-2024)
- **Saw** 2023-11-24: Judetul  Mures, Servicii de specialitate pentru elaborarea studiului de fezabilitate pentru obiectivul de investiții „Implementarea a 3.000 km de trasee cicloturistice la nivel național”, aferent traseului de pe teri. [source](https://ted.europa.eu/en/notice/-/detail/713378-2023)  
  **Predicted** If a buyer's adviser or study contract, found by key words, names a project for the first time, expect a tender that is not itself design or advice from the same buyer carrying that project name within 730 days. Window closes 2025-11-23.  
  **Happened** 2025-08-04, 619 days later: Judetul  Mures, Servicii de proiectare, asistență tehnică din partea proiectantului şi  execuţia lucrărilor din cadrul proiectului „Implementarea a 3.000 km de trasee cicloturistice la nivel național” aferent traseului de pe teritoriul județului Mureș. [ted:510158-2025](https://ted.europa.eu/en/notice/-/detail/510158-2025)
- **Saw** 2024-04-02: Région des Pays de la Loire, Mission d'assistance à maitrise d'ouvrage HQE pour la réfection de l'étanchéité des toitures en sheds et l'amélioration de l'isolation thermique du lycée Funay Hélène Boucher au Mans (72). [source](https://ted.europa.eu/en/notice/-/detail/192864-2024)  
  **Predicted** If a buyer's adviser or study contract, found by key words, names a project for the first time, expect a tender that is not itself design or advice from the same buyer carrying that project name within 730 days. Window closes 2026-04-02.  
  **Happened** 2024-12-09, 251 days later: Région des Pays de la Loire, DEMENAGEMENT DU MOBILIER DANS LE CADRE DE L'OPERATION D'EXTENSION DU BATIMENT EB (HOTELLERIE ET RESTAURATION), REORGANISATION DES BATIMENTS AB (COIFFURE, ATMFC, ASSP-HSP ET SECURITE), A0 (EXTERNAT, INTERNAT) ET BB (EXTERNAT, ADMINISTRATION) AU LYCEE FUNAY HELENE BOUCHER AU MANS (72). [ted:751421-2024](https://ted.europa.eu/en/notice/-/detail/751421-2024)
- **Saw** 2024-10-04: Väylävirasto, Vt 3 Moreenin eritasoliittymä, Hämeenlinna ja Janakkala, rakennuttamispalvelut. [source](https://ted.europa.eu/en/notice/-/detail/597741-2024)  
  **Predicted** If a buyer's adviser or study contract, found by key words, names a project for the first time, expect a tender that is not itself design or advice from the same buyer carrying that project name within 730 days. Window closes 2026-10-04.  
  **Happened** 2025-01-23, 111 days later: Väylävirasto, Vt3 Moreenin eritasoliittymä, KU. [ted:48226-2025](https://ted.europa.eu/en/notice/-/detail/48226-2025)
- **Saw** 2024-11-14: ADMINISTRATIA BAZINALA DE APA PRUT BARLAD, Mihona - Servicii de elaborare a documentatiilor tehnico-economice faza Studiu de fezabilitate, pentru obiectivul de investitii „Lucrări propuse aferente spațiului hidrografic delimitat de afluenții r. [source](https://ted.europa.eu/en/notice/-/detail/692565-2024)  
  **Predicted** If a buyer's adviser or study contract, found by key words, names a project for the first time, expect a tender that is not itself design or advice from the same buyer carrying that project name within 730 days. Window closes 2026-11-14.  
  **Happened** 2024-12-10, 26 days later: ADMINISTRATIA BAZINALA DE APA PRUT BARLAD, Servicii de proiectare și execuție lucrări pentru realizarea în regim de urgență a lucrărilor de igienizare, salubrizare, deblocare și decolmatare a cursurilor de apă afectate de fenomenele hidrometeorologice extreme înregistrate în perioada 13-19 septembrie 2024, de pe raza județelor Galați și Vaslui.. [ted:752355-2024](https://ted.europa.eu/en/notice/-/detail/752355-2024)

Signals with no tender (false alarms): 2022-01-03 PGNiG TERMIKA SA; 2022-12-12 COMMUNAUTE D'AGGLOMERATION DU PAYS DE SAINT-OMER; 2024-01-09 ville de Meudon.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27; [ted:824637-2026](https://ted.europa.eu/en/notice/-/detail/824637-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
