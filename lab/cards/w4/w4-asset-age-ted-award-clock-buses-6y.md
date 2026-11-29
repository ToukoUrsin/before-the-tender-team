# DEAD: Asset age from the buyer's own past award: buses, 6 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 6 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.85 to 1.03, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1412 in the file, 1199 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 488 of 1199 (95% interval 38% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 41%; n=1118) |
| Baseline 2: matched organisations without the signal | 48% (490 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 0.93 (95% interval 0.85 to 1.03) |
| Lift over matched organisations | 0.85 (95% interval 0.78 to 0.93) |
| Lead time (signal to tender) | median 231.5 days; middle half 99.5 to 429.2; 92% at least 30 days ahead (n=488) |
| Real tenders in scope | 2249; caught 1134 (50%); missed 1115 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1199 | 35% (421) | 39% (869 of 2249) | 0.96 |
| balanced | 365 | 1199 | 41% (488) | 50% (1134 of 2249) | 0.93 |
| wide | 730 | 907 | 50% (451) | 66% (1493 of 2249) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1199 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 38% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.85 to 1.03) over a baseline of 44%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.85 (95% interval 0.78 to 0.93) over a baseline of 48%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 41% (372 of 907), after 40% (116 of 292)

## Leakage
- Signals with any linked tender: 617. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1412.

## Out of time
- cut 2023-07-02: before 41% (372 of 907), after 40% (116 of 292). Does not hold.

## Organisations
- 1075 organisations in the signals, 901 found as buyers in the corpus (778 exact name, 90 by name inside name, 33 by key words, 0 by national id); 174 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-13: Regionalverkehr Main-Kinzig GmbH, buses (award notice of 2016-06-13, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/206508-2016)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2023-06-13.  
  **Happened** 2023-01-27, 593 days later: Regionalverkehr Main-Kinzig GmbH, Beschaffung von E-Bussen. [ted:51834-2023](https://ted.europa.eu/en/notice/-/detail/51834-2023)
- **Saw** 2022-07-01: Omnibus Verkehrs Gesellschaft mbH, buses (award notice of 2017-07-01, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/209603-2017)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2023-02-17, 231 days later: Omnibus Verkehrs Gesellschaft mbH, Kauf von zwei bis drei Niederflur-Linienbussen. [ted:101168-2023](https://ted.europa.eu/en/notice/-/detail/101168-2023)
- **Saw** 2022-07-01: Società Vicentina Trasporti a r.l., Fornitura e manutenzione assicurata "full service" di autobus di classe I versione urbana. CIG 7245172911. (award notice of 2017-07-01, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/516810-2017)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-10-07, 98 days later: SOCIETA' VICENTINA TRASPORTI A R.L., Fornitura di n.10 autobus con alimentazione metano CNG, nuovi di fabbrica, di ultima generazione, di classe II a pianale ribassato secondo la direttiva 2007/46 CE, di lunghezza compresa tra 17.800 mm. [ted:550879-2022](https://ted.europa.eu/en/notice/-/detail/550879-2022)
- **Saw** 2022-07-01: Stadtbus Ingolstadt GmbH, buses (award notice of 2017-07-01, CPV 34121200). [source](https://ted.europa.eu/en/notice/-/detail/228749-2017)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-08-03, 33 days later: Stadtbus Ingolstadt GmbH, Beschaffung von batterieelektrischen Niederflur-Bussen. [ted:424991-2022](https://ted.europa.eu/en/notice/-/detail/424991-2022)
- **Saw** 2023-07-02: Nahverkehr GmbH Elbe-Elster, buses (award notice of 2018-07-01, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/335446-2018)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2024-09-03, 429 days later: Nahverkehr GmbH Elbe-Elster, LOS 1 Lieferung von 6 Neufahrzeugen 12m Überland-Linienomnibusse Klasse 2 mit Niederflurbereich in Ausführung Low-Entry gemäß Lastenheft. [ted:526142-2024](https://ted.europa.eu/en/notice/-/detail/526142-2024)

Signals with no tender (false alarms): 2021-01-05 Ayuntamiento de Valladolid; 2022-07-01 Omnibusreisen Baumeister-Knese GmbH & Co.KG; 2023-07-02 Fraport AG.
Tenders with no signal (misses): [ted:825325-2026](https://ted.europa.eu/en/notice/-/detail/825325-2026) 2026-11-27; [ted:826774-2026](https://ted.europa.eu/en/notice/-/detail/826774-2026) 2026-11-27; [ted:821901-2026](https://ted.europa.eu/en/notice/-/detail/821901-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
