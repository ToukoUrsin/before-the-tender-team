# DEAD: BfArM field safety notice for a device model: its known owners tender the same device class

**Idea.** When a ventilator, pump, heart-support or anaesthesia model gets a field safety corrective action in Europe, the hospitals known to own that model tender a replacement.
**Rule.** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the BfArM list, expect its call for tenders in the same device class within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BfArM list of manufacturers' customer notices (Kundeninformationen, field safety notices), joined to model names in TED notices

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.94, interval 0.86 to 1.02, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3235 in the file, 2288 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 730 of 2288 (95% interval 30% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 32%; n=2288) |
| Baseline 2: matched organisations without the signal | 14% (1406 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 0.94 (95% interval 0.86 to 1.02) |
| Lift over matched organisations | 2.24 (95% interval 1.99 to 2.51) |
| Lead time (signal to tender) | median 124.0 days; middle half 45.0 to 222.8; 81% at least 30 days ahead (n=730) |
| Real tenders in scope | 65679; caught 2099 (3.2%); missed 63580 |
| Of those in Viran's dataset | 781 in scope, 33 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2680 | 22% (590) | 2.1% (1378 of 65679) | 0.98 |
| balanced | 365 | 2288 | 32% (730) | 3.2% (2099 of 65679) | 0.94 |
| wide | 540 | 2140 | 39% (826) | 3.8% (2498 of 65679) | 0.93 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2288 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 30% to 34% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.94 (95% interval 0.86 to 1.02) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.24 (95% interval 1.99 to 2.51) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 124.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-08: before 32% (534 of 1667), after 32% (196 of 621)

## Leakage
- Signals with any linked tender: 1265. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (3.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-08: before 32% (534 of 1667), after 32% (196 of 621). Does not hold.

## Organisations
- 928 organisations in the signals, 921 found as buyers in the corpus (903 exact name, 13 by name inside name, 5 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-03: MINISTERUL APARARII - UNITATEA MILITARA 02497 PITESTI, BfArM customer notice BfArM 28286/21 (Maquet Critical Care AB): Dringende Sicherheitsinformation zu Flow-i C20, Flow-i C30, Flow-i C40, Flow-c, Flow-e von. Owner evidence: TED notice 611035-2021 of 2021-11-30 names the model.. [source](https://www.bfarm.de/SharedDocs/Kundeninfos/DE/12/2022/28286-21_kundeninfo_de.pdf)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the BfArM list, expect its call for tenders in the same device class within 365 days. Window closes 2023-05-03.  
  **Happened** 2022-06-17, 45 days later: MINISTERUL APARARII - UNITATEA MILITARA 02464 BUCURESTI, Aparatură medicală 5 (Audiometru clinic cu impedanță și cameră audiometrie, ecograf pentru ginecologie, aparat de anestezie, ventilator, aspirator chirurgical de putere mare). [ted:324433-2022](https://ted.europa.eu/en/notice/-/detail/324433-2022)
- **Saw** 2023-09-01: Szpital Uniwersytecki nr 2 im. dr Jana Biziela w Bydgoszczy, BfArM customer notice BfArM 25501/23 (B. Braun Melsungen AG): Dringende Sicherheitsinformation zu Original Perfusor Line von B. Braun Melsungen AG . Owner evidence: TED notice 53831-2023 of 2023-01-27 names the model.. [source](https://www.bfarm.de/SharedDocs/Kundeninfos/DE/07/2023/25501-23_kundeninfo_de.pdf)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the BfArM list, expect its call for tenders in the same device class within 365 days. Window closes 2024-08-31.  
  **Happened** 2024-01-03, 124 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej - Szpital Uniwersytecki nr 2 im. dr Jana Biziela w Bydgoszczy, Dostawa rękawic diagnostycznych i chirurgicznych oraz innego drobnego sprzętu medycznego. [ted:4171-2024](https://ted.europa.eu/en/notice/-/detail/4171-2024)
- **Saw** 2023-12-23: Szpital Miejski w Zabrzu Sp. z o.o., BfArM customer notice BfArM 37756/23 (Maquet Critical Care AB): Dringende Sicherheitsinformation zu Flow-i C20, Flow-i C30, Flow-i C40, Flow-c, Flow-e von. Owner evidence: TED notice 66968-2020 of 2020-02-11 names the model.. [source](https://www.bfarm.de/SharedDocs/Kundeninfos/DE/12/2023/37756-23_kundeninfo_de.pdf)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the BfArM list, expect its call for tenders in the same device class within 365 days. Window closes 2024-12-22.  
  **Happened** 2024-10-17, 299 days later: Szpital Miejski w Zabrzu Sp. z o.o., SUKCESYWNE DOSTAWY WYROBÓW MEDYCZNYCH JEDNORAZOWEGO I WIELORAZOWEGO UŻYTKU. [ted:630410-2024](https://ted.europa.eu/en/notice/-/detail/630410-2024)
- **Saw** 2025-05-23: Zagłębiowskie Centrum Onkologii Szpital Specjalistyczny im. Sz. Starkiewicza w Dąbrowie Górniczej, BfArM customer notice BfArM 19255/25 (WEINMANN Emergency Medical Technology GmbH + Co. KG): Dringende Sicherheitsinformation zu Medumat Standard 2 von WEINMANN Emergency Medical Tech. Owner evidence: TED notice 217063-2024 of 2024-04-12 names the model.. [source](https://www.bfarm.de/SharedDocs/Kundeninfos/DE/12/2025/19255-25_kundeninfo_de.pdf)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the BfArM list, expect its call for tenders in the same device class within 365 days. Window closes 2026-05-23.  
  **Happened** 2025-06-04, 12 days later: Zagłębiowskie Centrum Onkologii Szpital Specjalistyczny im. Sz. Starkiewicza w Dąbrowie Górniczej, Zakup sprzętu medycznego dla Szpitalnego Oddziału Ratunkowego. [ted:360327-2025](https://ted.europa.eu/en/notice/-/detail/360327-2025)
- **Saw** 2025-10-17: UM 0929 Bucuresti, BfArM customer notice BfArM 49469/25 (Thoratec Switzerland GmbH): Dringende Sicherheitsinformation zu CentriMag Blood Pumping System von Thoratec Switzerlan. Owner evidence: TED notice 635808-2022 of 2022-11-16 names the model.. [source](https://www.bfarm.de/SharedDocs/Kundeninfos/DE/12/2025/49469-25_kundeninfo_de.pdf)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the BfArM list, expect its call for tenders in the same device class within 365 days. Window closes 2026-10-17.  
  **Happened** 2026-05-27, 222 days later: UM 0929 Bucuresti, Furnizare consumabile pentru dispozitiv ECMO. [ted:358504-2026](https://ted.europa.eu/en/notice/-/detail/358504-2026)

Signals with no tender (false alarms): 2021-02-03 Kreis Mettmann – Der Landrat, Amt 10 -Zentrale Vergabestelle-; 2023-01-25 Zuglói Egészségügyi Szolgálat; 2024-05-28 A.S.S.T. degli Spedali Civili di Brescia.
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824715-2026](https://ted.europa.eu/en/notice/-/detail/824715-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
