# PARTIAL: Poland: National Science Centre agreement numbers (UMO- plus registration number)

**Idea.** When the National Science Centre publishes the ranking list of funded projects, each project has a registration number; universities and institutes quote it in the tenders they pay from the grant.
**Rule.** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its agreement number (UMO- followed by the registration number) within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Narodowe Centrum Nauki: ranking lists of projects qualified for funding, with one abstract per project

**Verdict: PARTIAL.** fails: hit rate (0.8%, 95% interval 0.6% to 1.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6344 in the file, 3827 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.8%: 32 of 3827 (95% interval 0.6% to 1.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 94%; n=2808) |
| Baseline 2: matched organisations without the signal | 87% (346 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.01 (95% interval 0.99 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.09 (95% interval 1.07 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 54 codes ever seen in a notice |
| Lead time (signal to tender) | median 273.5 days; middle half 198.8 to 438.2; 100% at least 30 days ahead (n=32) |
| Real tenders in scope | 260451; caught 54 (0.0%); missed 260397 |
| Of those in Viran's dataset | 747 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 5045 | 0.5% (26) | 0.0% (43 of 260451) | 1.00 |
| balanced | 730 | 3827 | 0.8% (32) | 0.0% (54 of 260451) | 1.01 |
| wide | 1095 | 3559 | 1.0% (35) | 0.0% (63 of 260451) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3827 scoreable signals (need 30)
- FAIL **hit rate**: 0.8%, 95% interval 0.6% to 1.2% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 52 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.99 to 1.02) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 273.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-06: before 0.8% (23 of 2733), after 0.8% (9 of 1094)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 54; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2022-12-06: before 0.8% (23 of 2733), after 0.8% (9 of 1094). Holds.

## Organisations
- 1178 organisations in the signals, 1117 found as buyers in the corpus (216 exact name, 869 by name inside name, 32 by key words, 0 by national id); 61 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-23: Uniwersytet Przyrodniczy we Wrocławiu, Wydział Przyrodniczo-Technologiczny, SONATA, panel NZ9: Krótka historia o wielkiej roli małego RNA w procesie regulacji kwitnienia łubinu białego (Lupinus albus L.) (UMO-2021/43/D/NZ9/00293). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2021-09-15okipi34a/streszczenia/536620-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its agreement number (UMO- followed by the registration number) within 1095 days. Window closes 2024-05-22.  
  **Happened** 2023-08-02, 436 days later: Uniwersytet Przyrodniczy we Wrocławiu, Przeprowadzenie usługi sekwencjonowania mRNA i small RNA na potrzeby realizacji badań w ramach realizacji projektów. [ted:469778-2023](https://ted.europa.eu/en/notice/-/detail/469778-2023)
- **Saw** 2022-12-06: Uniwersytet Gdański, Wydział Oceanografii i Geografii, OPUS, panel ST10: Wpływ procesów biogeochemicznych w osadach beztlenowych na morski system kwasowo-zasadowy na przykładzie Bałtyku (UMO-2022/45/B/ST10/00395). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2022-03-15-ako9z8/streszczenia/554184-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its agreement number (UMO- followed by the registration number) within 1095 days. Window closes 2024-12-05.  
  **Happened** 2024-04-09, 490 days later: Uniwersytet Gdański, Dostawa suszarki laboratoryjnej dla Wydziału Oceanografii i Geografii Uniwersytetu Gdańskiego. [ted:207466-2024](https://ted.europa.eu/en/notice/-/detail/207466-2024)
- **Saw** 2023-05-18: Uniwersytet Gdański, Wydział Prawa i Administracji, OPUS, panel HS5: Tsunami czy delikatny przypływ? Europejska myśl prawna w zderzeniu z francuskim Kodeksem handlowym z 1807 r. (UMO-2022/47/B/HS5/00879). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2022-09-15-opu8jisl/streszczenia/572073-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its agreement number (UMO- followed by the registration number) within 1095 days. Window closes 2025-05-17.  
  **Happened** 2023-10-30, 165 days later: Uniwersytet Gdański, Dostawa skanerów dla Wydziału Prawa i Administracji Uniwersytetu Gdańskiego. [ted:658503-2023](https://ted.europa.eu/en/notice/-/detail/658503-2023)
- **Saw** 2024-05-24: Uniwersytet Opolski, SONATA, panel ST5: Odkrywanie pochodnych azapirenów jako strukturalnego izosteru pirenu: innowacyjne podejścia do syntezy i charakterystyki materiałów funkcjonalnych w kierunku wydajnych fluoroforów a także emiterów świa (UMO-2023/51/D/ST5/00369). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2023-09-15-akizood8c/streszczenia/601944-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its agreement number (UMO- followed by the registration number) within 1095 days. Window closes 2026-05-24.  
  **Happened** 2025-02-21, 273 days later: Uniwersytet Opolski, Zakup i dostawa wagi analitycznej na potrzeby Wydziału Chemii i Farmacji Uniwersytetu Opolskiego. [ted:119238-2025](https://ted.europa.eu/en/notice/-/detail/119238-2025)
- **Saw** 2024-05-24: Uniwersytet Wrocławski, Wydział Chemii, OPUS, panel ST4: Metaloorganiczne (Fe, Ru, Ir, Os) fosfo-induktory ferroptozy lekoopornych komórek nowotworowych (UMO-2023/51/B/ST4/00355). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2023-09-15-akizood8c/streszczenia/603805-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its agreement number (UMO- followed by the registration number) within 1095 days. Window closes 2026-05-24.  
  **Happened** 2024-12-05, 195 days later: Uniwersytet Wrocławski, Dostawa i instalacja systemu chromatografii cieczowej HPLC-DAD. [ted:744028-2024](https://ted.europa.eu/en/notice/-/detail/744028-2024)

Signals with no tender (false alarms): 2021-05-20 Instytut Chemii Organicznej Polskiej Akademii Nauk (UMO-2020/39/I/ST4/00405); 2021-11-26 Akademia Pedagogiki Specjalnej im. Marii Grzegorzewskiej (UMO-2021/41/B/HS2/01036); 2022-12-06 Uniwersytet Warszawski, Wydział Matematyki, Informatyki i Mechaniki (UMO-2022/45/N/ST1/03900).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
