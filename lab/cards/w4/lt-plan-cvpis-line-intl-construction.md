# PROVEN: Lithuania: 2023-2024 plan lines marked as international procedure, construction works (CPV 45)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line marked as an international procedure for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2032 in the file, 1867 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 274 of 1867 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 15%; n=1867) |
| Baseline 2: matched organisations without the signal | 0.5% (36 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 4.98 (95% interval 3.75 to 6.60) |
| Lift over matched organisations | 27.18 (95% interval 14.55 to 50.76) |
| Lead time (signal to tender) | median 51.5 days; middle half 11.0 to 125.0; 58% at least 30 days ahead (n=274) |
| Real tenders in scope | 2035; caught 476 (23%); missed 1559 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1867 | 12% (233) | 17% (349 of 2035) | 5.84 |
| balanced | 365 | 1867 | 15% (274) | 23% (476 of 2035) | 4.98 |
| wide | 540 | 1867 | 16% (303) | 28% (563 of 2035) | 4.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1867 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.98 (95% interval 3.75 to 6.60) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.18 (95% interval 14.55 to 50.76) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-15: before 14% (209 of 1504), after 18% (65 of 363)

## Leakage
- Signals with any linked tender: 324. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 48 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-15: before 14% (209 of 1504), after 18% (65 of 363). Holds.

## Organisations
- 307 organisations in the signals, 223 found as buyers in the corpus (21 exact name, 1 by name inside name, 7 by key words, 194 by national id); 84 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-13: Akcinė bendrovė Klaipėdos valstybinio jūrų uosto direkcija, Objekto „KVJU š. bangolaužio ir p. bangolaužio rekonstravimas ir dalies Kuršių nerijos šlaito tvirtinimas“ 125,3 m ilgio povandeninės atraminės sienutės prie p. bangolaužio statybos darbai | CPV 45241100 45243200 | planned start: 2023-I ketv. - 2023-II ketv. | Atviras konkursas | value . (249863). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/249863?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-02-13.  
  **Happened** 2023-02-24, 11 days later: Akcinė bendrovė Klaipėdos valstybinio jūrų uosto direkcija, Objekto „KVJU š. bangolaužio ir p. bangolaužio rekonstravimas ir dalies Kuršių nerijos šlaito tvirtinimas“ 125,3 m ilgio povandeninės atraminės sienutės prie p. bangolaužio statybos darbai. [ted:118514-2023](https://ted.europa.eu/en/notice/-/detail/118514-2023)
- **Saw** 2023-12-22: Vilniaus universitetas, „Šilumos gamybai reikalingų siurblių gruntas - vanduo įrengimas, Nr. VU42“ | CPV 45232142 | planned start: 2023-IV ketv. - 2024-I ketv. | Atviras konkursas | value  (294108). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/294108?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-12-21.  
  **Happened** 2023-12-26, 4 days later: Vilniaus universitetas, Šilumos gamybai reikalingų siurblių gruntas - vanduo įrengimas, Nr. VU42. [ted:788174-2023](https://ted.europa.eu/en/notice/-/detail/788174-2023)
- **Saw** 2024-01-08: Akcinė bendrovė "Via Lietuva", Krašto kelio Nr. 176 Pirčiupiai–Jašiūnai ruožo nuo 11,470 iki 14,325 km rekonstravimas | CPV 45233100 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value  (299528). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/299528?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-07.  
  **Happened** 2024-05-03, 116 days later: Akcinė bendrovė "Via Lietuva", Krašto kelio Nr. 176 Pirčiupiai – Jašiūnai ruožo nuo 11,470 iki 14,325 km rekonstravimo darbai. [ted:263905-2024](https://ted.europa.eu/en/notice/-/detail/263905-2024)
- **Saw** 2024-01-16: Infrastruktūros valdymo agentūra, 1.3.452.1.4.3 Specialiosios paskirties pastato Lietuvos didžiojo kunigaikščio Kęstučio motorizuotajame pėstininkų batalione Tauragės r. sav. Tauragės sen., Laužo k. 1 statybos darbų pirkimas | CPV 45216200 | planned start: 2024-I ketv. - 2024-II ketv. | Atviras konkursas | value  (302035). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/302035?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-15.  
  **Happened** 2024-03-07, 51 days later: Infrastruktūros valdymo agentūra, Specialiosios paskirties pastato Lietuvos didžiojo kunigaikščio Kęstučio pėstininkų batalione, Tauragės r. sav., Tauragės sen., Laužo k. 1, statybos darbai. [ted:138785-2024](https://ted.europa.eu/en/notice/-/detail/138785-2024)
- **Saw** 2024-05-02: Kauno miesto savivaldybės administracija, Ypatingos kategorijos negyvenamosios paskirties pastatų elektrotechnikos ir elektroninių ryšių sistemų įrengimo darbai | CPV 45310000 45314000 | planned start: 2024-II ketv. - 2024-II ketv. | Ribotas konkursas | value 7438016,53 (334657). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/334657?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-05-02.  
  **Happened** 2024-11-29, 211 days later: Kauno miesto savivaldybės administracija, Negyvenamųjų pastatų paprastojo remonto darbų centralizuotas viešasis pirkimas, siekiant sukurti dinaminę pirkimo sistemą. [ted:728929-2024](https://ted.europa.eu/en/notice/-/detail/728929-2024)

Signals with no tender (false alarms): 2023-01-02 Šilalės rajono savivaldybės administracija (235650); 2023-04-28 Valstybės įmonė Valstybinių miškų urėdija (276887); 2024-03-08 Kretingos rajono savivaldybės administracija (320014).
Tenders with no signal (misses): [ted:826258-2026](https://ted.europa.eu/en/notice/-/detail/826258-2026) 2026-11-27; [ted:820588-2026](https://ted.europa.eu/en/notice/-/detail/820588-2026) 2026-11-26; [ted:822531-2026](https://ted.europa.eu/en/notice/-/detail/822531-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
