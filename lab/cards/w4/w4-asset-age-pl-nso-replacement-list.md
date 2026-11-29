# PROVEN: Poland: hospital on a Ministry of Health list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system; National Oncology Strategy) -> its own tender for that device

**Idea.** Each year the Polish Ministry of Health publishes the hospitals it pays to replace or buy a named device under the National Oncology Strategy; the hospital then has to tender for the device itself.
**Rule.** If a public hospital is on a Ministry of Health result list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), expect its own call for tenders on TED (CPV 331) naming that device within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Ministry of Health (gov.pl), competitions of the National Oncology Strategy: announcement of results with the list of selected hospitals (PDF attachment)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 162 in the file, 157 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 104 of 157 (95% interval 59% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 66%; n=157) |
| Baseline 2: matched organisations without the signal | 1.4% (142 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 2.31 (95% interval 1.76 to 3.02) |
| Lift over matched organisations | 38.70 (95% interval 11.80 to 126.95) |
| Lead time (signal to tender) | median 69.5 days; middle half 42.8 to 111.0; 86% at least 30 days ahead (n=104) |
| Real tenders in scope | 11926; caught 157 (1.3%); missed 11769 |
| Of those in Viran's dataset | 34 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 157 | 57% (89) | 1.0% (120 of 11926) | 3.85 |
| balanced | 365 | 157 | 66% (104) | 1.3% (157 of 11926) | 2.31 |
| wide | 730 | 157 | 73% (114) | 1.8% (218 of 11926) | 1.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 157 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 59% to 73% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.31 (95% interval 1.76 to 3.02) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 38.70 (95% interval 11.80 to 126.95) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 63% (83 of 131), after 81% (21 of 26)

## Leakage
- Signals with any linked tender: 122. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 63% (83 of 131), after 81% (21 of 26). Holds.

## Organisations
- 127 organisations in the signals, 123 found as buyers in the corpus (108 exact name, 13 by name inside name, 2 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-01: Mazowiecki Szpital Specjalistyczny im. dr Józefa Psarskiego w Ostrołęce, selected by the Ministry of Health for a grant to buy a mammography unit (list entry no. 66). [source](https://www.gov.pl/attachment/c2647a3a-9bbd-48e6-9df7-7eb6cb3a76bd)  
  **Predicted** If a public hospital is on a Ministry of Health result list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2022-04-01.  
  **Happened** 2021-07-21, 111 days later: Mazowiecki Szpital Specjalistyczny im. dr. Józefa Psarskiego w Ostrołęce, Zakup, dostawa i montaż mammografu dla Mazowieckiego Szpitala Specjalistycznego w Ostrołęce w ramach realizacji Narodowej Strategii Onkologicznej w zakresie zadania pn.: „Zakup aparatury diagnostyczn.... [ted:369386-2021](https://ted.europa.eu/en/notice/-/detail/369386-2021)
- **Saw** 2021-04-26: Beskidzkie Centrum Onkologii Szpital Miejski im. Jana Pawła II w Bielsku-Białej, selected by the Ministry of Health to replace a HDR brachytherapy unit (grant PLN 2,500,000). [source](https://www.gov.pl/attachment/99777c20-6a0d-4495-96bd-c34c596d8a83)  
  **Predicted** If a public hospital is on a Ministry of Health result list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2022-04-26.  
  **Happened** 2021-06-07, 42 days later: Beskidzkie Centrum Onkologii – Szpital Miejski im. Jana Pawła II w Bielsku-Białej, Dostawa aparatu do brachyterapii HDR w ramach programu wieloletniego pn. „Narodowa Strategia Onkologiczna” na lata 2020–2030, zadanie „Doposażenie zakładów radioterapii w 2021 r.” dla potrzeb BCOSM. [ted:284065-2021](https://ted.europa.eu/en/notice/-/detail/284065-2021)
- **Saw** 2023-04-07: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie-Państwowy Instytut Badawczy, selected by the Ministry of Health to replace a linear accelerator (grant PLN 10,000,000). [source](https://www.gov.pl/attachment/a5a39f7b-621d-4fb5-8988-68ce9ee81da4)  
  **Predicted** If a public hospital is on a Ministry of Health result list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2024-04-06.  
  **Happened** 2023-10-27, 203 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut Badawczy Oddział w Krakowie, Dostawa doposażenia akceleratora medycznego - rozszerzenie o nowe funkcjonalności. [ted:658080-2023](https://ted.europa.eu/en/notice/-/detail/658080-2023)
- **Saw** 2023-05-26: SPZOZ Opolskie Centrum Onkologii im. prof. Tadeusza Koszarowskiego w Opolu, selected by the Ministry of Health for a grant to buy a radiotherapy planning system (list entry no. 10). [source](https://www.gov.pl/attachment/082b48ce-6614-4254-85a9-e53d23b8e906)  
  **Predicted** If a public hospital is on a Ministry of Health result list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2024-05-25.  
  **Happened** 2023-08-02, 68 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Opolskie Centrum Onkologii im. prof. Tadeusza Koszarowskiego w Opolu, Zakup i dostawa  systemu kamer do bramkowania oddechowego i systemów planowania  w ramach programu wieloletniego „Narodowa Strategia Onkologiczna”. [ted:469681-2023](https://ted.europa.eu/en/notice/-/detail/469681-2023)
- **Saw** 2024-07-22: Zagłębiowskie Centrum Onkologii Szpital Specjalistyczny im. Sz. Starkiewicza w Dąbrowie Górniczej, selected by the Ministry of Health to replace a linear accelerator (grant PLN 10,000,000). [source](https://www.gov.pl/attachment/7fa4e5e4-ff0f-4c4f-bc4b-bd02d1319b78)  
  **Predicted** If a public hospital is on a Ministry of Health result list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-07-22.  
  **Happened** 2024-08-12, 21 days later: Zagłębiowskie Centrum Onkologii Szpital Specjalistyczny im. Sz. Starkiewicza w Dąbrowie Górniczej, Dostawa akceleratora wysokoenergetycznego. [ted:484781-2024](https://ted.europa.eu/en/notice/-/detail/484781-2024)

Signals with no tender (false alarms): 2021-04-15 Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie Państwowy Instytut Badawczy; 2021-04-01 Świętokrzyskie Centrum Matki i Noworodka – Szpital Specjalistyczny w Kielcach; 2023-04-24 Szpital Pomnik Chrztu Polski, Gniezno.
Tenders with no signal (misses): [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825564-2026](https://ted.europa.eu/en/notice/-/detail/825564-2026) 2026-11-27; [ted:825930-2026](https://ted.europa.eu/en/notice/-/detail/825930-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
