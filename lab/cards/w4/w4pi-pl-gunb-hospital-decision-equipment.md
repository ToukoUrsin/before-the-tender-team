# PARTIAL: PL: building permit decision for a larger hospital job (GUNB register) -> medical equipment call from the same hospital

**Idea.** After the permit for a new block, ward or extension the hospital fits it out: medical equipment calls (CPV 3311, 3312, 3315 to 3319; consumables and medicines not counted).
**Rule.** If the GUNB register shows a building permit decision for a larger hospital job, expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** RWDZ, register of building permit applications and decisions of the Polish building supervision office (GUNB), bulk CSV per voivodeship, open, no key

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 1296 in the file, 771 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 684 of 771 (95% interval 86% to 91%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 37.0 days; middle half 12.8 to 116.2; 56% at least 30 days ahead (n=684) |
| Real tenders in scope | 22165; caught 15249 (69%); missed 6916 |
| Of those in Viran's dataset | 89 in scope, 71 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1058 | 83% (883) | 50% (11150 of 22165) | n/a |
| balanced | 730 | 771 | 89% (684) | 69% (15249 of 22165) | n/a |
| wide | 1095 | 557 | 92% (511) | 77% (17146 of 22165) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 771 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 86% to 91% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 1296 of 1296 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 37.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-17: before 87% (470 of 540), after 93% (214 of 231)

## Leakage
- Signals with any linked tender: 1197. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 103 (15%). Signals dated by an archive copy or an estimate: 1296. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-17: before 87% (470 of 540), after 93% (214 of 231). Holds.

## Organisations
- 480 organisations in the signals, 480 found as buyers in the corpus (480 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-10: Szpital Powiatowy w Kętrzynie, building permit decision issued; application 2022-11-22, decision 2023-02-03; authority: Starosta Powiatu Kętrzyn; place: Kętrzyn; building category XVIII; budowa nowego/nowych obiektów budowlanych; works: Budowa magazynu na gaz medyczny (ST-WM-KE/WNIOSEK/8971/2022). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2025-03-09.  
  **Happened** 2024-01-22, 318 days later: Szpital Powiatowy, Dostawa aparatu USG dla Szpitala Powiatowego w Chrzanowie. [ted:42174-2024](https://ted.europa.eu/en/notice/-/detail/42174-2024)
- **Saw** 2024-02-27: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W SZERZYNACH, building permit decision issued; application 2023-12-20, decision 2024-01-23; authority: Starosta Powiatu Tarnów; place: Szerzyny; building category III; budowa nowego/nowych obiektów budowlanych; works: budynek garażowy z infrastrukturą techniczną (ST-MA-TA/WNIOSEK/22467/2023). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-02-26.  
  **Happened** 2024-03-01, 3 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawę sprzętu dla pracowni endoskopii. [ted:126963-2024](https://ted.europa.eu/en/notice/-/detail/126963-2024)
- **Saw** 2024-07-05: Wojewódzki Szpital im. Zofii z Zamoyskich Tarnowskiej w Tarnobrzegu, building permit decision issued; application 2024-05-13, decision 2024-05-31; authority: Prezydent Miasta Tarnobrzeg; place: Tarnobrzeg; building category XI; wykonanie robót budowlanych innych niż wymienione powyżej; works: przebudowa szpitalnego oddziału ratunkowego w budynku E (ST-PK-TR/WNIOSEK/4367/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-07-05.  
  **Happened** 2024-10-29, 116 days later: Wojewódzki Szpital im. Zofii z Zamoyskich Tarnowskiej w Tarnobrzegu, Dostawa sprzętu medycznego do zabiegów elektroterapii kardiologicznej
dla Wojewódzkiego Szpitala im. Zofii z Zamoyskich Tarnowskiej w Tarnobrzegu. [ted:656169-2024](https://ted.europa.eu/en/notice/-/detail/656169-2024)
- **Saw** 2024-07-30: Szpital Specjalistyczny w Pile im. Stanisława Staszica, building permit decision issued; application 2024-06-14, decision 2024-06-25; authority: Starosta Powiatu Piła; place: Piła; building category XI; rozbudowa istniejącego/istniejących obiektów budowlanych; works: przebudowa, rozbudowa i nadbudowa prosektorium i patomorfologii wraz z modernizacją częś (ST-WK-PI/WNIOSEK/12558/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-07-30.  
  **Happened** 2024-09-05, 37 days later: Szpital Specjalistyczny w Pile im. Stanisława Staszica, WYPOSAŻENIE PROSEKTORIUM. [ted:532614-2024](https://ted.europa.eu/en/notice/-/detail/532614-2024)
- **Saw** 2024-09-13: SAMODZIELNY PUBLICZNY SPECJALISTYCZNY ZAKŁAD OPIEKI ZDROWOTNEJ „ZDROJE” W SZCZECINIE, building permit decision issued; application 2024-06-19, decision 2024-08-09; authority: Prezydent Miasta Szczecin; place: Szczecin; building category VIII; wykonanie robót budowlanych innych niż wymienione powyżej; works: Przebudowa i remont pawilonu nr 18 na potrzeby Oddziału Psychiatrii Dziecięce (ST-ZP-SC/WNIOSEK/4819/2024). [source](https://wyszukiwarka.gunb.gov.pl/pobranie.html)  
  **Predicted** If the GUNB register shows a building permit decision for a larger hospital job, expect a medical equipment call for tenders (CPV 3311, 3312, 3315 to 3319) from the same hospital within 1095 days. Window closes 2026-09-13.  
  **Happened** 2024-09-25, 12 days later: Samodzielny Publiczny Specjalistyczny Zakład Opieki Zdrowotnej, Zakup i dostawy produktów leczniczych, gazów medycznych, płynów infuzyjnych oraz materiałów do prowadzenia terapii nerkozastępczej wraz z dzierżawą aparatu nerkozastępczego. [ted:576630-2024](https://ted.europa.eu/en/notice/-/detail/576630-2024)

Signals with no tender (false alarms): 2021-01-21 SPZOZ RYPIN (ST-KP-RY/WNIOSEK/17457/2020); 2022-02-09 Szpital dla Nerwowo i Psychicznie Chorych im. Stanisława Kryzana (ST-PM-SG/WNIOSEK/180/2022); 2023-04-12 Samodzielny Publiczny Szpital dla Nerwowo i Psychicznie Chorych w Międzyrzeczu (ST-LB-MI/WNIOSEK/724/2023).
Tenders with no signal (misses): [ted:827601-2026](https://ted.europa.eu/en/notice/-/detail/827601-2026) 2026-11-27; [ted:821004-2026](https://ted.europa.eu/en/notice/-/detail/821004-2026) 2026-11-26; [ted:821276-2026](https://ted.europa.eu/en/notice/-/detail/821276-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
