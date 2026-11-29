# DEAD: Asset age from the buyer's own past award: fire engines, 12 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 12 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.97, interval 0.89 to 1.06, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2435 in the file, 2019 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 731 of 2019 (95% interval 34% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 36%; n=1755) |
| Baseline 2: matched organisations without the signal | 44% (527 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 0.97 (95% interval 0.89 to 1.06) |
| Lift over matched organisations | 0.83 (95% interval 0.77 to 0.90) |
| Lead time (signal to tender) | median 238.0 days; middle half 89.5 to 419.5; 90% at least 30 days ahead (n=731) |
| Real tenders in scope | 4084; caught 2127 (52%); missed 1957 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2019 | 30% (600) | 40% (1614 of 4084) | 0.92 |
| balanced | 365 | 2019 | 36% (731) | 52% (2127 of 4084) | 0.97 |
| wide | 730 | 1428 | 44% (627) | 66% (2696 of 4084) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2019 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.97 (95% interval 0.89 to 1.06) over a baseline of 37%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.83 (95% interval 0.77 to 0.90) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 238.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-21: before 35% (499 of 1416), after 38% (232 of 603)

## Leakage
- Signals with any linked tender: 953. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2435.

## Out of time
- cut 2023-11-21: before 35% (499 of 1416), after 38% (232 of 603). Holds.

## Organisations
- 2014 organisations in the signals, 1637 found as buyers in the corpus (1181 exact name, 390 by name inside name, 66 by key words, 0 by national id); 377 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-06: Stadt Passau; Abteilung Brand- und Katastrophenschutz, fire engines (award notice of 2010-05-06, CPV 34144213). [source](https://ted.europa.eu/en/notice/-/detail/134291-2010)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2023-05-06.  
  **Happened** 2021-08-03, 89 days later: Stadt Passau, Beschaffung eines Kleinalarmfahrzeuges (KlaF) Pumpe für die Freiwillige Feuerwehr Passau. [ted:393272-2021](https://ted.europa.eu/en/notice/-/detail/393272-2021)
- **Saw** 2021-07-14: Statutární město Brno; Městská část Brno-Slatina, fire engines (award notice of 2010-07-14, CPV 34144212). [source](https://ted.europa.eu/en/notice/-/detail/211592-2010)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2023-07-14.  
  **Happened** 2022-03-09, 238 days later: Statutární město Brno, Nákup 2 ks požárních automobilů CAS 30 s příslušenstvím. [ted:123887-2022](https://ted.europa.eu/en/notice/-/detail/123887-2022)
- **Saw** 2024-01-10: Stadt Friedberg, Fahrgestell (award notice of 2013-01-09, CPV 34144210). [source](https://ted.europa.eu/en/notice/-/detail/8594-2013)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2026-01-09.  
  **Happened** 2024-02-09, 30 days later: Interkommunales Vergabezentrum der Stadt Bad Vilbel im Auftrag des Magistrats der Stadt Friedberg, Staffellöschfahrzeug -StLF 20- für die FFW Friedberg-Ockstadt. [ted:85163-2024](https://ted.europa.eu/en/notice/-/detail/85163-2024)
- **Saw** 2024-05-29: Große Kreisstadt Öhringen, Fahrgestell für LF-KatS (award notice of 2013-05-29, CPV 34144213). [source](https://ted.europa.eu/en/notice/-/detail/178161-2013)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2026-05-29.  
  **Happened** 2026-02-19, 631 days later: Große Kreisstadt Öhringen -Stadtbauamt-, Freiwillige Feuerwehr Öhringen, Abteilung Mitte - Beschaffung eines Vorausrüstwagen (VRW). [ted:118246-2026](https://ted.europa.eu/en/notice/-/detail/118246-2026)
- **Saw** 2024-06-17: Komenda Powiatowa Państwowej Straży Pożarnej w Opolu Lubelskim, fire engines (award notice of 2013-06-17, CPV 34144210). [source](https://ted.europa.eu/en/notice/-/detail/199718-2013)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 12th anniversary of that award. Window closes 2026-06-17.  
  **Happened** 2025-08-08, 417 days later: KOMENDA POWIATOWA PAŃSTWOWEJ STRAŻY POŻARNEJ, DOSTAWA SAMOCHODU GAŚNICZEGO – CIĄGNIKA SIODŁOWEGO Z NACZEPĄ CYSTERNĄ DO  WODY. [ted:522068-2025](https://ted.europa.eu/en/notice/-/detail/522068-2025)

Signals with no tender (false alarms): 2021-01-04 Stadt Essen; der Oberbürgermeister; Feuerwehr; 2022-04-06 Stadt Lebach; 2023-09-28 Stadt Mittweida; Stadtverwaltung.
Tenders with no signal (misses): [ted:826175-2026](https://ted.europa.eu/en/notice/-/detail/826175-2026) 2026-11-27; [ted:820554-2026](https://ted.europa.eu/en/notice/-/detail/820554-2026) 2026-11-26; [ted:824439-2026](https://ted.europa.eu/en/notice/-/detail/824439-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
