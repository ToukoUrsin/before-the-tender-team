# PROVEN: Poland: hospital on the published list of offerors of a Ministry of Health cardiology equipment competition (echocardiograph, angiograph) -> its own tender for that device (device noun only)

**Idea.** Same list, narrower text test: the notice must name the device itself (angiograf, echokardiograf, aparat echokardiograficzny), not angiography or echocardiography supplies.
**Rule.** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names the device itself (the noun angiograf / echokardiograf, not 'angiografii' or 'angiograficzny') within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): announcements of the equipment competitions of the National Programme for Circulatory Diseases (NPChUK 2022-2032) and POLKARD

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 202 in the file, 168 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 73 of 168 (95% interval 36% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 43%; n=168) |
| Baseline 2: matched organisations without the signal | 14% (155 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 3.04 (95% interval 2.02 to 4.57) |
| Lift over matched organisations | 3.00 (95% interval 2.00 to 4.50) |
| Lead time (signal to tender) | median 64.0 days; middle half 43.0 to 84.0; 80% at least 30 days ahead (n=73) |
| Real tenders in scope | 14694; caught 184 (1.2%); missed 14510 |
| Of those in Viran's dataset | 87 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 168 | 40% (68) | 1.0% (144 of 14694) | 5.66 |
| balanced | 365 | 168 | 43% (73) | 1.2% (184 of 14694) | 3.04 |
| wide | 540 | 168 | 54% (90) | 1.9% (274 of 14694) | 3.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 168 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 36% to 51% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.04 (95% interval 2.02 to 4.57) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.00 (95% interval 2.00 to 4.50) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-05: before 34% (29 of 85), after 53% (44 of 83)

## Leakage
- Signals with any linked tender: 109. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-05: before 34% (29 of 85), after 53% (44 of 83). Holds.

## Organisations
- 122 organisations in the signals, 101 found as buyers in the corpus (70 exact name, 30 by name inside name, 1 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-01: SZPITAL SPECJALISTYCZNY W KOŚCIERZYNIE SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, List of offerors: SZPITAL SPECJALISTYCZNY W KOŚCIERZYNIE SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, echocardiograph (competition of 2024). [source](https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names the device itself (the noun angiograf / echokardiograf, not 'angiografii' or 'angiograficzny') within 365 days. Window closes 2025-08-01.  
  **Happened** 2024-09-13, 43 days later: Szpital Specjalistyczny w Kościerzynie sp. z o.o., DZP/39/24 DOSTAWA ANGIOGRAFU I ECHOKARDIOGRAFU. [ted:550968-2024](https://ted.europa.eu/en/notice/-/detail/550968-2024)
- **Saw** 2024-08-14: INSTYTUT ”POMNIK - CENTRUM ZDROWIA DZIECKA” W WARSZAWIE, List of offerors: INSTYTUT ”POMNIK - CENTRUM ZDROWIA DZIECKA” W WARSZAWIE, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names the device itself (the noun angiograf / echokardiograf, not 'angiografii' or 'angiograficzny') within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-10-17, 64 days later: Instytut "Pomnik-Centrum Zdrowia Dziecka", ZP/CZD/157/24  DOSTAWA ANGIOGRAFU DWUPŁASZCZYZNOWEGO, 
w ramach trwającego konkursu ofert nr 2/NPCHUK/DL/2024 pn.: Poprawa dostępu do szpitalnej diagnostyki i leczenia chorób sercowo-naczyniowych poprzez dofinansowanie zakupu angiografu, w ramach Narodowego Programu Chorób Układu Krążenia na lata 2022-2032.. [ted:628523-2024](https://ted.europa.eu/en/notice/-/detail/628523-2024)
- **Saw** 2024-08-14: SAMODZIELNY PUBLICZNY SZPITAL WOJEWÓDZKI IM. PAPIEŻA JANA PAWŁA II W ZAMOŚCIU, List of offerors: SAMODZIELNY PUBLICZNY SZPITAL WOJEWÓDZKI IM. PAPIEŻA JANA PAWŁA II W ZAMOŚCIU, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names the device itself (the noun angiograf / echokardiograf, not 'angiografii' or 'angiograficzny') within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-11-06, 84 days later: Samodzielny Publiczny Szpital Wojewódzki im. Papieża Jana Pawła II w Zamościu, Dostawa angiografu jednopłaszczyznowego wraz z elektrofizjografem i adaptacją pomieszczeń Pracowni Hemodynamicznej.. [ted:674028-2024](https://ted.europa.eu/en/notice/-/detail/674028-2024)
- **Saw** 2024-08-14: WOJEWÓDZKI SZPITAL SPECJALISTYCZNY IM. STEFANA KARDYNAŁA WYSZYŃSKIEGO SAM. PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W LUBLINIE, List of offerors: WOJEWÓDZKI SZPITAL SPECJALISTYCZNY IM. STEFANA KARDYNAŁA WYSZYŃSKIEGO SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W LUBLINIE, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names the device itself (the noun angiograf / echokardiograf, not 'angiografii' or 'angiograficzny') within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-08-27, 13 days later: Wojewódzki Szpital Specjalistyczny im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej, Zakup, dostawa i montaż sprzętu medycznego – 3 szt. angiografów dla potrzeb Oddziału Kardiologii w  Wojewódzkim Szpitalu Specjalistycznym im. Stefana Kardynała Wyszyńskiego SP ZOZ w Lublinie z możliwością składania ofert częściowych. [ted:513647-2024](https://ted.europa.eu/en/notice/-/detail/513647-2024)
- **Saw** 2024-08-14: SAM. PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ MINISTERSTWA SPRAW WEWNĘTRZNYCH I ADMINISTRACJI W ŁODZI, List of offerors: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ MINISTERSTWA SPRAW WEWNĘTRZNYCH I ADMINISTRACJI W ŁODZI, angiograph (UNIWERSYTETU MEDYCZNEGO W ŁODZI). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the published list of offerors of a Ministry of Health echocardiograph or angiograph competition, expect its own call for tenders on TED with a medical CPV (33) whose text names the device itself (the noun angiograf / echokardiograf, not 'angiografii' or 'angiograficzny') within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-11-18, 96 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Łodzi, Dostawa angiografu dwupłaszczyznowego. [ted:702100-2024](https://ted.europa.eu/en/notice/-/detail/702100-2024)

Signals with no tender (false alarms): 2024-08-01 KRAKOWSKI SZPITAL SPECJALISTYCZNY IM. ŚW. JANA PAWŁA II; 2024-08-01 SPECJALISTYCZNY SZPITAL IM. DRA ALFREDA SOKOŁOWSKIEGO; 2024-08-14 SP ZOZ WOJ. SZPITAL ZESPOLONY IM. J. ŚNIADECKIEGO.
Tenders with no signal (misses): [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825422-2026](https://ted.europa.eu/en/notice/-/detail/825422-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
