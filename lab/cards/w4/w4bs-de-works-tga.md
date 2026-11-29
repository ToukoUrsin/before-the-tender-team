# PROVEN: Germany: first works call for a planned named building -> building-systems works calls

**Idea.** Once the first works lot of a planned building is out, the heating, ventilation, sanitary, electrical and lift lots follow within months.
**Rule.** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service): works calls (CPV 45) naming a building that had a planning-service call before

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1036 in the file, 803 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 410 of 803 (95% interval 48% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 51%; n=803) |
| Baseline 2: matched organisations without the signal | 0.1% (673 control organisations) |
| Same organisations, same length of time just before the signal | 5.3% |
| Lift over random days | 4.34 (95% interval 3.55 to 5.31) |
| Lift over matched organisations | 456.11 (95% interval 57.79 to 3600.08) |
| Lead time (signal to tender) | median 80.0 days; middle half 26.0 to 187.8; 72% at least 30 days ahead (n=410) |
| Real tenders in scope | 48446; caught 2190 (4.5%); missed 46256 |
| Of those in Viran's dataset | 17 in scope, 1 caught |

## What to tune: how long we wait for the building-systems call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 897 | 37% (329) | 2.5% (1202 of 48446) | 3.46 |
| balanced | 365 | 803 | 51% (410) | 4.5% (2190 of 48446) | 4.34 |
| wide | 730 | 534 | 60% (318) | 6.5% (3144 of 48446) | 4.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 803 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 48% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.34 (95% interval 3.55 to 5.31) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 456.11 (95% interval 57.79 to 3600.08) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 50% (284 of 565), after 53% (126 of 238)

## Leakage
- Signals with any linked tender: 586. Tender on or before the signal (and none after): 0. Same procedure as the signal: 11. Share not ahead: 0.5%.
- Hits inside 7 days: 56 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 487.

## Out of time
- cut 2024-12-19: before 50% (284 of 565), after 53% (126 of 238). Holds.

## Organisations
- 760 organisations in the signals, 760 found as buyers in the corpus (760 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-02: Stadt Freiburg i. Br. - Vergabemanagement, Aufzugsanlage, Feuerwehr und Ortsverwaltung Lehen. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=21851780)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months. Window closes 2025-04-02.  
  **Happened** 2024-06-21, 80 days later: Stadt Freiburg i. Br. - Vergabemanagement, Elektroinstallation, Feuerwehr Lehen. [ted:367610-2024](https://ted.europa.eu/en/notice/-/detail/367610-2024)
- **Saw** 2024-07-18: Stadt Wolfsburg, 24-0318 Neubau für die Leonardo da Vinci Grundschule Kreuzheide - VE 3.03 Metallbauarbeiten I - Metall-Außenfassaden. [source](https://ted.europa.eu/en/notice/-/detail/431242-2024)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months. Window closes 2025-07-18.  
  **Happened** 2024-07-22, 4 days later: Stadt Wolfsburg, 24-0323 Neubau für die Leonardo da Vinci Grundschule Kreuzheide - Elektrotechnik. [ted:437532-2024](https://ted.europa.eu/en/notice/-/detail/437532-2024)
- **Saw** 2024-09-12: Evangelische Schulstiftung in der EKBO, Grundschule Wriezen - erweiteter Rohbau. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22709848)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months. Window closes 2025-09-12.  
  **Happened** 2024-10-08, 26 days later: Evangelische Schulstiftung in der EKBO, Grundschule Wriezen - Elektrotechnik. [bkms:22828536](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22828536)
- **Saw** 2024-11-21: Stadt Gelsenkirchen, Erdarbeiten - IGA 2027 Zukunftsinsel mit Nordsternpark+, Eingangs- und Verwaltungsgebäude, Grothusstraße 203, 45883 Gelsenkirchen. [source](https://ted.europa.eu/en/notice/-/detail/711053-2024)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months. Window closes 2025-11-21.  
  **Happened** 2025-05-27, 187 days later: Stadt Gelsenkirchen, Blitzschutz- und Erdungsanlage - IGA 2027 Zukunftsinsel mit Nordsternpark+, Eingangs- und Verwaltungsgebäude, Grothusstraße 203, 45883 Gelsenkirchen. [ted:339715-2025](https://ted.europa.eu/en/notice/-/detail/339715-2025)
- **Saw** 2025-06-26: Stadt Eberswalde, Neubau Funktionsgebäude Westendstadion Los 4 Baustelleneinrichtung. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=24041502)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months. Window closes 2026-06-26.  
  **Happened** 2026-03-17, 264 days later: Stadt Eberswalde, Neubau Westendstadion Los 41 Heizung, Sanitär. [bkms:25125244](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25125244)

Signals with no tender (false alarms): 2025-03-10 Zweckverband Staatliche weiterführende Schulen im Süden des Landkreises München; 2023-05-19 Landratsamt Ansbach; 2023-12-20 Landkreis Gifhorn.
Tenders with no signal (misses): [ted:824747-2026](https://ted.europa.eu/en/notice/-/detail/824747-2026) 2026-11-27; [ted:824886-2026](https://ted.europa.eu/en/notice/-/detail/824886-2026) 2026-11-27; [ted:825158-2026](https://ted.europa.eu/en/notice/-/detail/825158-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4bs-de-national-works-supply.jsonl (322916 tenders). Thresholds: lab/bench.py, top of file.
