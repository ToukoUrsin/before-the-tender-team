# PARTIAL: EU (TED): a design contest names a project, then the works tender

**Idea.** When a buyer publishes a design contest whose title names a project for the first time, the works tender carrying that project name follows.
**Rule.** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study, consultancy services; design contests), local mirror of TED bulk packages

**Verdict: PARTIAL.** fails: hit rate (5.5%, 95% interval 4.6% to 6.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 4928 in the file, 2047 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.5%: 112 of 2047 (95% interval 4.6% to 6.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.7% (organisation level; after the signal: 5.7%; n=1726) |
| Baseline 2: matched organisations without the signal | 0.1% (3635 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 2.07 (95% interval 1.48 to 2.91) |
| Lift over matched organisations | 32.14 (95% interval 11.11 to 92.97) |
| Lead time (signal to tender) | median 509.0 days; middle half 258.8 to 610.0; 93% at least 30 days ahead (n=112) |
| Real tenders in scope | 78153; caught 304 (0.4%); missed 77849 |
| Of those in Viran's dataset | 251 in scope, 3 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 1061 | 4.2% (45) | 0.2% (135 of 78153) | 2.00 |
| balanced | 0.67 | 2047 | 5.5% (112) | 0.4% (304 of 78153) | 2.07 |
| wide | 0.34 | 3090 | 5.6% (174) | 0.7% (549 of 78153) | 1.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2047 scoreable signals (need 30)
- FAIL **hit rate**: 5.5%, 95% interval 4.6% to 6.5% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.07 (95% interval 1.48 to 2.91) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 32.14 (95% interval 11.11 to 92.97) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 8.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 509.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-17: before 5.3% (77 of 1443), after 5.8% (35 of 604)

## Leakage
- Signals with any linked tender: 238. Tender on or before the signal (and none after): 0. Same procedure as the signal: 23. Share not ahead: 8.0%.
- Hits inside 7 days: 4 (3.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4928.

## Out of time
- cut 2024-01-17: before 5.3% (77 of 1443), after 5.8% (35 of 604). Holds.

## Organisations
- 3292 organisations in the signals, 3292 found as buyers in the corpus (3292 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-10: Εταιρεία Υδρεύσεως και Αποχετεύσεως Πρωτευούσης Α.Ε. (Ε.ΥΔ.Α.Π. Α.Ε.), «ΣΥΜΦΩΝΙΑ-ΠΛΑΙΣΙΟ ΓΙΑ ΤΗΝ ΕΚΠΟΝΗΣΗ ΚΤΗΡΙΑΚΩΝ & ΤΟΠΟΓΡΑΦΙΚΩΝ ΜΕΛΕΤΩΝ ΠΟΥ ΑΦΟΡΟΥΝ ΚΤΗΡΙΑ & ΕΓΚΑΤΑΣΤΑΣΕΙΣ ΣΕ ΠΕΡΙΟΧΕΣ ΑΡΜΟΔΙΟΤΗΤΑΣ ΤΗΣ Ε.ΥΔ.Α.Π. Α.Ε. & ΣΥΝΤΑΞΗ ΤΕΥΧΩΝ ΔΗΜΟΠΡΑΤΗΣΗΣ», Κωδικός Μελέτης:Μ-204. [source](https://ted.europa.eu/en/notice/-/detail/438598-2022)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-08-09.  
  **Happened** 2024-06-24, 684 days later: Ε.ΥΔ.Α.Π. Α.Ε., E-914. [ted:370970-2024](https://ted.europa.eu/en/notice/-/detail/370970-2024)
- **Saw** 2022-09-12: ΔΙΟΙΚΗΣΗ 2ΗΣ ΥΓΕΙΟΝΟΜΙΚΗΣ ΠΕΡΙΦΕΡΕΙΑΣ  ΠΕΙΡΑΙΩΣ ΚΑΙ ΑΙΓΑΙΟΥ, ΜΕΛΕΤΗ ΑΝΑΒΑΘΜΙΣΗΣ ΚΤΙΡΙΑΚΩΝ ΥΠΟΔΟΜΩΝ 6 ΚΕΝΤΡΩΝ ΥΓΕΙΑΣ ΤΟΥ ΒΟΡΕΙΟΥ ΑΙΓΑΙΟΥ. [source](https://ted.europa.eu/en/notice/-/detail/496395-2022)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-09-11.  
  **Happened** 2023-05-10, 240 days later: Διοίκηση 2ης Υγειονομικής Περιφέρειας Πειραιώς και Αιγαίου, ΔΙΑΚΗΡΥΞΗ ΑΝΟΙΚΤΗΣ ΔΙΑΔΙΚΑΣΙΑΣ ΑΝΩ ΤΩΝ ΟΡΙΩΝ ΓΙΑ ΤΟ ΕΡΓΟ "ΕΝΕΡΓΕΙΑΚΗ ΑΝΑΒΑΘΜΙΣΗ, ΕΚΣΥΓΧΡΟΝΙΣΜΟΣ, ΒΕΛΤΙΩΣΗ ΚΑΙ ΑΝΑΚΑΙΝΙΣΗ 7 ΜΟΝΑΔΩΝ ΥΓΕΙΑΣ ΤΗΣ 2ης Δ.Υ.ΠΕ.". [ted:276380-2023](https://ted.europa.eu/en/notice/-/detail/276380-2023)
- **Saw** 2023-04-07: Deux-Sèvres Habitat, MAITRISE D'OEUVRE POUR LA CONSTRUCTION DU NOUVEAU SIEGE ADMINISTRATIF DE DEUX-SEVRES HABITAT A NIORT (79000). [source](https://ted.europa.eu/en/notice/-/detail/211689-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-04-06.  
  **Happened** 2023-06-16, 70 days later: Deux-Sèvres Habitat, ACCORD-CADRE A BONS DE COMMANDE POUR LES TRAVAUX D'ENTRETIEN COURANT, DE REPARATIONS ET DE REMISE EN ETAT DES BATIMENTS ET DES LOGEMENTS DU PATRIMOINE DE DEUX-SEVRES HABITAT. [ted:357964-2023](https://ted.europa.eu/en/notice/-/detail/357964-2023)
- **Saw** 2023-06-06: Investitionen für Beschäftigung (Investing for Employment) GmbH, Wettbewerbsrunden der Fazilität IFB in Ägypten, Äthiopien, Côte d’Ivoire, Ghana, Ruanda, Senegal und Tunesien. [source](https://ted.europa.eu/en/notice/-/detail/336034-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-06-05.  
  **Happened** 2025-02-03, 608 days later: Investitionen für Beschäftigung (Investing for Employment) GmbH - Fazilität Investitionen für Beschäftigung, Wettbewerbsrunden der IFB in Ghana, Marokko, Ruanda und Senegal, mit Fokus auf Arbeitsplätze und den Zugang zu sozialen Sicherungsleistungen. [ted:71998-2025](https://ted.europa.eu/en/notice/-/detail/71998-2025)
- **Saw** 2024-11-11: Vivendo, Woonontwikkelingsproject Walakker - Sint-Arnolduslaan Sint-Michiels, Brugge. [source](https://ted.europa.eu/en/notice/-/detail/684081-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-11-11.  
  **Happened** 2026-04-03, 508 days later: Vivendo, Renovatie van een appartementsgebouw met in totaal 96 appartementen "De Leeuwerik". [ted:230790-2026](https://ted.europa.eu/en/notice/-/detail/230790-2026)

Signals with no tender (false alarms): 2022-01-03 OPH Villejuif; 2022-12-23 Municipiul Cluj-Napoca; 2023-12-08 Szpital Uniwersytecki nr 2 im. dr. J. Biziela.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
