# DEAD: Asset age from the buyer's own past award: CT, MRI and radiotherapy units, 5 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 5 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.87, interval 0.72 to 1.04, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 966 in the file, 921 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 185 of 921 (95% interval 18% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 20%; n=866) |
| Baseline 2: matched organisations without the signal | 22% (479 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 0.87 (95% interval 0.72 to 1.04) |
| Lift over matched organisations | 0.90 (95% interval 0.75 to 1.07) |
| Lead time (signal to tender) | median 273.0 days; middle half 63.0 to 432.0; 86% at least 30 days ahead (n=185) |
| Real tenders in scope | 1404; caught 487 (35%); missed 917 |
| Of those in Viran's dataset | 18 in scope, 4 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 921 | 17% (160) | 27% (384 of 1404) | 0.90 |
| balanced | 365 | 921 | 20% (185) | 35% (487 of 1404) | 0.87 |
| wide | 730 | 673 | 25% (167) | 47% (665 of 1404) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 921 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.87 (95% interval 0.72 to 1.04) over a baseline of 23%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.90 (95% interval 0.75 to 1.07) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 273.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 21% (139 of 673), after 19% (46 of 248)

## Leakage
- Signals with any linked tender: 238. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 966.

## Out of time
- cut 2023-07-02: before 21% (139 of 673), after 19% (46 of 248). Does not hold.

## Organisations
- 787 organisations in the signals, 746 found as buyers in the corpus (669 exact name, 54 by name inside name, 23 by key words, 0 by national id); 41 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: Charité – Universitätsmedizin Berlin, Volumen-CT (AL 37/17) (award notice of 2018-07-01, CPV 33115100). [source](https://ted.europa.eu/en/notice/-/detail/36725-2018)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-09-02, 63 days later: Charité Universitätsmedizin Berlin, Micro CT-System. [ted:476266-2022](https://ted.europa.eu/en/notice/-/detail/476266-2022)
- **Saw** 2022-07-01: Uniwersytecki Szpital Dziecięcy w Lublinie, Dostawa tomografu komputerowego wraz z adaptacją pomieszczeń (award notice of 2018-07-01, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/65077-2018)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2023-09-06, 432 days later: Uniwersytecki Szpital Dziecięcy w Lublinie, 94.23 Postępowanie o udzielenie zamówienia publicznego  w trybie przetargu nieograniczonego na zakup i dostawę tomografu komputerowego. [ted:536596-2023](https://ted.europa.eu/en/notice/-/detail/536596-2023)
- **Saw** 2022-07-01: Centrum Onkologii - Instytut im. Marii Skłodowskiej-Curie, Pakiet nr 1 (award notice of 2018-07-01, CPV 33151400). [source](https://ted.europa.eu/en/notice/-/detail/148622-2018)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-07-22, 21 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie – Państwowy Instytut Badawczy Oddział w Gliwicach, Sukcesywne dostawy wykrojów termoplastycznych do stabilizacji pacjentów i bolusów stosowanych w radioterapii dla NIO-PIB Oddziału w Gliwicach. [ted:397712-2022](https://ted.europa.eu/en/notice/-/detail/397712-2022)
- **Saw** 2024-07-01: Region Västerbotten, Buckyapparat (award notice of 2020-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/326104-2020)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-03-31, 273 days later: Region Västerbotten, Systemstöd för trombektomi- och trombolysbeslut. [ted:204333-2025](https://ted.europa.eu/en/notice/-/detail/204333-2025)
- **Saw** 2024-07-01: Samodzielny Publiczny Zespół Opieki Zdrowotnej w Turku, Dostawa tomografu komputerowego wraz z adaptacją pomieszczeń na pracownie tomografii komputerowej na potrzeby Samodzielnego Publicznego Zespołu Opieki Zdrowotne (award notice of 2020-07-01, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/516646-2020)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2026-02-11, 590 days later: Zespół Opieki Zdrowotnej, Dostawa aparatury medycznej wraz z adaptacją pomieszczeń w ramach projektu "Podniesienie jakości i dostępności do świadczeń kardiologicznych poprzez wymianę aparatury i modernizację infrastruktury w Zespole Opieki Zdrowotnej w Końskich. [ted:99315-2026](https://ted.europa.eu/en/notice/-/detail/99315-2026)

Signals with no tender (false alarms): 2021-07-01 CHU Saint-Étienne; 2022-07-01 Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos; 2023-07-02 Institut de Recerca i Tecnologia Agroalimentàries (IRTA).
Tenders with no signal (misses): [ted:822025-2026](https://ted.europa.eu/en/notice/-/detail/822025-2026) 2026-11-26; [ted:818981-2026](https://ted.europa.eu/en/notice/-/detail/818981-2026) 2026-11-25; [ted:807299-2026](https://ted.europa.eu/en/notice/-/detail/807299-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
