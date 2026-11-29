# DEAD: Asset age from the buyer's own past award: servers, storage and HPC systems, 3 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 3 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 3th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.67, interval 0.63 to 0.71, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2209 in the file, 2185 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 876 of 2185 (95% interval 38% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 60% (organisation level; after the signal: 40%; n=2052) |
| Baseline 2: matched organisations without the signal | 31% (967 control organisations) |
| Same organisations, same length of time just before the signal | 57% |
| Lift over random days | 0.67 (95% interval 0.63 to 0.71) |
| Lift over matched organisations | 1.30 (95% interval 1.20 to 1.41) |
| Lead time (signal to tender) | median 177.5 days; middle half 57.0 to 410.2; 85% at least 30 days ahead (n=876) |
| Real tenders in scope | 6351; caught 2516 (40%); missed 3835 |
| Of those in Viran's dataset | 52 in scope, 4 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2185 | 35% (768) | 31% (1959 of 6351) | 0.73 |
| balanced | 365 | 2185 | 40% (876) | 40% (2516 of 6351) | 0.67 |
| wide | 730 | 1546 | 49% (752) | 53% (3370 of 6351) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2185 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 38% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.67 (95% interval 0.63 to 0.71) over a baseline of 60%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.30 (95% interval 1.20 to 1.41) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 177.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 40% (625 of 1546), after 39% (251 of 639)

## Leakage
- Signals with any linked tender: 1094. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 32 (3.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2209.

## Out of time
- cut 2023-07-02: before 40% (625 of 1546), after 39% (251 of 639). Does not hold.

## Organisations
- 1568 organisations in the signals, 1546 found as buyers in the corpus (1454 exact name, 82 by name inside name, 10 by key words, 0 by national id); 22 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Centrum Informatyki Resortu Finansów, Rozbudowa infrastruktury w CIRF na potrzeby projektu VAT Out część II – macierze (award notice of 2019-07-01, CPV 30233000). [source](https://ted.europa.eu/en/notice/-/detail/485912-2019)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 3th anniversary of that award. Window closes 2023-07-01.  
  **Happened** 2021-08-27, 57 days later: Centrum Informatyki Resortu Finansów, Rozbudowa infrastruktury Centrum Informatyki Resortu Finansów- dostawa macierzy dyskowych i dysków twardych. [ted:432913-2021](https://ted.europa.eu/en/notice/-/detail/432913-2021)
- **Saw** 2021-07-01: Universität Bielefeld, CISCO Server B200M5 (award notice of 2019-07-01, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/52605-2019)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 3th anniversary of that award. Window closes 2023-07-01.  
  **Happened** 2023-02-13, 592 days later: Universität Bielefeld, Loadbalancer. [ted:89981-2023](https://ted.europa.eu/en/notice/-/detail/89981-2023)
- **Saw** 2022-07-01: Skarb Państwa – Główny Inspektorat Transportu Drogowego, Zakup infrastruktury serwerowej na potrzeby Krajowego Rejestru Elektronicznego Przedsiębiorców Transportu Drogowego (award notice of 2020-07-01, CPV 30233141). [source](https://ted.europa.eu/en/notice/-/detail/466266-2020)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 3th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-07-20, 19 days later: SKARB PAŃSTWA - GŁÓWNY INSPEKTORAT TRANSPORTU DROGOWEGO, Rozbudowa infrastruktury serwerowej na potrzeby Głównego Inspektoratu Transportu Drogowego oraz zapewnienie wsparcia producentów do infrastruktury serwerowej. [ted:393910-2022](https://ted.europa.eu/en/notice/-/detail/393910-2022)
- **Saw** 2024-07-01: Uniwersytet Marii Curie-Skłodowskiej w Lublinie, Dostawa serwerów (award notice of 2022-07-01, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/617269-2022)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 3th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-12-24, 176 days later: Uniwersytet Marii Curie-Skłodowskiej, Dostawa serwera do systemu EZD wraz z licencją i wsparciem.. [ted:793348-2024](https://ted.europa.eu/en/notice/-/detail/793348-2024)
- **Saw** 2024-07-01: Universität Bremen - Zentraler Einkauf, Rechencluster (award notice of 2022-07-01, CPV 30211100). [source](https://ted.europa.eu/en/notice/-/detail/398697-2022)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 3th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-08-14, 409 days later: Universität Bremen, Biosignals-Hub. [ted:532812-2025](https://ted.europa.eu/en/notice/-/detail/532812-2025)

Signals with no tender (false alarms): 2021-07-01 Servicio Andaluz de Salud; Servicios Centrales; 2022-07-01 Oberfinanzdirektion Karlsruhe – LZfD; 2023-07-02 IN.VA. S.p.A. - Centrale Unica di Committenza Regionale per servizi e forniture.
Tenders with no signal (misses): [ted:824939-2026](https://ted.europa.eu/en/notice/-/detail/824939-2026) 2026-11-27; [ted:825439-2026](https://ted.europa.eu/en/notice/-/detail/825439-2026) 2026-11-27; [ted:820770-2026](https://ted.europa.eu/en/notice/-/detail/820770-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
