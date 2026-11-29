# PARTIAL: Germany: a design contract on TED names a project, then the works tender on TED or on the national portal

**Idea.** German design contracts pass the EU threshold (about 0.2 MEUR) long before the building trades do (5.5 MEUR, split into lots); the works lots appear on the national portal oeffentlichevergabe.de. Same rule as the TED design-to-works signal, with the national works notices added as tenders.
**Rule.** If a German buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or on the national portal, within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study services; design contests) of German buyers

**Verdict: PARTIAL.** fails: hit rate (7.1%, 95% interval 6.3% to 8.1% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.41 (95% interval 0.95 to 2.09) over a baseline of 4.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 10088 in the file, 3328 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.1%: 238 of 3328 (95% interval 6.3% to 8.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 6.6%; n=833) |
| Baseline 2: matched organisations without the signal | 0.0% (1208 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 1.41 (95% interval 0.95 to 2.09) |
| Lift over matched organisations | 183.46 (95% interval 32.75 to 1027.67) |
| Lead time (signal to tender) | median 413.5 days; middle half 221.0 to 592.8; 93% at least 30 days ahead (n=238) |
| Real tenders in scope | 241489; caught 1062 (0.4%); missed 240427 |
| Of those in Viran's dataset | 74 in scope, 0 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 2128 | 6.7% (142) | 0.2% (544 of 241489) | 1.40 |
| balanced | 0.67 | 3328 | 7.1% (238) | 0.4% (1062 of 241489) | 1.41 |
| wide | 0.34 | 5532 | 10% (559) | 1.1% (2704 of 241489) | 1.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3328 scoreable signals (need 30)
- FAIL **hit rate**: 7.1%, 95% interval 6.3% to 8.1% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.41 (95% interval 0.95 to 2.09) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 183.46 (95% interval 32.75 to 1027.67) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 413.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-05: before 7.9% (185 of 2333), after 5.3% (53 of 995)

## Leakage
- Signals with any linked tender: 1008. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 0.1%.
- Hits inside 7 days: 6 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 10083.

## Out of time
- cut 2024-04-05: before 7.9% (185 of 2333), after 5.3% (53 of 995). Holds.

## Organisations
- 2709 organisations in the signals, 2709 found as buyers in the corpus (2709 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-26: Stadt Willich, Der Bürgermeister, Architektenleistungen - Sanierung St. Bernhard Gebäude 2, 3 und Lehrerzimmer. [source](https://ted.europa.eu/en/notice/-/detail/524284-2022)  
  **Predicted** If a German buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or on the national portal, within 730 days. Window closes 2024-09-25.  
  **Happened** 2023-05-03, 219 days later: Stadt Willich, Der Bürgermeister, Sanierung St. Bernhard Gymnasium, Erweiterung Lehrerzimmer, Ingenieurleistungen techn. Gebäudeausrüstung. [bkms:19948620](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19948620)
- **Saw** 2023-05-12: Land Niedersachsen vertreten durch das Staatliche Baumanagement Niedersachsen, Fachplanung Technische Ausrüstung, Elektrotechnik, ZPD, Umstellung von ISDN auf VoIP. [source](https://ted.europa.eu/en/notice/-/detail/284055-2023)  
  **Predicted** If a German buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or on the national portal, within 730 days. Window closes 2025-05-11.  
  **Happened** 2025-02-27, 657 days later: Land Niedersachsen vertreten durch das Staatliche Baumanagement Niedersachsen, 25A40012; Zentrale Polizeidirektion Niedersachsen; Umstellung von ISDN auf VoIP; Elektroarbeiten. [bkms:23490448](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=23490448)
- **Saw** 2024-02-28: Die Autobahn GmbH des Bundes - NL Nordwest, A7, Landschaftspflegerische Ausführungsplanung und ÖBÜ für die trassennahe Bepflanzung. [source](https://ted.europa.eu/en/notice/-/detail/122461-2024)  
  **Predicted** If a German buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or on the national portal, within 730 days. Window closes 2026-02-27.  
  **Happened** 2025-04-14, 411 days later: Die Autobahn GmbH des Bundes - NL Nordwest, A7 Salzgitter-Bockenem, Landschaftsbauarbeiten, Bepflanzung trassennaher Kompensationsflächen. [ted:242521-2025](https://ted.europa.eu/en/notice/-/detail/242521-2025)
- **Saw** 2024-05-13: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Strecke 5321 Treuchtlingen-Würzburg - 3 Eüen b. WÜ km 113,833, 122,74 und 134,391 - BÜW-Leistung. [source](https://ted.europa.eu/en/notice/-/detail/278594-2024)  
  **Predicted** If a German buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or on the national portal, within 730 days. Window closes 2026-05-13.  
  **Happened** 2024-07-05, 53 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Ern. 3 EÜen in 3 Losen Strecke 5321 Treuchtlingen - Würzburg. [ted:401741-2024](https://ted.europa.eu/en/notice/-/detail/401741-2024)
- **Saw** 2024-06-17: Landkreis Gießen - Der Kreisausschuss -, Fachplanung HLS - Sanierung naturwissenschaftlicher Trakt Gesamtschule Buseck. [source](https://ted.europa.eu/en/notice/-/detail/354893-2024)  
  **Predicted** If a German buyer's design notice on TED names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name, on TED or on the national portal, within 730 days. Window closes 2026-06-17.  
  **Happened** 2026-01-30, 592 days later: Landkreis Gießen - Der Kreisausschuss -, GS Buseck - Sanierung Naturwissenschaften - Metallbauarbeiten Fenster. [ted:70765-2026](https://ted.europa.eu/en/notice/-/detail/70765-2026)

Signals with no tender (false alarms): 2022-07-01 Landesamt für Umwelt (LfU); 2023-06-12 DB Netz AG (Bukr 16); 2024-03-18 Landkreis Oberspreewald-Lausitz.
Tenders with no signal (misses): [ted:824593-2026](https://ted.europa.eu/en/notice/-/detail/824593-2026) 2026-11-27; [ted:824611-2026](https://ted.europa.eu/en/notice/-/detail/824611-2026) 2026-11-27; [ted:824659-2026](https://ted.europa.eu/en/notice/-/detail/824659-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.
