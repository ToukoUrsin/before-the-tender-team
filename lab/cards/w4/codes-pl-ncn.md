# PARTIAL: Poland: National Science Centre project registration numbers

**Idea.** When the National Science Centre publishes the ranking list of funded projects, each project has a registration number; universities and institutes quote it in the tenders they pay from the grant.
**Rule.** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its registration number within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Narodowe Centrum Nauki: ranking lists of projects qualified for funding, with one abstract per project

**Verdict: PARTIAL.** fails: hit rate (0.7%, 95% interval 0.4% to 1.0% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6344 in the file, 3827 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.7%: 25 of 3827 (95% interval 0.4% to 1.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 94%; n=2808) |
| Baseline 2: matched organisations without the signal | 87% (346 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.01 (95% interval 1.00 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.09 (95% interval 1.07 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 49 codes ever seen in a notice |
| Lead time (signal to tender) | median 214.0 days; middle half 172.0 to 459.0; 100% at least 30 days ahead (n=25) |
| Real tenders in scope | 260451; caught 48 (0.0%); missed 260403 |
| Of those in Viran's dataset | 747 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 5045 | 0.5% (24) | 0.0% (40 of 260451) | 1.00 |
| balanced | 730 | 3827 | 0.7% (25) | 0.0% (48 of 260451) | 1.01 |
| wide | 1095 | 3559 | 0.8% (27) | 0.0% (57 of 260451) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3827 scoreable signals (need 30)
- FAIL **hit rate**: 0.7%, 95% interval 0.4% to 1.0% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 43 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.00 to 1.02) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 214.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-06: before 0.6% (17 of 2733), after 0.7% (8 of 1094)

## Leakage
- Signals with any linked tender: 43. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 49; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2022-12-06: before 0.6% (17 of 2733), after 0.7% (8 of 1094). Holds.

## Organisations
- 1178 organisations in the signals, 1117 found as buyers in the corpus (216 exact name, 869 by name inside name, 32 by key words, 0 by national id); 61 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-26: Uniwersytet Gdański, Wydział ChemiiKonsorcjum: 1. Uniwersytet Gdański; Wydział Chemii; 2. Politechnika Gdańska; Wydział Chemiczny;, OPUS, panel ST4: Rola cieczy jonowych w fotokonwersji CO2 (2021/41/B/ST4/00849). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2021-03-15bhga1/streszczenia/520475-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its registration number within 1095 days. Window closes 2023-11-26.  
  **Happened** 2022-05-17, 172 days later: Uniwersytet Gdański, Dostawa analizatora sorpcji metodą wolumetryczną dla Wydziału Chemii Uniwersytetu Gdańskiego.. [ted:261838-2022](https://ted.europa.eu/en/notice/-/detail/261838-2022)
- **Saw** 2022-12-06: Sieć Badawcza ŁUKASIEWICZ - PORT Polski Ośrodek Rozwoju Technologii, OPUS, panel NZ3: Funkcje białka Amotl2 w ośrodkowym układzie nerwowym (2022/45/B/NZ3/03688). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2022-03-15-ako9z8/streszczenia/555745-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its registration number within 1095 days. Window closes 2024-12-05.  
  **Happened** 2023-03-24, 108 days later: Sieć Badawcza ŁUKASIEWICZ - PORT Polski Ośrodek Rozwoju Technologii, Dostawa odczynników i materiałów zużywalnych z podziałem na 16 części na podstawie umowy ramowej dla Grupy Badawczej Synaptogenezy. [ted:178992-2023](https://ted.europa.eu/en/notice/-/detail/178992-2023)
- **Saw** 2023-05-18: Instytut Agrofizyki im. Bohdana Dobrzańskiego Polskiej Akademii Nauk, SONATA, panel ST10: Oznaczanie wpływu wilgotności i tekstury gleby na pochodzenie wody w kroplach rozbryzgu gleby z wykorzystaniem wody oznakowanej deuterem (2022/47/D/ST10/02480). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2022-09-15-opu8jisl/streszczenia/575219-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its registration number within 1095 days. Window closes 2025-05-17.  
  **Happened** 2023-12-18, 214 days later: Instytut Agrofizyki im. Bohdana Dobrzańskiego Polskiej Akademii Nauk, Dostawa zestawu składającego się z analizatora elementarnego oraz autosamplera do prób ciekłych dla spektrometru stosunku izotopów stabilnych Thermo Delta V Advantage na rzecz Instytutu Agrofizyki im. B. Dobrzańskiego PAN w Lublinie. [ted:766642-2023](https://ted.europa.eu/en/notice/-/detail/766642-2023)
- **Saw** 2023-11-23: Uniwersytet Warszawski, Wydział Biologii, OPUS, panel NZ3: INWADOPODIA W ZALEŻNEJ OD RECEPTORA AXL INWAZJI I LEKOOPORNOŚCI KOMÓREK NOWOTWOROWYCH (2023/49/B/NZ3/03704). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2023-03-14-opkit45wac/streszczenia/590634-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its registration number within 1095 days. Window closes 2025-11-22.  
  **Happened** 2025-07-29, 614 days later: Uniwersytet Warszawski, Zakup i dostawa mikroskopów, wirówki oraz naświetlarki dla Wydziału Biologii Uniwersytetu Warszawskiego. [ted:495019-2025](https://ted.europa.eu/en/notice/-/detail/495019-2025)
- **Saw** 2024-05-24: Instytut Agrofizyki im. Bohdana Dobrzańskiego Polskiej Akademii Nauk, OPUS, panel NZ9: Metabolizm jednokomórkowych glonów w obecności bakteryjnych egzopolimerów i ich potencjał biodegradacyjny/bioakumulacyjny nowo pojawiających się zanieczyszczeń środowiska. (2023/51/B/NZ9/02479). [source](https://www.ncn.gov.pl/sites/default/files/listy-rankingowe/2023-09-15-akizood8c/streszczenia/605638-pl.pdf)  
  **Predicted** If the National Science Centre puts a project on a published ranking list of funded projects, expect a tender notice quoting its registration number within 1095 days. Window closes 2026-05-24.  
  **Happened** 2025-08-26, 459 days later: INSTYTUT AGROFIZYKI IM.BOHDANA DOBRZAŃSKIEGO POLSKIEJ AKADEMII NAUK, Dostawa komory laminarnej II klasy bezpieczeństwa według katalogu ALPINA na rzecz Instytutu Agrofizyki im. B. Dobrzańskiego Polskiej Akademii Nauk 
w Lublinie. [ted:556383-2025](https://ted.europa.eu/en/notice/-/detail/556383-2025)

Signals with no tender (false alarms): 2021-05-20 Instytut Chemii Organicznej Polskiej Akademii Nauk (2020/39/I/ST4/00405); 2021-11-26 Akademia Pedagogiki Specjalnej im. Marii Grzegorzewskiej (2021/41/B/HS2/01036); 2022-12-06 Uniwersytet im. Adama Mickiewicza w Poznaniu, Wydział Fizyki (2022/45/B/ST9/00267).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
