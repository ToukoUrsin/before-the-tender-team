# DEAD: Germany: planning-service call for a named building -> works calls for the same building

**Idea.** When a German public buyer tenders the planning of a named building, the works calls for that building follow trade by trade.
**Rule.** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service), planning services CPV 710/712/713/714/715 and design contests

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.88, interval 0.71 to 1.10, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3225 in the file, 2210 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 356 of 2210 (95% interval 15% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 16%; n=768) |
| Baseline 2: matched organisations without the signal | 0.1% (1279 control organisations) |
| Same organisations, same length of time just before the signal | 9.4% |
| Lift over random days | 0.88 (95% interval 0.71 to 1.10) |
| Lift over matched organisations | 155.00 (95% interval 42.45 to 566.02) |
| Lead time (signal to tender) | median 344.5 days; middle half 116.5 to 541.2; 90% at least 30 days ahead (n=356) |
| Real tenders in scope | 233201; caught 4551 (1.9%); missed 228650 |
| Of those in Viran's dataset | 75 in scope, 2 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2297 | 8.4% (192) | 0.7% (1586 of 233201) | 0.60 |
| balanced | 730 | 2210 | 16% (356) | 1.9% (4551 of 233201) | 0.88 |
| wide | 1095 | 1293 | 28% (366) | 3.5% (8070 of 233201) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2210 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.88 (95% interval 0.71 to 1.10) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 155.00 (95% interval 42.45 to 566.02) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 344.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-13: before 18% (273 of 1548), after 13% (83 of 662)

## Leakage
- Signals with any linked tender: 1055. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 7 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2823.

## Out of time
- cut 2024-03-13: before 18% (273 of 1548), after 13% (83 of 662). Holds.

## Organisations
- 2119 organisations in the signals, 2116 found as buyers in the corpus (2102 exact name, 13 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-14: Stadt Euskirchen, Fachbereich 5 - Kultur, Freizeit, Sport, Planung Umbau Waldfreibad Steinbachtalsperre. [source](https://ted.europa.eu/en/notice/-/detail/93542-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months. Window closes 2025-02-13.  
  **Happened** 2024-12-16, 671 days later: Stadt Euskirchen, Fachbereich 5 - Kultur, Freizeit, Sport, Wiederaufbau und Neuausstattung Waldfreibad Steinbachtalsperre, Abbruch- und Verfüllungsarbeiten. [ted:769088-2024](https://ted.europa.eu/en/notice/-/detail/769088-2024)
- **Saw** 2023-04-28: SBH | Schulbau Hamburg, Sanierung und Umbau von Klassen und Fachklassen der Beruflichen Schule BS 14 am Standort Dratelnstr. 26 in Hamburg  – Objektplanung gem. §§ 33 HOAI. [source](https://ted.europa.eu/en/notice/-/detail/250345-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months. Window closes 2025-04-27.  
  **Happened** 2023-05-24, 26 days later: SBH | Schulbau Hamburg, Metallbau Türen und Fenster, Dratelnstraße 24. [bkms:20070612](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20070612)
- **Saw** 2023-08-23: SBH | Schulbau Hamburg, Neubau Außenanlagen für eine 5-zügige Grundschule mit Kompetenzzentrum für Zuwanderung am Standort Oberschleems in Hamburg  – Freianlagen gem. § 38 ff. HOAI. [source](https://ted.europa.eu/en/notice/-/detail/508599-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months. Window closes 2025-08-22.  
  **Happened** 2025-02-14, 541 days later: SBH | Schulbau Hamburg, Abbruch - Oberschleems 9. [ted:102859-2025](https://ted.europa.eu/en/notice/-/detail/102859-2025)
- **Saw** 2024-03-12: Stadt Salzgitter, Gymnasium am Fredenberg - Sanierung Turm 0: Ausschreibung Ingenieurverträge Technische Ausrüstung. [source](https://ted.europa.eu/en/notice/-/detail/149886-2024)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months. Window closes 2026-03-12.  
  **Happened** 2025-02-18, 343 days later: Stadt Salzgitter, Gymnasium Am Fredenberg - Abbrucharbeiten. [ted:107589-2025](https://ted.europa.eu/en/notice/-/detail/107589-2025)
- **Saw** 2024-04-15: Bundesrepublik Deutschland, vertreten durch das Bundesamt für Bauwesen und Raumordnung, Deutscher Bundestag, Bürogebäude Wilhelmstraße 65, Berlin,
TGA-M, AG 2,3,4,8 Erneuerung Maschinentechnik und Gebäudeautomation, 2.BA
Grundleistungen gem. HOAI, LPH 2-9 zzgl. besondere Leistungen. [source](https://ted.europa.eu/en/notice/-/detail/219787-2024)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months. Window closes 2026-04-15.  
  **Happened** 2024-08-08, 115 days later: Bundesrepublik Deutschland, vertreten durch das Bundesamt für Bauwesen und Raumordnung, SH04 - Rückbau und Neubau der Liegenschaft Dorotheenstr. 85-89/ Schadowstr. 4-6 für Zwecke des Deutschen Bundestages in 10117 Berlin 
in baulichem Zusammenhang mit 

SHEZ - Neubau einer Energiezentrale zur Erhöhung der Versorgungssicherheit der Liegenschaften des DBT außerhalb des Spreebogens- hier Errichtung einer 
Energiezentrale mit Anbindung SH04

Generalübernehmerleistung - Vergabe 1854/2024. [ted:476929-2024](https://ted.europa.eu/en/notice/-/detail/476929-2024)

Signals with no tender (false alarms): 2022-04-11 Technische Universität Dortmund; 2023-04-07 Stadt Münnerstadt; 2024-02-27 Gemeinde Bodolz.
Tenders with no signal (misses): [ted:824593-2026](https://ted.europa.eu/en/notice/-/detail/824593-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27; [ted:824659-2026](https://ted.europa.eu/en/notice/-/detail/824659-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4bs-de-national-works-supply.jsonl (322916 tenders). Thresholds: lab/bench.py, top of file.
