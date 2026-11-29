# PARTIAL: PL: building permit decision for a hospital building (GUNB register) -> works call from the same hospital

**Idea.** When the building permit register shows a decision for works on a hospital building, the hospital publishes a works call (CPV starting 45).
**Rule.** If the GUNB register shows a building permit decision for a hospital building, expect a works call for tenders (CPV starting 45) from the same hospital within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** RWDZ, register of building permit applications and decisions of the Polish building supervision office (GUNB), bulk CSV per voivodeship, open, no key

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 2068 in the file, 1253 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 891 of 1253 (95% interval 69% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 224.0 days; middle half 107.0 to 425.5; 92% at least 30 days ahead (n=891) |
| Real tenders in scope | 5172; caught 3978 (77%); missed 1194 |
| Of those in Viran's dataset | 17 in scope, 17 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1684 | 59% (1001) | 61% (3160 of 5172) | n/a |
| balanced | 730 | 1253 | 71% (891) | 77% (3978 of 5172) | n/a |
| wide | 1095 | 919 | 77% (709) | 85% (4372 of 5172) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 1253 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 69% to 74% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 2068 of 2068 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 224.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-29: before 62% (544 of 879), after 93% (347 of 374)

## Leakage
- Signals with any linked tender: 1820. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (2.0%). Signals dated by an archive copy or an estimate: 2068. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-29: before 62% (544 of 879), after 93% (347 of 374). Holds.

## Organisations
- 581 organisations in the signals, 581 found as buyers in the corpus (581 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-26: Szpital Wojewódzki w Poznaniu, building permit decision issued; application 2021-10-13, decision 2021-12-22; authority: Prezydent Miasta Poznań; place: Poznań; building category XVIII; budowa nowego/nowych obiektów budowlanych; works: Pozowlenie na budowę kuchni centralnej, budynku gospodarczo-technicznego, zbiornika retencyjnego (ST-WK-PZ/WNIOSEK/34907/2021). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a hospital building, expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2024-01-26.  
  **Happened** 2022-05-13, 107 days later: SZPITAL WOJEWÓDZKI W POZNANIU, Budowa Centrum Medycyny Ratunkowej Szpitala Wojewódzkiego w Poznaniu wraz z zapleczem specjalistyczno-technicznym systemem zaprojektuj i wybuduj. [ted:252296-2022](https://ted.europa.eu/en/notice/-/detail/252296-2022)
- **Saw** 2022-03-18: Wojskowa Specjalistyczna Przychodnia Lekarska Samodzielny Publiczny Zakład Opieki Zdrowotnej, building permit decision issued; application 2021-12-09, decision 2022-02-11; authority: Prezydent Miasta Bielsko-Biała; place: Bielsko-Biała; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: Budowa Wewnętrznej instalacji gazowej w budynku przychodni lekarskiej (ST-SL-BB/WNIOSEK/43272/2021). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a hospital building, expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2024-03-17.  
  **Happened** 2023-05-17, 425 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, Zakup sprzętu i wyposażenia medycznego oraz adaptacja pomieszczeń na potrzeby SP ZOZ w Rypnie. [ted:293581-2023](https://ted.europa.eu/en/notice/-/detail/293581-2023)
- **Saw** 2022-10-05: Szpital Wojewódzki im. Św. Łukasza SP ZOZ w Tarnowie, building permit decision issued; application 2022-08-03, decision 2022-08-31; authority: Prezydent Miasta Tarnów; place: Tarnów; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: przebudowa i rozbudowa budynku B szpitala w poziomie drugiego piętra (Oddział Rehab (ST-MA-TR/WNIOSEK/16841/2022). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a hospital building, expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2024-10-04.  
  **Happened** 2023-05-17, 224 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, Zakup sprzętu i wyposażenia medycznego oraz adaptacja pomieszczeń na potrzeby SP ZOZ w Rypnie. [ted:293581-2023](https://ted.europa.eu/en/notice/-/detail/293581-2023)
- **Saw** 2023-04-11: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Łukowie, building permit decision issued; application 2023-02-07, decision 2023-03-07; authority: Starosta Powiatu Łuków; place: Łuków; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: Rozbudowa i przebudowa budynku samodzielnego publicznego zakładu opieki zdrowotnej w Ł (ST-LU-LK/WNIOSEK/976/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a hospital building, expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2025-04-10.  
  **Happened** 2023-05-17, 36 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, Zakup sprzętu i wyposażenia medycznego oraz adaptacja pomieszczeń na potrzeby SP ZOZ w Rypnie. [ted:293581-2023](https://ted.europa.eu/en/notice/-/detail/293581-2023)
- **Saw** 2023-07-11: Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie, building permit decision issued; application 2023-04-14, decision 2023-06-06; authority: Prezydent Miasta Krosno; place: Krosno; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: przebudowa pomieszczeń w budynku Wojewódzkiego Szpitala Podkarpackiego im. Jana Paw (ST-PK-KO/WNIOSEK/4872/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a hospital building, expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2025-07-10.  
  **Happened** 2025-02-11, 581 days later: WOJEWÓDZKI SZPITAL PODKARPACKI IM.JANA PAWŁA II W KROŚNIE, Przebudowa i remont drogi wewnętrznej przy budynku pralni wraz z niezbędną infrastrukturą w ramach zadania „Poprawa dostępności do kompleksu budynków Wojewódzkiego Szpitala Podkarpackiego (...)". [bzp:2025/BZP_00099403/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4a9c-3d5d-ebe5-8f1b-b600017c2aeb)

Signals with no tender (false alarms): 2021-01-07 Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wielkopolskim sp. z o.o. (ST-LB-GP/WNIOSEK/9737/2020); 2021-12-20 "SZPITAL POWIATOWY W JAROCINIE" SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ (ST-WK-JA/WNIOSEK/34532/2021); 2022-11-04 Beskidzkie Centrum Onkologii- Szpital Miejski im. Jana Pawła II w Bielsku-Białej. (ST-SL-BB/WNIOSEK/20270/2022).
Tenders with no signal (misses): [bzp:2026/BZP_00565365/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4c87-0a72-fd38-9ef4-5c0001e80f8a) 2026-11-27; [ted:820576-2026](https://ted.europa.eu/en/notice/-/detail/820576-2026) 2026-11-26; [ted:822514-2026](https://ted.europa.eu/en/notice/-/detail/822514-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
