# PARTIAL: Poland: hospital on the Ministry of Health list of grants for an angiograph (17 Oct 2024; National Programme of Cardiovascular Diseases) -> its own tender for an angiograph

**Idea.** The Polish Ministry of Health publishes the hospitals it pays to buy a named cardiology device under the National Programme of Cardiovascular Diseases 2022-2032; the hospital then has to tender for the device itself. One selection criterion for angiographs is the share of the hospital's angiographs built in 2016 or earlier.
**Rule.** If a hospital is on the Ministry of Health result list of grants for an angiograph, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Ministry of Health (gov.pl), device competitions of the National Programme of Cardiovascular Diseases: announcement of results with the list of selected hospitals (PDF attachment)

**Verdict: PARTIAL.** fails: lead time (median 20.0 days (need 30)); fails: holds after the cut date (cut 2024-10-17: before 94% (29 of 31), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 32 in the file, 31 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 94%: 29 of 31 (95% interval 79% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 94%; n=31) |
| Baseline 2: matched organisations without the signal | 37% (57 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 3.46 (95% interval 1.93 to 6.21) |
| Lift over matched organisations | 2.48 (95% interval 1.56 to 3.93) |
| Lead time (signal to tender) | median 20.0 days; middle half 7.0 to 32.0; 31% at least 30 days ahead (n=29) |
| Real tenders in scope | 5941; caught 82 (1.4%); missed 5859 |
| Of those in Viran's dataset | 51 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 31 | 81% (25) | 1.0% (58 of 5941) | 3.66 |
| balanced | 365 | 31 | 94% (29) | 1.4% (82 of 5941) | 3.46 |
| wide | 730 | 31 | 94% (29) | 2.1% (124 of 5941) | 2.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31 scoreable signals (need 30)
- PASS **hit rate**: 94%, 95% interval 79% to 98% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.46 (95% interval 1.93 to 6.21) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.48 (95% interval 1.56 to 3.93) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 20.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-10-17: before 94% (29 of 31), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (21%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-17: before 94% (29 of 31), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 32 organisations in the signals, 31 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-17: Samodzielny Publiczny Szpital Wojewódzki Im. Papieża Jana Pawła II w Zamościu, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf jednopłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 26, grant PLN 3 000 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on the Ministry of Health result list of grants for an angiograph, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-11-06, 20 days later: Samodzielny Publiczny Szpital Wojewódzki im. Papieża Jana Pawła II w Zamościu, Dostawa angiografu jednopłaszczyznowego wraz z elektrofizjografem i adaptacją pomieszczeń Pracowni Hemodynamicznej.. [ted:674028-2024](https://ted.europa.eu/en/notice/-/detail/674028-2024)
- **Saw** 2024-10-17: Uniwersytecki Szpital Kliniczny Im. Jana Mikulicza-Radeckiego we Wrocławiu, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf jednopłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 19, grant PLN 3 000 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on the Ministry of Health result list of grants for an angiograph, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-10-24, 7 days later: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Dostawa, montaż i uruchomienie angiografu jednopłaszczyznowego. [ted:648046-2024](https://ted.europa.eu/en/notice/-/detail/648046-2024)
- **Saw** 2024-10-17: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Łodzi, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf dwupłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 11, grant PLN 4 500 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on the Ministry of Health result list of grants for an angiograph, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-11-18, 32 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Łodzi, Dostawa angiografu dwupłaszczyznowego. [ted:702100-2024](https://ted.europa.eu/en/notice/-/detail/702100-2024)
- **Saw** 2024-10-17: Uniwersyteckie Centrum Kliniczne Warszawskiego Uniwersytetu Medycznego w Warszawie, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf jednopłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 27, grant PLN 3 000 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on the Ministry of Health result list of grants for an angiograph, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-10-21, 4 days later: Uniwersyteckie Centrum Kliniczne, 279/PN/2024 Dostawa angiografu wraz z wykonaniem prac adaptacyjnych, instalacyjnych i uruchomieniem aparatu. [ted:635967-2024](https://ted.europa.eu/en/notice/-/detail/635967-2024)
- **Saw** 2024-10-17: Wojskowy Instytut Medyczny - Państwowy Instytut Badawczy w Warszawie, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf jednopłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 12, grant PLN 3 000 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on the Ministry of Health result list of grants for an angiograph, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-10-17.  
  **Happened** 2025-05-19, 214 days later: Wojskowy Instytut Medyczny – Państwowy Instytut Badawczy, Dostawa angiografu wraz z wykonaniem prac remontowo – adaptacyjnych pomieszczeń  Wojskowego Instytutu Medycznego - PIB. [ted:320382-2025](https://ted.europa.eu/en/notice/-/detail/320382-2025)

Signals with no tender (false alarms): 2024-10-17 Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wielkopolskim sp. z o.o.; 2024-10-17 Wojewódzki Szpital Zespolony im. Ludwika Perzyny w Kaliszu.
Tenders with no signal (misses): [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825470-2026](https://ted.europa.eu/en/notice/-/detail/825470-2026) 2026-11-27; [ted:826388-2026](https://ted.europa.eu/en/notice/-/detail/826388-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
