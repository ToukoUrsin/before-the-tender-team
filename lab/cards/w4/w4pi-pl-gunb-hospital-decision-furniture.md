# PARTIAL: PL: building permit decision for a larger hospital job (GUNB register) -> furniture call from the same hospital

**Idea.** After the permit for a new block, ward or extension the hospital buys furniture and furnishings (CPV starting 39).
**Rule.** If the GUNB register shows a building permit decision for a larger hospital job, expect a furniture call for tenders (CPV starting 39) from the same hospital within 1095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** RWDZ, register of building permit applications and decisions of the Polish building supervision office (GUNB), bulk CSV per voivodeship, open, no key

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 1296 in the file, 771 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 533 of 771 (95% interval 66% to 72%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 154.0 days; middle half 74.0 to 347.0; 84% at least 30 days ahead (n=533) |
| Real tenders in scope | 4121; caught 2919 (71%); missed 1202 |
| Of those in Viran's dataset | 13 in scope, 10 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1058 | 62% (656) | 53% (2172 of 4121) | n/a |
| balanced | 730 | 771 | 69% (533) | 71% (2919 of 4121) | n/a |
| wide | 1095 | 557 | 73% (404) | 80% (3284 of 4121) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 771 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 66% to 72% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 1296 of 1296 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 154.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-17: before 61% (330 of 540), after 88% (203 of 231)

## Leakage
- Signals with any linked tender: 1088. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (3.4%). Signals dated by an archive copy or an estimate: 1296. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-17: before 61% (330 of 540), after 88% (203 of 231). Holds.

## Organisations
- 480 organisations in the signals, 480 found as buyers in the corpus (480 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-22: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W KRAŚNIKU, building permit decision issued; application 2021-02-05, decision 2021-02-15; authority: Starosta Powiatu Kraśnik; place: Kraśnik; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: Dobudowa do istniejącego budynku szpitala pawilonu o funkcji ginekologia i położni (ST-LU-KA/WNIOSEK/1449/2021). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a furniture call for tenders (CPV starting 39) from the same hospital within 1095 days. Window closes 2023-03-22.  
  **Happened** 2022-03-04, 347 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa sprzętu 1x użytku, szwów, opatrunków, endoprotez, implantów, narzędzi chirurgicznych i ortopedycznych dla SP ZOZ w Obornikach. [ted:114080-2022](https://ted.europa.eu/en/notice/-/detail/114080-2022)
- **Saw** 2021-05-26: Mazowieckie Centrum Rehabilitacji STOCER Sp. z o.o., building permit decision issued; application 2021-03-26, decision 2021-04-21; authority: Starosta Powiatu Piaseczno; place: Konstancin-Jeziorna; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: Przebudowa Budynku Głównego Szpitala w zakresie pomieszczeń na potr (ST-MZ-PI/WNIOSEK/13349/2021). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a furniture call for tenders (CPV starting 39) from the same hospital within 1095 days. Window closes 2023-05-26.  
  **Happened** 2021-10-27, 154 days later: Mazowieckie Centrum Rehabilitacji STOCER Sp. z o.o., Dostawa pierwszego wyposażenia dla pomieszczeń diagnostyki obrazowej, izby przyjęć i poradni w budynku Szpitala w Konstancinie-Jeziornie przy ul. Wierzejewskiego 12. [ted:546488-2021](https://ted.europa.eu/en/notice/-/detail/546488-2021)
- **Saw** 2021-09-10: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut Badawczy, building permit decision issued; application 2021-03-15, decision 2021-08-06; authority: Prezydent Miasta Warszawa - Ursynów; place: Warszawa; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: Pozwolenie na rozbudowę Zakładu Medycyny Nuklearnej w KEOiMN w budynku (ST-MZ-US/WNIOSEK/9315/2021). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a furniture call for tenders (CPV starting 39) from the same hospital within 1095 days. Window closes 2023-09-10.  
  **Happened** 2021-11-23, 74 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut Badawczy Oddział w Krakowie, Dostawa artykułów gospodarczych. [ted:596936-2021](https://ted.europa.eu/en/notice/-/detail/596936-2021)
- **Saw** 2022-11-18: Szpital Ogólny w Wysokiem Mazowieckiem, building permit decision issued; application 2022-09-12, decision 2022-10-14; authority: Starosta Powiatu Wysokie Mazowieckie; place: Wysokie Mazowieckie; building category VIII; budowa nowego/nowych obiektów budowlanych; works: Budowa fundamentu pod zbiornik ciekłego tlenu wraz z parownicą atmosfer (ST-PD-WM/WNIOSEK/6036/2022). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a furniture call for tenders (CPV starting 39) from the same hospital within 1095 days. Window closes 2024-11-17.  
  **Happened** 2024-04-22, 521 days later: Szpital Ogólny w Wysokiem Mazowieckiem, Zakup i dostawa wyposażenia, sprzętu i aparatury medycznej.. [ted:235251-2024](https://ted.europa.eu/en/notice/-/detail/235251-2024)
- **Saw** 2024-11-14: ZESPÓŁ OPIEKI ZDROWOTNEJ W CHEŁMNIE, building permit decision issued; application 2024-07-31, decision 2024-10-10; authority: Starosta Powiatu Chełmno; place: Chełmno; building category XI; budowa nowego/nowych obiektów budowlanych; works: budowa budynku poradni endoskopii przy ZOZ w Chełmnie (ST-KP-CH/WNIOSEK/7230/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a furniture call for tenders (CPV starting 39) from the same hospital within 1095 days. Window closes 2026-11-14.  
  **Happened** 2024-12-02, 18 days later: Zespół Opieki Zdrowotnej, Dostawa środków dezynfekcyjnych oraz środków czystości w podziale na zadania. [ted:734754-2024](https://ted.europa.eu/en/notice/-/detail/734754-2024)

Signals with no tender (false alarms): 2021-01-20 Szpital Miejski św. Jana Pawła II w Elblągu (ST-WM-EB/WNIOSEK/11930/2020); 2022-01-31 Szpital Miejski w Miastku Sp. z o.o. (ST-PM-BY/WNIOSEK/12528/2021); 2022-12-20 Szpital Powiatowy im. prof. Romana Drewsa w Chodzieży (ST-WK-CH/WNIOSEK/22632/2022).
Tenders with no signal (misses): [bzp:2026/BZP_00565099/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4c81-322b-0374-9ef4-5c0001e80e52) 2026-11-27; [bzp:2026/BZP_00562115/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4bb3-36f3-9954-9ef4-5c0001e7fc9e) 2026-11-26; [bzp:2026/BZP_00559605/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4aee-0cd7-9a74-9ef4-5c0001e7ebfd) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
