# DEAD: Asset age from the buyer's own past award: servers, storage and HPC systems, 8 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 8 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.03, interval 0.92 to 1.15, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1510 in the file, 1375 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 471 of 1375 (95% interval 32% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 34%; n=1167) |
| Baseline 2: matched organisations without the signal | 31% (888 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.03 (95% interval 0.92 to 1.15) |
| Lift over matched organisations | 1.12 (95% interval 1.00 to 1.25) |
| Lead time (signal to tender) | median 231.0 days; middle half 73.5 to 401.5; 89% at least 30 days ahead (n=471) |
| Real tenders in scope | 4127; caught 1464 (35%); missed 2663 |
| Of those in Viran's dataset | 37 in scope, 1 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1375 | 30% (408) | 28% (1157 of 4127) | 1.02 |
| balanced | 365 | 1375 | 34% (471) | 35% (1464 of 4127) | 1.03 |
| wide | 730 | 999 | 39% (386) | 47% (1959 of 4127) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1375 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 32% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.03 (95% interval 0.92 to 1.15) over a baseline of 33%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.12 (95% interval 1.00 to 1.25) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-25: before 33% (318 of 963), after 37% (153 of 412)

## Leakage
- Signals with any linked tender: 573. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1510.

## Out of time
- cut 2023-10-25: before 33% (318 of 963), after 37% (153 of 412). Holds.

## Organisations
- 1105 organisations in the signals, 1001 found as buyers in the corpus (816 exact name, 133 by name inside name, 52 by key words, 0 by national id); 104 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-07: Westdeutscher Rundfunk Köln (WDR); Anstalt des öffentlichen Rechts, servers, storage and HPC systems (award notice of 2014-03-07, CPV 30233100). [source](https://ted.europa.eu/en/notice/-/detail/81569-2014)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-03-07.  
  **Happened** 2022-10-19, 591 days later: Deutsche Welle, Standort Bonn, Beschaffung von HPE Systemen inklusive Wartung und Zubehör. [ted:574454-2022](https://ted.europa.eu/en/notice/-/detail/574454-2022)
- **Saw** 2021-07-03: Suma Gestión Tributaria Diputación de Alicante, servers, storage and HPC systems (award notice of 2014-07-03, CPV 30233132). [source](https://ted.europa.eu/en/notice/-/detail/228695-2014)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-07-03.  
  **Happened** 2022-08-08, 401 days later: Dirección de Suma Gestión Tributaria. Diputación de Alicante, Suministro y servicios para la renovación del sistema de almacenamiento de datos de SUMA. Gestión Tributaria. Diputación de Alicante.. [ted:431424-2022](https://ted.europa.eu/en/notice/-/detail/431424-2022)
- **Saw** 2021-09-29: Narodowy Fundusz Zdrowia Śląski Oddział Wojewódzki, servers, storage and HPC systems (award notice of 2014-09-29, CPV 30233141). [source](https://ted.europa.eu/en/notice/-/detail/333583-2014)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-09-29.  
  **Happened** 2022-05-18, 231 days later: Narodowy Fundusz Zdrowia Śląski Oddział Wojewódzki, Dostawa macierzy do centrum podstawowego. [ted:264498-2022](https://ted.europa.eu/en/notice/-/detail/264498-2022)
- **Saw** 2021-10-02: Beschaffungsamt des BMI, servers, storage and HPC systems (award notice of 2014-10-02, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/338816-2014)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-10-02.  
  **Happened** 2021-12-14, 73 days later: Bundesrepublik Deutschland, vertreten durch das Beschaffungsamt des BMI, TrueNAS Storage. [ted:637297-2021](https://ted.europa.eu/en/notice/-/detail/637297-2021)
- **Saw** 2022-07-28: Masarykova univerzita; Středoevropský technologický institut (CEITEC), servers, storage and HPC systems (award notice of 2015-07-28, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/267681-2015)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2024-07-27.  
  **Happened** 2022-08-26, 29 days later: Masarykova univerzita, Rozšíření kapacity datového úložiště. [ted:464008-2022](https://ted.europa.eu/en/notice/-/detail/464008-2022)

Signals with no tender (false alarms): 2021-01-07 SURFmarket; 2022-05-12 Ministerstwo Spraw Wewnętrznych; 2023-08-23 Polizeiverwaltungsamt; Logistikzentrum.
Tenders with no signal (misses): [ted:824939-2026](https://ted.europa.eu/en/notice/-/detail/824939-2026) 2026-11-27; [ted:825439-2026](https://ted.europa.eu/en/notice/-/detail/825439-2026) 2026-11-27; [ted:826477-2026](https://ted.europa.eu/en/notice/-/detail/826477-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
