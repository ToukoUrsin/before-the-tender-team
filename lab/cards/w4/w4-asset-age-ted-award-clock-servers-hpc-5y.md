# DEAD: Asset age from the buyer's own past award: servers, storage and HPC systems, 5 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 5 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.95, interval 0.88 to 1.04, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1849 in the file, 1780 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 691 of 1780 (95% interval 37% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 38%; n=1677) |
| Baseline 2: matched organisations without the signal | 31% (931 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 0.95 (95% interval 0.88 to 1.04) |
| Lift over matched organisations | 1.26 (95% interval 1.15 to 1.38) |
| Lead time (signal to tender) | median 211.0 days; middle half 65.0 to 410.5; 87% at least 30 days ahead (n=691) |
| Real tenders in scope | 4972; caught 2014 (41%); missed 2958 |
| Of those in Viran's dataset | 56 in scope, 7 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1780 | 34% (611) | 32% (1596 of 4972) | 0.95 |
| balanced | 365 | 1780 | 39% (691) | 41% (2014 of 4972) | 0.95 |
| wide | 730 | 1265 | 46% (580) | 55% (2719 of 4972) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1780 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 37% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.95 (95% interval 0.88 to 1.04) over a baseline of 40%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.26 (95% interval 1.15 to 1.38) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 211.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 38% (485 of 1265), after 40% (206 of 515)

## Leakage
- Signals with any linked tender: 857. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 23 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1849.

## Out of time
- cut 2023-07-02: before 38% (485 of 1265), after 40% (206 of 515). Does not hold.

## Organisations
- 1336 organisations in the signals, 1279 found as buyers in the corpus (1145 exact name, 107 by name inside name, 27 by key words, 0 by national id); 57 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: České vysoké učení technické v Praze, Fakulta strojní, Příslušenství k počítačům pro FS (2) (award notice of 2018-07-01, CPV 30233141). [source](https://ted.europa.eu/en/notice/-/detail/424529-2018)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2024-02-13, 592 days later: České vysoké učení technické v Praze, Dynamický nákupní systém – dodávky AV a IT zařízení. [ted:92391-2024](https://ted.europa.eu/en/notice/-/detail/92391-2024)
- **Saw** 2023-07-02: Politechnika Częstochowska, Dostawa, instalacja i konfiguracja serwera obliczeniowego dla Politechniki Częstochowskiej w ramach programu ,,Regionalna Inicjatywa Doskonałości" (award notice of 2019-07-01, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/334971-2019)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2023-07-25, 23 days later: Politechnika Częstochowska, Dostawa  serwerów (2 szt.) oraz oprogramowania do wirtualizacji w ramach projektu "Zintegrowany Program Rozwoju Politechniki Częstochowskiej" POWR.03.05.00-00-Z008/18. [ted:450596-2023](https://ted.europa.eu/en/notice/-/detail/450596-2023)
- **Saw** 2024-07-01: Centrum e-Zdrowia, servers, storage and HPC systems (award notice of 2020-07-01, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/512914-2020)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-01-28, 211 days later: Centrum e-Zdrowia, Dostawa serwerów. [ted:59353-2025](https://ted.europa.eu/en/notice/-/detail/59353-2025)
- **Saw** 2024-07-01: PKP Polskie Linie Kolejowe S.A., Modernizacja infrastruktury serwerowej SAP HANA dla systemu SAP HCM w PKP PLK S.A. (award notice of 2020-07-01, CPV 48820000). [source](https://ted.europa.eu/en/notice/-/detail/3825-2020)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-09-04, 65 days later: PKP Polskie Linie Kolejowe S.A., Zaprojektowanie (w zakresie branży srk) i kompleksowe wykonanie robót budowlanych na linii kolejowej nr 622 na odcinku H Szczyrzyc — Tymbark w ramach Projektu pn.: „Budowa nowej linii kolejowej Podłęże - Szczyrzyc - Tymbark/Mszana Dolna oraz modernizacja istniejącej linii kolejowej nr 104 Chabówka - Nowy Sącz - Etap II”. [ted:530403-2024](https://ted.europa.eu/en/notice/-/detail/530403-2024)
- **Saw** 2024-07-01: Ministarstvo vanjskih i europskih poslova, Uređaj za centralnu pohranu podataka (award notice of 2020-07-01, CPV 30233141). [source](https://ted.europa.eu/en/notice/-/detail/604289-2020)  
  **Predicted** If a buyer's TED award notice shows it bought servers, storage and HPC systems, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-08-11, 406 days later: REPUBLIKA HRVATSKA MINISTARSTVO VANJSKIH I EUROPSKIH POSLOVA, Uređaj za centralnu pohranu podataka. [ted:525654-2025](https://ted.europa.eu/en/notice/-/detail/525654-2025)

Signals with no tender (false alarms): 2021-07-01 Lesy České republiky, s.p.; 2022-07-01 Ministerstwo Rodziny, Pracy i Polityki Społecznej; 2023-07-02 Institut klinické a experimentální medicíny.
Tenders with no signal (misses): [ted:824939-2026](https://ted.europa.eu/en/notice/-/detail/824939-2026) 2026-11-27; [ted:825439-2026](https://ted.europa.eu/en/notice/-/detail/825439-2026) 2026-11-27; [ted:820770-2026](https://ted.europa.eu/en/notice/-/detail/820770-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
