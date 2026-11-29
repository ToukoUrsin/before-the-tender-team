# PARTIAL: Contract end date, and the same object comes back

**Idea.** An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.
**Rule.** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.33 (95% interval 1.31 to 1.35) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 124281 in the file, 56455 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 20494 of 56455 (95% interval 36% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 36%; n=52187) |
| Baseline 2: matched organisations without the signal | 0.4% (10065 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.33 (95% interval 1.31 to 1.35) |
| Lift over matched organisations | 84.44 (95% interval 74.45 to 95.78) |
| Lead time (signal to tender) | median 241.0 days; middle half 95.0 to 309.0; 87% at least 30 days ahead (n=20494) |
| Real tenders in scope | 914834; caught 41349 (4.5%); missed 873485 |
| Of those in Viran's dataset | 7455 in scope, 313 caught |

## What to tune: which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["no renewal"] | 14138 | 39% (5480) | 1.0% (8903 of 914834) | 1.37 |
| balanced | ["no renewal", "not stated"] | 56455 | 36% (20494) | 4.5% (41349 of 914834) | 1.33 |
| wide | ["no renewal", "not stated", "renewals allowed"] | 65416 | 33% (21355) | 4.7% (43207 of 914834) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 56455 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 36% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.33 (95% interval 1.31 to 1.35) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 84.44 (95% interval 74.45 to 95.78) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 241.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-11: before 38% (15007 of 39578), after 33% (5487 of 16877)

## Leakage
- Signals with any linked tender: 51183. Tender on or before the signal (and none after): 15802. Same procedure as the signal: 614. Share not ahead: 1.0%.
- Hits inside 7 days: 649 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 124281.

## Out of time
- cut 2025-04-11: before 38% (15007 of 39578), after 33% (5487 of 16877). Holds.

## Organisations
- 23393 organisations in the signals, 23392 found as buyers in the corpus (23392 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-15: Uniwersytecki Szpital Kliniczny w Poznaniu, Award notice: Wyroby medyczne jednorazowego użytku - akcesoria do urządzenia Mammotom revolve, Encor Enspire oraz Medard Centargo. Term 12 months, ends 2025-07-29; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/421194-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2025-10-27.  
  **Happened** 2024-08-05, 21 days later: Uniwersytecki Szpital Kliniczny w Poznaniu, Wyroby medyczne jednorazowego użytku wraz z dzierżawami - Kardiologia. [ted:468235-2024](https://ted.europa.eu/en/notice/-/detail/468235-2024)
- **Saw** 2024-08-22: Szpitale Pomorskie Sp. z o.o., Award notice: Sukcesywne dostawy materiałów medycznych do Szpitali Pomorskich Sp. z o.o.. Term 24 months, ends 2026-06-22; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/503405-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-09-20.  
  **Happened** 2025-11-24, 459 days later: Szpitale Pomorskie Sp. z o.o., SUKCESYWNE DOSTAWY MATERIAŁÓW SZEWNYCH, SIATEK PRZEPUKLINOWYCH I INNYCH WYROBÓW MEDYCZNYCH DO SZPITALI POMORSKICH SP. Z O.O.. [ted:779017-2025](https://ted.europa.eu/en/notice/-/detail/779017-2025)
- **Saw** 2024-11-19: "Zakład Gospodarki Odpadami" Spółka Akcyjna, Award notice: SPRZEDAŻ ENERGII ELEKTRYCZNEJ DLA  ZAKŁADU GOSPODARKI ODPADAMI S.A. W BIELSKU-BIAŁEJ WRAZ Z ODKUPEM WYPRODUKOWANEJ ENERG. Term 12 months, ends 2025-11-15; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/705422-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-02-13.  
  **Happened** 2025-09-24, 309 days later: "Zakład Gospodarki Odpadami" Spółka Akcyjna, SPRZEDAŻ ENERGII ELEKTRYCZNEJ DLA  ZAKŁADU GOSPODARKI ODPADAMI S.A. W BIELSKU-BIAŁEJ WRAZ Z ODKUPEM WYPRODUKOWANEJ ENERGII ELEKTRYCZNEJ 
(WPROWADZONEJ DO SIECI).. [ted:625389-2025](https://ted.europa.eu/en/notice/-/detail/625389-2025)
- **Saw** 2024-12-24: Szpital Powiatowy w Wodzisławiu Śląskim, Award notice: Dostawa produktów leczniczych, płynów infuzyjnych, preparatów do żywienia dojelitowego i pozajelitowego. Term 12 months, ends 2025-12-31; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/792045-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-03-31.  
  **Happened** 2025-08-22, 241 days later: Szpital Powiatowy w Wodzisławiu Śląskim, Dostawa leków, płynów infuzyjnych, preparatów do żywienia dojelitowego i pozajelitowego. [ted:550065-2025](https://ted.europa.eu/en/notice/-/detail/550065-2025)
- **Saw** 2025-06-02: 2. Regionalna Baza Logistyczna, Award notice: Dostawa części zamiennych do pojazdów kołowych. Term 9 months, ends 2025-11-28; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/350503-2025)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-02-26.  
  **Happened** 2025-09-05, 95 days later: 2. Regionalna Baza Logistyczna, Dostawa części zamiennych do pojazdów kołowych. [ted:581317-2025](https://ted.europa.eu/en/notice/-/detail/581317-2025)

Signals with no tender (false alarms): 2023-06-08 Eesti Energia AS; 2024-09-05 Technische Betriebe Rheine; 2025-04-02 INSPECTORATUL GENERAL AL POLITIEI ROMANE.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824552-2026](https://ted.europa.eu/en/notice/-/detail/824552-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
