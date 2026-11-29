# PARTIAL: PL: building permit application for a larger hospital job (GUNB register) -> medical equipment call from the same hospital

**Idea.** After the permit application for a new block, ward or extension the hospital fits it out: medical equipment calls (CPV 3311, 3312, 3315 to 3319).
**Rule.** If a building permit application for a larger hospital job is filed (GUNB register), expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** RWDZ, register of building permit applications and decisions of the Polish building supervision office (GUNB), bulk CSV per voivodeship, open, no key

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 1296 in the file, 810 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 724 of 810 (95% interval 87% to 91%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 36.0 days; middle half 12.0 to 127.0; 55% at least 30 days ahead (n=724) |
| Real tenders in scope | 22184; caught 15618 (70%); missed 6566 |
| Of those in Viran's dataset | 89 in scope, 74 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1081 | 84% (909) | 51% (11251 of 22184) | n/a |
| balanced | 730 | 810 | 89% (724) | 70% (15618 of 22184) | n/a |
| wide | 1095 | 561 | 93% (520) | 79% (17451 of 22184) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 810 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 87% to 91% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 1296 of 1296 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-19: before 88% (499 of 567), after 93% (225 of 243)

## Leakage
- Signals with any linked tender: 1220. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 109 (15%). Signals dated by an archive copy or an estimate: 1296. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-19: before 88% (499 of 567), after 93% (225 of 243). Holds.

## Organisations
- 480 organisations in the signals, 480 found as buyers in the corpus (480 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-09: Szpital Wojewódzki im. Kardynała Stefana Wyszyńskiego w Łomży, building permit application filed; application 2022-02-02, decision 2022-03-09; authority: Prezydent Miasta Łomża; place: Łomża; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: Przebudowa pomieszczeń I piętra Pawilonu H oraz łącznika G na potrzeby Pododdziału  (ST-PD-LM/WNIOSEK/805/2022). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a larger hospital job is filed (GUNB register), expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2024-03-08.  
  **Happened** 2022-03-21, 12 days later: Szpital Wojewódzki im. Kardynała Stefana Wyszyńskiego w Łomży, Dostawa aparatury i sprzętu medycznego dla Szpitala Wojewódzkiego im. Kardynała Stefana Wyszyńskiego w Łomży. [ted:146015-2022](https://ted.europa.eu/en/notice/-/detail/146015-2022)
- **Saw** 2022-03-21: Szpital Matki Bożej Nieustającej Pomocy w Wołominie, building permit application filed; application 2022-02-14, decision 2022-03-01; authority: Starosta Powiatu Wołomin; place: Wołomin; building category XVII; budowa nowego/nowych obiektów budowlanych; works: Budowa budynku garażowego dla 4 karetek pogotowia. (ST-MZ-WM/WNIOSEK/4760/2022). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a larger hospital job is filed (GUNB register), expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2024-03-20.  
  **Happened** 2022-07-26, 127 days later: Szpital Matki Bożej Nieustającej Pomocy w Wołominie, Dostawa implantów i innych materiałów ortopedycznych dla szpitala w Wołominie w podziale na zadania. [ted:405529-2022](https://ted.europa.eu/en/notice/-/detail/405529-2022)
- **Saw** 2024-03-22: Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, building permit application filed; application 2024-02-16, decision 2024-03-21; authority: Prezydent Miasta Biała Podlaska; place: Biała Podlaska; building category VIII; budowa nowego/nowych obiektów budowlanych; works: budowa tablicy informacyjnej (ST-LU-BP/WNIOSEK/1556/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a larger hospital job is filed (GUNB register), expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-03-22.  
  **Happened** 2024-03-26, 4 days later: Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, Dostawa podłoży wzrostowych do posiewów krwi do oferowanego aparatu wraz z najmem analizatora do posiewów krwi, testów do diagnostyki patogennych szczepów izolowanych z kału, odczynników chemicznych do wykrywania mechanizmów oporności(...), w podziale na 6 części.. [ted:179808-2024](https://ted.europa.eu/en/notice/-/detail/179808-2024)
- **Saw** 2024-05-28: Szpital Specjalistyczny im. Henryka Klimontowicza w Gorlicach, building permit application filed; application 2024-04-23, decision 2024-05-24; authority: Starosta Powiatu Gorlice; place: Gorlice; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: Rozbudowa budynku Głównego Szpitala (ST-MA-GO/WNIOSEK/7533/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a larger hospital job is filed (GUNB register), expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-05-28.  
  **Happened** 2025-05-15, 352 days later: Szpital Specjalistyczny im. Henryka Klimontowicza w Gorlicach, Sprzęt medyczny jednorazowego użytku anestezjologiczny.. [bzp:2025/BZP_00233206/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd93a9-dae7-c185-eaaa-350001a45d15)
- **Saw** 2024-11-06: Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Ostrowi Mazowieckiej, building permit application filed; application 2024-10-02, decision 2024-10-31; authority: Starosta Powiatu Ostrowia Mazowiecka; place: Ostrów Mazowiecka; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: rozbudowa istniejącego budynku szpitala poprzed dobudowę b (ST-MZ-OM/WNIOSEK/34000/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If a building permit application for a larger hospital job is filed (GUNB register), expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-11-06.  
  **Happened** 2024-12-12, 36 days later: Zespół Zakładów Opieki Zdrowotnej, Dostawa implantów dla ZZOZ w Wadowicach. [ted:758939-2024](https://ted.europa.eu/en/notice/-/detail/758939-2024)

Signals with no tender (false alarms): 2021-01-04 SPZOZ RYPIN (ST-KP-RY/WNIOSEK/17457/2020); 2021-12-30 Szpital dla Nerwowo i Psychicznie Chorych im. Stanisława Kryzana (ST-PM-SG/WNIOSEK/180/2022); 2023-03-14 Szpital Rejonowy w Raciborzu im. dr Józefa Rostka (ST-SL-RA/WNIOSEK/2037/2023).
Tenders with no signal (misses): [ted:827601-2026](https://ted.europa.eu/en/notice/-/detail/827601-2026) 2026-11-27; [ted:821004-2026](https://ted.europa.eu/en/notice/-/detail/821004-2026) 2026-11-26; [ted:821276-2026](https://ted.europa.eu/en/notice/-/detail/821276-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
