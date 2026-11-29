# PARTIAL: Poland: hospital on the Fundusz Medyczny rehabilitation-robot list -> its own tender for rehabilitation robots

**Idea.** The list of 12 October 2023 names every provider that gets up to PLN 1 million for rehabilitation robots; the purchase had to be finished by 19 December 2023, so the tender follows within days.
**Rule.** If a provider is on the Fundusz Medyczny rehabilitation-robot list, expect its own call for tenders on TED with a medical CPV (33) whose text names a rehabilitation robot (robot ... rehabilit, zrobotyzowany, egzoszkielet) within 180 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): result lists of Fundusz Medyczny (Medical Fund) competitions, PDF attachments

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 8.1% to 19% (lower end must reach 10%)); fails: lead time (median 8.0 days (need 30)); fails: holds after the cut date (cut 2023-10-13: before 13% (18 of 143), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 178 in the file, 143 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 18 of 143 (95% interval 8.1% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.6% (organisation level; after the signal: 13%; n=143) |
| Baseline 2: matched organisations without the signal | 0.6% (332 control organisations) |
| Same organisations, same length of time just before the signal | 7.7% |
| Lift over random days | 13.33 (95% interval 2.41 to 73.62) |
| Lift over matched organisations | 14.23 (95% interval 2.44 to 82.99) |
| Lead time (signal to tender) | median 8.0 days; middle half 5.2 to 14.8; 11% at least 30 days ahead (n=18) |
| Real tenders in scope | 10306; caught 21 (0.2%); missed 10285 |
| Of those in Viran's dataset | 29 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 143 | 12% (17) | 0.2% (19 of 10306) | 15.22 |
| balanced | 180 | 143 | 13% (18) | 0.2% (21 of 10306) | 13.33 |
| wide | 365 | 143 | 13% (18) | 0.2% (22 of 10306) | 4.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 143 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.1% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.33 (95% interval 2.41 to 73.62) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.23 (95% interval 2.44 to 82.99) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-13: before 13% (18 of 143), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (39%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-13: before 13% (18 of 143), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 178 organisations in the signals, 143 found as buyers in the corpus (90 exact name, 51 by name inside name, 2 by key words, 0 by national id); 35 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-12: Mazowieckie Centrum Rehabilitacji Stocer Sp. z o.o., FM-REHAB-ROBOT 2023: applicant Mazowieckie Centrum Rehabilitacji Stocer Sp. z o.o., project 'Doposażenie Mazowieckiego Centrum Rehabilitacji „STOCER” Sp. z o.o. w urządzenia robotyczne do rehabilitacji' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a provider is on the Fundusz Medyczny rehabilitation-robot list, expect its own call for tenders on TED with a medical CPV (33) whose text names a rehabilitation robot (robot ... rehabilit, zrobotyzowany, egzoszkielet) within 180 days. Window closes 2024-04-09.  
  **Happened** 2023-10-20, 8 days later: Mazowieckie Centrum Rehabilitacji STOCER Sp. z o.o., Dostawa urządzeń robotycznych do rehabilitacji dla Mazowieckiego Centrum Rehabilitacji STOCER Sp. z o.o.. [ted:636099-2023](https://ted.europa.eu/en/notice/-/detail/636099-2023)
- **Saw** 2023-10-12: Szpital Wojewódzki im.Kardynała Stefana Wyszyńskiego w Łomży, FM-REHAB-ROBOT 2023: applicant Szpital Wojewódzki im.Kardynała Stefana Wyszyńskiego w Łomży, project 'Zakup urządzeń robotycznych na cele rehabilitacji pacjentów Szpitala Wojewódzkiego im. Kardynała Stefana Wyszyńskiego w Łomży' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a provider is on the Fundusz Medyczny rehabilitation-robot list, expect its own call for tenders on TED with a medical CPV (33) whose text names a rehabilitation robot (robot ... rehabilit, zrobotyzowany, egzoszkielet) within 180 days. Window closes 2024-04-09.  
  **Happened** 2023-10-17, 5 days later: Szpital Wojewódzki im. Kardynała Stefana Wyszyńskiego w Łomży, Dostawa urządzeń robotycznych do rehabilitacji. [ted:626748-2023](https://ted.europa.eu/en/notice/-/detail/626748-2023)
- **Saw** 2023-10-12: Szpital Uzdrowiskowy Energetyk Sp. z o.o. w Inowrocławiu, FM-REHAB-ROBOT 2023: applicant Szpital Uzdrowiskowy Energetyk Sp. z o.o. w Inowrocławiu, project 'Doposażenie Oddziału Rehabilitacji Ogólnoustrojowej w urządzenia robotyczne w celu poprawy jakości świadczonych usług.' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a provider is on the Fundusz Medyczny rehabilitation-robot list, expect its own call for tenders on TED with a medical CPV (33) whose text names a rehabilitation robot (robot ... rehabilit, zrobotyzowany, egzoszkielet) within 180 days. Window closes 2024-04-09.  
  **Happened** 2023-10-26, 14 days later: Szpital Uzdrowiskowy ENERGETYK Spółka z ograniczoną odpowiedzialnością, Zakup urządzeń robotycznych do rehabilitacji wraz z dostarczeniem, montażem, uruchomieniem i przeszkoleniem personelu do Szpitala Uzdrowiskowego ENERGETYK Sp. z o.o.  w Inowrocławiu. [ted:650190-2023](https://ted.europa.eu/en/notice/-/detail/650190-2023)
- **Saw** 2023-10-12: 20 Wojskowy Szpital Uzdrowiskowo-Rehabilitacyjny Sam. Publiczny Zakład Opieki Zdrowotnej, FM-REHAB-ROBOT 2023: applicant 20 Wojskowy Szpital Uzdrowiskowo-Rehabilitacyjny Samodzielny Publiczny Zakład Opieki Zdrowotnej, project 'Zakup robota do reedukacji chodu umożliwiającego usprawnienie i skuteczność procesu rehabilitacji pacjentów' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a provider is on the Fundusz Medyczny rehabilitation-robot list, expect its own call for tenders on TED with a medical CPV (33) whose text names a rehabilitation robot (robot ... rehabilit, zrobotyzowany, egzoszkielet) within 180 days. Window closes 2024-04-09.  
  **Happened** 2023-10-13, 1 days later: 20 Wojskowy Szpital Uzdrowiskowo-Rehabilitacyjny SPZOZ w Krynicy-ZdrojuSP ZOZ w Krynicy-Zdroju, Sprzedaż i dostawa mobilnego robota do rehabilitacji kończyn dolnych. [ted:620263-2023](https://ted.europa.eu/en/notice/-/detail/620263-2023)
- **Saw** 2023-10-12: Sam. Publiczny Zakład Opieki Zdrowotnej Woj. Szpital Specjalistyczny nr 3 w Rybniku, FM-REHAB-ROBOT 2023: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej Wojewódzki Szpital Specjalistyczny nr 3 w Rybniku, project 'Zwiększenie możliwości terapeutycznych Oddziału Rehabilitacyjnego' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a provider is on the Fundusz Medyczny rehabilitation-robot list, expect its own call for tenders on TED with a medical CPV (33) whose text names a rehabilitation robot (robot ... rehabilit, zrobotyzowany, egzoszkielet) within 180 days. Window closes 2024-04-09.  
  **Happened** 2023-11-03, 22 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Wojewódzki Szpital Specjalistyczny Nr 3 w Rybniku, Zakup urządzeń robotycznych do rehabilitacji. [ted:671261-2023](https://ted.europa.eu/en/notice/-/detail/671261-2023)

Signals with no tender (false alarms): 2023-10-12 Szp. Powiatowy im. prof. Romana Drewsa w Chodzieży; 2023-10-12 Szpitale Tczewskie SA; 2023-10-12 Samodzielny Publiczny Szpital Wojewódzki im. Papieża Jana Pawła II w Zamościu.
Tenders with no signal (misses): [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:825470-2026](https://ted.europa.eu/en/notice/-/detail/825470-2026) 2026-11-27; [ted:825930-2026](https://ted.europa.eu/en/notice/-/detail/825930-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
