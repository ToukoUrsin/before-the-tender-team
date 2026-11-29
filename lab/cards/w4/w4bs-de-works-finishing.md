# PROVEN: Germany: first works call for a planned named building -> interior finishing works calls

**Idea.** Once the first works lot of a planned building is out, the drywall, screed, flooring, painting and joinery lots follow within a year.
**Rule.** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service): works calls (CPV 45) naming a building that had a planning-service call before

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1036 in the file, 803 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 338 of 803 (95% interval 39% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 42%; n=803) |
| Baseline 2: matched organisations without the signal | 0.1% (576 control organisations) |
| Same organisations, same length of time just before the signal | 3.0% |
| Lift over random days | 3.21 (95% interval 2.64 to 3.90) |
| Lift over matched organisations | 376.11 (95% interval 47.63 to 2970.07) |
| Lead time (signal to tender) | median 153.0 days; middle half 50.5 to 243.2; 83% at least 30 days ahead (n=338) |
| Real tenders in scope | 38659; caught 1563 (4.0%); missed 37096 |
| Of those in Viran's dataset | 8 in scope, 1 caught |

## What to tune: how long we wait for the finishing call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 897 | 24% (219) | 1.8% (709 of 38659) | 2.05 |
| balanced | 365 | 803 | 42% (338) | 4.0% (1563 of 38659) | 3.21 |
| wide | 730 | 534 | 55% (295) | 7.0% (2698 of 38659) | 3.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 803 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 39% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.21 (95% interval 2.64 to 3.90) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 376.11 (95% interval 47.63 to 2970.07) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 153.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 42% (239 of 565), after 42% (99 of 238)

## Leakage
- Signals with any linked tender: 531. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 0%.
- Hits inside 7 days: 25 (7.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 487.

## Out of time
- cut 2024-12-19: before 42% (239 of 565), after 42% (99 of 238). Holds.

## Organisations
- 760 organisations in the signals, 760 found as buyers in the corpus (760 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-24: SBH | Schulbau Hamburg, Abbruch, Eckerkoppel 125. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19006600)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months. Window closes 2023-11-24.  
  **Happened** 2022-12-05, 11 days later: SBH | Schulbau Hamburg, Sanitär, Eckerkoppel 125. [bkms:19061460](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19061460)
- **Saw** 2023-08-08: Stadt Warendorf, Der Bürgermeister, Sachgebiet Bauverwaltung, Zentrale Vergabestelle, Erd-, Entwässerungskanal-, Mauer- und Betonarbeiten (Umbau und Erweiterung des Mariengymnasiums Warendorf). [source](https://ted.europa.eu/en/notice/-/detail/481467-2023)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months. Window closes 2024-08-07.  
  **Happened** 2024-04-05, 241 days later: Stadt Warendorf, Der Bürgermeister, Bauverwaltungsamt, Zentrale Vergabestelle, Tischlerarbeiten DIN 18355, 18357, 18361 (Umbau und Erweiterung Mariengymnasium). [ted:201959-2024](https://ted.europa.eu/en/notice/-/detail/201959-2024)
- **Saw** 2024-04-04: Landkreis Regensburg, Ausbau Gymnasium Neutraubling mit Tiefgarage - Baumeisterarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/198228-2024)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months. Window closes 2025-04-04.  
  **Happened** 2024-09-04, 153 days later: Landkreis Regensburg, Ausbau Gymnasium Neutraubling mit Tiefgarage - Schreinerarbeiten - Fassadenelemente Holz-Alu. [ted:530942-2024](https://ted.europa.eu/en/notice/-/detail/530942-2024)
- **Saw** 2025-01-15: SBH | Schulbau Hamburg, Erdarbeiten - Harksheider Str. 70. [source](https://ted.europa.eu/en/notice/-/detail/28639-2025)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months. Window closes 2026-01-15.  
  **Happened** 2025-11-21, 310 days later: SBH | Schulbau Hamburg, Harksheider Straße 70 - Betonwerkstein. [ted:775780-2025](https://ted.europa.eu/en/notice/-/detail/775780-2025)
- **Saw** 2025-01-16: Gemeinde Kumhausen, Baumeisterarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/29682-2025)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months. Window closes 2026-01-16.  
  **Happened** 2025-03-07, 50 days later: Gemeinde Kumhausen, Tischlerarbeiten, Holz-Alu Fenster. [ted:149318-2025](https://ted.europa.eu/en/notice/-/detail/149318-2025)

Signals with no tender (false alarms): 2025-03-10 Zweckverband Staatliche weiterführende Schulen im Süden des Landkreises München; 2023-05-11 Stadt Heilbronn; 2023-04-19 Stadt Nürnberg - Planungs- und Baureferat - Projektbaudienststelle Kulturgroßbauprojekte.
Tenders with no signal (misses): [ted:825066-2026](https://ted.europa.eu/en/notice/-/detail/825066-2026) 2026-11-27; [ted:825278-2026](https://ted.europa.eu/en/notice/-/detail/825278-2026) 2026-11-27; [ted:825284-2026](https://ted.europa.eu/en/notice/-/detail/825284-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4bs-de-national-works-supply.jsonl (322916 tenders). Thresholds: lab/bench.py, top of file.
