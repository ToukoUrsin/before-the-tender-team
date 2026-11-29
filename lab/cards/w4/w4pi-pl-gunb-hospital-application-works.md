# PARTIAL: PL: building permit application for a hospital building (GUNB register) -> works call from the same hospital

**Idea.** When a building permit application for works on a hospital building is filed, the hospital publishes a works call (CPV starting 45).
**Rule.** If a building permit application for a hospital building is filed (GUNB register), expect a works call for tenders (CPV starting 45) from the same hospital within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** RWDZ, register of building permit applications and decisions of the Polish building supervision office (GUNB), bulk CSV per voivodeship, open, no key

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 2068 in the file, 1298 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 72%: 934 of 1298 (95% interval 69% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 217.0 days; middle half 95.0 to 417.0; 90% at least 30 days ahead (n=934) |
| Real tenders in scope | 5175; caught 4055 (78%); missed 1120 |
| Of those in Viran's dataset | 17 in scope, 17 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1718 | 60% (1033) | 62% (3233 of 5175) | n/a |
| balanced | 730 | 1298 | 72% (934) | 78% (4055 of 5175) | n/a |
| wide | 1095 | 919 | 77% (706) | 85% (4422 of 5175) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 1298 scoreable signals (need 30)
- PASS **hit rate**: 72%, 95% interval 69% to 74% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 2068 of 2068 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 217.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-14: before 63% (571 of 909), after 93% (363 of 389)

## Leakage
- Signals with any linked tender: 1842. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 20 (2.1%). Signals dated by an archive copy or an estimate: 2068. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-14: before 63% (571 of 909), after 93% (363 of 389). Holds.

## Organisations
- 581 organisations in the signals, 581 found as buyers in the corpus (581 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-06: Wojskowy Instytut Medyczny, building permit application filed; application 2022-05-02, decision 2022-06-08; authority: Prezydent Miasta Warszawa - Praga Płd.; place: Warszawa; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: Przebudowa pomieszczeń dla potrzeb Kliniki Chirurgii Ogólnej,Onk (ST-MZ-PA/WNIOSEK/13918/2022). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a hospital building is filed (GUNB register), expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2024-06-05.  
  **Happened** 2022-07-05, 29 days later: Wojskowy Instytut Medyczny, Przebudowa pomieszczeń Oddziału Klinicznego Chirurgii plastycznej i leczenia oparzeń wraz z blokiem operacyjnym.. [ted:360229-2022](https://ted.europa.eu/en/notice/-/detail/360229-2022)
- **Saw** 2023-03-22: Uniwersytecki Szpital Kliniczny im. Jana Mikulicza-Radeckiego, building permit application filed; application 2023-02-15, decision 2023-03-31; authority: Prezydent Miasta Wrocław; place: Wrocław; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: przebudowa pomieszczeń oddziału Klinicznego Anestezjologii i Intensywnej Terapi (ST-DL-WL/WNIOSEK/1796/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a hospital building is filed (GUNB register), expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2025-03-21.  
  **Happened** 2023-10-25, 217 days later: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Dostawa, montaż i uruchomienie angiografu wraz z dostosowaniem pomieszczeń oraz niezbędną infrastrukturą IT dla Pracowni Naczyniowej Zakładu Radiologii Ogólnej, Zabiegowej i Neuroradiologii USK. [ted:649551-2023](https://ted.europa.eu/en/notice/-/detail/649551-2023)
- **Saw** 2023-06-06: Samodzielny Publiczny Specjalistyczny Zakład Opieki Zdrowotnej "Zdroje", building permit application filed; application 2023-05-02, decision 2023-06-28; authority: Prezydent Miasta Szczecin; place: Szczecin; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: Przebudowa i rozbudowa budynku Szpitala (pawilon 7) w zakresie oddziału opieku (ST-ZP-SC/WNIOSEK/3203/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a hospital building is filed (GUNB register), expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2025-06-05.  
  **Happened** 2025-01-13, 587 days later: Samodzielny Publiczny Specjalistyczny Zakład Opieki Zdrowotnej, Modernizacja i doposażenie w sprzęt medyczny Szpitalnego Oddziału Ratunkowego SPS ZOZ w Lęborku – dostawa tomografu komputerowego wraz z modernizacją pomieszczeń Pracowni Tomografii Komputerowej. [ted:19496-2025](https://ted.europa.eu/en/notice/-/detail/19496-2025)
- **Saw** 2023-06-19: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Lubartowie, building permit application filed; application 2023-05-15, decision 2023-06-01; authority: Starosta Powiatu Lubartów; place: Lubartów; building category VIII; wykonanie robót budowlanych innych niż wymienione powyżej; works: Przebudowa i remont schodów wejściowych i pochylni wraz z infrastrukturą to (ST-LU-LU/WNIOSEK/4214/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a hospital building is filed (GUNB register), expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2025-06-18.  
  **Happened** 2024-08-09, 417 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Kompleksowa dostawa Tomografu Komputerowego i aparatu RTG wraz z adaptacją pomieszczeń. [ted:480831-2024](https://ted.europa.eu/en/notice/-/detail/480831-2024)
- **Saw** 2023-12-29: Szpital Powiatowy w Zawierciu, building permit application filed; application 2023-11-24, decision 2023-12-04; authority: Starosta Powiatu Zawiercie; place: Zawiercie; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: modernizacja oddziału neurologicznego wraz z pododdziałem udarowym (ST-SL-ZE/WNIOSEK/23390/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a hospital building is filed (GUNB register), expect a works call for tenders (CPV starting 45) from the same hospital within 730 days. Window closes 2025-12-28.  
  **Happened** 2024-04-02, 95 days later: Szpital Powiatowy w Zawierciu, Dostawa aparatu RTG wraz z przeprowadzeniem prac remontowo – budowlanych dostosowujących pracownię RTG współpracującą z SOR, zlokalizowaną na poziomie -1 budynku SOR do potrzeb nowego aparatu RTG. [ted:191802-2024](https://ted.europa.eu/en/notice/-/detail/191802-2024)

Signals with no tender (false alarms): 2021-01-13 Specjalistyczny Szpital im. E. Szczeklika w Tarnowie (ST-MA-TR/WNIOSEK/30526/2020); 2022-02-03 SP ZOZ Państwowy Szpital dla Nerwowo i Psychicznie Chorych w Rybniku (ST-SL-RY/WNIOSEK/12558/2022); 2022-11-04 Szpital Powiatowy im. prof. Romana Drewsa w Chodzieży (ST-WK-CH/WNIOSEK/22632/2022).
Tenders with no signal (misses): [bzp:2026/BZP_00565365/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4c87-0a72-fd38-9ef4-5c0001e80f8a) 2026-11-27; [ted:820576-2026](https://ted.europa.eu/en/notice/-/detail/820576-2026) 2026-11-26; [ted:822514-2026](https://ted.europa.eu/en/notice/-/detail/822514-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
