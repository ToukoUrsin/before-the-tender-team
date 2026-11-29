# PARTIAL: Germany: a federal road bridge with a poor condition grade, a tender naming the structure follows

**Idea.** The federal road institute publishes the condition grade of every trunk-road bridge with its structure number; tenders for repair, replacement and design quote the same number.
**Rule.** If the federal bridge register shows a structure with a worst condition grade of 3.0 or more (not sufficient), expect a competitive tender that names its structure number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** BASt Brückenstatistik (Federal Highway Research Institute): CSV of every bridge part on federal trunk roads with structure number (ASB) and condition grade, as archived on 3 July 2024

**Verdict: PARTIAL.** fails: hit rate (2.3%, 95% interval 1.8% to 3.1% (lower end must reach 10%)); fails: the code is not in tenders before the signal (117 of 255 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (40% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2024-07-03: before 2.3% (46 of 1975), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 11867 in the file, 1975 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.3%: 46 of 1975 (95% interval 1.8% to 3.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 133 of 280 codes ever seen in a notice |
| Lead time (signal to tender) | median 427.0 days; middle half 206.0 to 616.8; 94% at least 30 days ahead (n=46) |
| Real tenders in scope | 3271; caught 45 (1.4%); missed 3226 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: worst condition grade we act on (1.0 very good to 4.0 inadequate)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 3.5 | 205 | 4.4% (9) | 0.1% (5 of 3271) | n/a |
| balanced | 3.0 | 1975 | 2.3% (46) | 1.4% (45 of 3271) | n/a |
| wide | 2.5 | 11867 | 1.1% (129) | 2.0% (64 of 3271) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1975 scoreable signals (need 30)
- FAIL **hit rate**: 2.3%, 95% interval 1.8% to 3.1% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 117 of 255 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 40% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 427.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-03: before 2.3% (46 of 1975), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 255. Tender on or before the signal (and none after): 101. Same procedure as the signal: 0. Share not ahead: 40%.
- Hits inside 7 days: 1 (2.2%). Signals dated by an archive copy or an estimate: 11867. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 280; already in a notice on or before the signal date: 133; only ever in awards, direct awards or prior notices (no call): 25.

## Out of time
- cut 2024-07-03: before 2.3% (46 of 1975), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 14 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-03: Die Autobahn GmbH des Bundes, Structure 7817578: A81; Ufg GVS (vormals K5540)/A81; UF GVS (vormals K5540), Zimmern o. R.. Worst condition grade 3.0. Built 1974, length 10,05 m. Status: Bauwerk unter Verkehr (7817578). [source](https://web.archive.org/web/20240703131649/https://www.bast.de/DE/Statistik/Bruecken/Brueckenstatistik-csv.csv?__blob=publicationFile&v=5)  
  **Predicted** If the federal bridge register shows a structure with a worst condition grade of 3.0 or more (not sufficient), expect a competitive tender that names its structure number within 730 days. Window closes 2026-07-03.  
  **Happened** 2025-09-02, 426 days later: ΕΠΑΡΧΙΑΚΟΣ ΟΡΓΑΝΙΣΜΟΣ ΑΥΤΟΔΙΟΙΚΗΣΗΣ ΛΕΥΚΩΣΙΑΣ, 51/2025-Προμήθεια, εγκατάσταση και συντήρηση ηλεκτρογεννήτριας στις εγκαταστάσεις του ΕΟΑ Λευκωσίας στη Λεωφόρο Αθαλάσσας. [ted:570856-2025](https://ted.europa.eu/en/notice/-/detail/570856-2025)
- **Saw** 2024-07-03: Straßenbauverwaltung Niedersachsen (Bundesstraßen), Structure 4427508: B 446 - km 31,985 - Brücke über den WL Hahle/, Duderstadt. Worst condition grade 3.4. Built 1964, length 36,7 m. Status: Bauwerk unter Verkehr (4427508). [source](https://web.archive.org/web/20240703131649/https://www.bast.de/DE/Statistik/Bruecken/Brueckenstatistik-csv.csv?__blob=publicationFile&v=5)  
  **Predicted** If the federal bridge register shows a structure with a worst condition grade of 3.0 or more (not sufficient), expect a competitive tender that names its structure number within 730 days. Window closes 2026-07-03.  
  **Happened** 2025-01-22, 203 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Zentrale Geschäftsbereiche, Dez. 32, 2025-04_Ersatzneubau_UF_WL_Hahle. [tedbw:45817-2025](https://ted.europa.eu/en/notice/-/detail/45817-2025)
- **Saw** 2024-07-03: Die Autobahn GmbH des Bundes, Structure 6615529: A65; Ufg L532 und DB bei Mußbach/A65; Ufg L532 und DB FR LU, Mußbach. Worst condition grade 3.3. Built 1978, length 68,92 m. Status: Bauwerk unter Verkehr, Erneuerung/Ersatzneubau in Planung (6615529). [source](https://web.archive.org/web/20240703131649/https://www.bast.de/DE/Statistik/Bruecken/Brueckenstatistik-csv.csv?__blob=publicationFile&v=5)  
  **Predicted** If the federal bridge register shows a structure with a worst condition grade of 3.0 or more (not sufficient), expect a competitive tender that names its structure number within 730 days. Window closes 2026-07-03.  
  **Happened** 2026-02-06, 583 days later: Die Autobahn GmbH des Bundes - NL Südwest, A65 ENB BW 6615 529 - Umweltbaubegleitung. [tedbw:87383-2026](https://ted.europa.eu/en/notice/-/detail/87383-2026)
- **Saw** 2024-07-03: Straßenbauverwaltung Niedersachsen (Bundesstraßen), Structure 3209500: B  70, Abs.230, St.1058, M 7, Nr.173b/km 21,662, über die Schiffbare Ems, Meppen. Worst condition grade 3.0. Built 1966, length 134,75 m. Status: Bauwerk unter Verkehr (3209500). [source](https://web.archive.org/web/20240703131649/https://www.bast.de/DE/Statistik/Bruecken/Brueckenstatistik-csv.csv?__blob=publicationFile&v=5)  
  **Predicted** If the federal bridge register shows a structure with a worst condition grade of 3.0 or more (not sufficient), expect a competitive tender that names its structure number within 730 days. Window closes 2026-07-03.  
  **Happened** 2024-09-12, 71 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Lingen, 2024-71_B70_ENB_M4_und_M7_OU_Meppen. [tedbw:549064-2024](https://ted.europa.eu/en/notice/-/detail/549064-2024)
- **Saw** 2024-07-03: Die Autobahn GmbH des Bundes, Structure 5010724: Wiehltalbrücke, Weiershagen. Worst condition grade 3.0. Built 1971, length 705 m. Status: Bauwerk unter Verkehr (5010724). [source](https://web.archive.org/web/20240703131649/https://www.bast.de/DE/Statistik/Bruecken/Brueckenstatistik-csv.csv?__blob=publicationFile&v=5)  
  **Predicted** If the federal bridge register shows a structure with a worst condition grade of 3.0 or more (not sufficient), expect a competitive tender that names its structure number within 730 days. Window closes 2026-07-03.  
  **Happened** 2026-06-04, 701 days later: Die Autobahn GmbH des Bundes - NL Rheinland, Ersatzneubau Wiehltalbrücke BW 5010 724 zwischen AS Wiehl-Bielstein und AS Gummersbach - Verkehrsanlage Lph 1 + 2 und Ingenieurbauwerk/Tragwerksplanung Lph 1 - 3. [tedbw:384582-2026](https://ted.europa.eu/en/notice/-/detail/384582-2026)

Signals with no tender (false alarms): 2024-07-03 Straßenbauverwaltung Schleswig-Holstein (Bundesstraßen) (1423507); 2024-07-03 Die Autobahn GmbH des Bundes (4806622); 2024-07-03 Die Autobahn GmbH des Bundes (6527704).
Tenders with no signal (misses): [ted:811031-2026](https://ted.europa.eu/en/notice/-/detail/811031-2026) 2026-11-23; [ted:811399-2026](https://ted.europa.eu/en/notice/-/detail/811399-2026) 2026-11-23; [ted:812651-2026](https://ted.europa.eu/en/notice/-/detail/812651-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-04 to 2026-11-23; plus lab/corpus_extra/w4sa-disasters-de-bridge-notices.jsonl (374 tenders). Thresholds: lab/bench.py, top of file.
