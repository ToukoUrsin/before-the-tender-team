# PARTIAL: Poland: hospital on a Ministry of Health list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine; National Programme of Cardiovascular Diseases) -> its own tender for that device

**Idea.** The Polish Ministry of Health publishes the hospitals it pays to buy a named cardiology device under the National Programme of Cardiovascular Diseases 2022-2032; the hospital then has to tender for the device itself. One selection criterion for angiographs is the share of the hospital's angiographs built in 2016 or earlier.
**Rule.** If a hospital is on a Ministry of Health result list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Ministry of Health (gov.pl), device competitions of the National Programme of Cardiovascular Diseases: announcement of results with the list of selected hospitals (PDF attachment)

**Verdict: PARTIAL.** fails: lead time (median 13.0 days (need 30))

| | |
|---|---|
| Signals | 120 in the file, 115 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 62 of 115 (95% interval 45% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 54%; n=115) |
| Baseline 2: matched organisations without the signal | 8.0% (75 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.33 (95% interval 1.60 to 3.38) |
| Lift over matched organisations | 6.44 (95% interval 3.45 to 12.04) |
| Lead time (signal to tender) | median 13.0 days; middle half 7.0 to 31.2; 26% at least 30 days ahead (n=62) |
| Real tenders in scope | 15065; caught 152 (1.0%); missed 14913 |
| Of those in Viran's dataset | 84 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 115 | 49% (56) | 0.8% (114 of 15065) | 2.70 |
| balanced | 365 | 115 | 54% (62) | 1.0% (152 of 15065) | 2.33 |
| wide | 730 | 115 | 77% (89) | 2.0% (305 of 15065) | 2.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 115 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 45% to 63% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.33 (95% interval 1.60 to 3.38) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.44 (95% interval 3.45 to 12.04) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 13.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 64% (7 of 11), after 53% (55 of 104)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 14 (23%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 64% (7 of 11), after 53% (55 of 104). Holds.

## Organisations
- 117 organisations in the signals, 112 found as buyers in the corpus (112 exact name, 0 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-08: REGIONALNY SZPITAL SPECJALISTYCZNY IM. DR WŁADYSŁAWA BIEGAŃSKIEGO W GRUDZIĄDZU, selected by the Ministry of Health for a grant to buy an echocardiograph (Zakup echokardiografu z funkcją echokardiografii przezprzełykowej. Kryterium oceny ofert dla podmiotów realizujących świadczenia dla pacjentów pełnoletnich.; competition 1/NPCHUK/DL/2024, list entry no. 17, grant PLN 600 000). [source](https://www.gov.pl/attachment/383e5fd8-dd18-4e23-9cc6-97f6968f4286)  
  **Predicted** If a hospital is on a Ministry of Health result list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-10-08.  
  **Happened** 2024-10-21, 13 days later: Regionalny Szpital Specjalistyczny im. dr Władysława Biegańskiego, Zakup echokardiografu - sprawa nr Z/92/PN/24. [ted:637031-2024](https://ted.europa.eu/en/notice/-/detail/637031-2024)
- **Saw** 2024-10-08: UNIWERSYTECKI SZPITAL KLINICZNY NR 4 W LUBLINIE, selected by the Ministry of Health for a grant to buy an echocardiograph (Zakup echokardiografu z wieloma funkcjami echokardiografii tj. echokardiografu z funkcją echokardiografii przezprzełykowej oraz wewnątrznaczyniowej i/lub wewnątrzsercowej. Kryterium oceny ofert dla podmiotów realizujących świa. [source](https://www.gov.pl/attachment/383e5fd8-dd18-4e23-9cc6-97f6968f4286)  
  **Predicted** If a hospital is on a Ministry of Health result list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-10-08.  
  **Happened** 2024-11-21, 44 days later: Uniwersytecki Szpital Kliniczny nr 4 w Lublinie, dostawa wraz z instalacją i uruchomieniem echokardiografu z funkcją echokardiografii przezprzełykowej oraz wewnątrznaczyniowej i wewnątrzsercowej. [ted:710742-2024](https://ted.europa.eu/en/notice/-/detail/710742-2024)
- **Saw** 2024-10-17: Uniwersytecki Szpital Kliniczny Im. Jana Mikulicza-Radeckiego we Wrocławiu, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf jednopłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 19, grant PLN 3 000 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on a Ministry of Health result list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-10-24, 7 days later: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Dostawa, montaż i uruchomienie angiografu jednopłaszczyznowego. [ted:648046-2024](https://ted.europa.eu/en/notice/-/detail/648046-2024)
- **Saw** 2024-10-17: Wojewódzki Szpital Specjalistyczny we Włocławku, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf dwupłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 10, grant PLN 4 500 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on a Ministry of Health result list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-11-15, 29 days later: WOJEWÓDZKI SZPITAL SPECJALISTYCZNY IM. BŁOGOSŁAWIONEGO KSIĘDZA JERZEGO POPIEŁUSZKI WE WŁOCŁAWKU, Zakup angiografu dwupłaszczyznowego wraz z dostosowaniem pomieszczeń dla Wojewódzkiego Szpitala Specjalistycznego im. błogosławionego księdza Jerzego Popiełuszki we Włocławku. [ted:698910-2024](https://ted.europa.eu/en/notice/-/detail/698910-2024)
- **Saw** 2024-10-17: Uniwersyteckie Centrum Kliniczne Warszawskiego Uniwersytetu Medycznego w Warszawie, selected by the Ministry of Health for a grant to buy an angiograph (Angiograf jednopłaszczyznowy; competition 2/NPCHUK/DL/2024, list entry no. 27, grant PLN 3 000 000). [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on a Ministry of Health result list of grants for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-10-21, 4 days later: Uniwersyteckie Centrum Kliniczne, 279/PN/2024 Dostawa angiografu wraz z wykonaniem prac adaptacyjnych, instalacyjnych i uruchomieniem aparatu. [ted:635967-2024](https://ted.europa.eu/en/notice/-/detail/635967-2024)

Signals with no tender (false alarms): 2024-10-17 Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wielkopolskim sp. z o.o.; 2024-10-08 PAŃSTWOWY INSTYTUT MEDYCZNY MINISTERSTWA SPRAW WEWNĘTRZNYCH I ADMINISTRACJI, WARSZAWA; 2024-10-08 ”ZESPÓŁ OPIEKI ZDROWOTNEJ” W KŁODZKU.
Tenders with no signal (misses): [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825470-2026](https://ted.europa.eu/en/notice/-/detail/825470-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
