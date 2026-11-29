# PROVEN: Czechia: design-documentation contracts in the contract register

**Idea.** When a Czech public buyer orders design documentation that names a project, the works tender for that project follows from the same buyer.
**Rule.** If a Czech public buyer publishes a design-documentation contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr smluv (Czech contract register), monthly open-data dumps

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 35458 in the file, 16241 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 1742 of 16241 (95% interval 10% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.4% (organisation level; after the signal: 11%; n=7471) |
| Baseline 2: matched organisations without the signal | 0.1% (295 control organisations) |
| Same organisations, same length of time just before the signal | 0.2% |
| Lift over random days | 4.71 (95% interval 4.01 to 5.52) |
| Lift over matched organisations | 76.76 (95% interval 50.77 to 116.07) |
| Lead time (signal to tender) | median 330.0 days; middle half 171.2 to 510.0; 97% at least 30 days ahead (n=1742) |
| Real tenders in scope | 237834; caught 4705 (2.0%); missed 233129 |
| Of those in Viran's dataset | 214 in scope, 4 caught |

## What to tune: how specific the project name must be (0.3 = one distinctive word, 0.6 = two, 0.9 = three or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 9399 | 9.5% (889) | 0.9% (2264 of 237834) | 5.23 |
| balanced | 0.6 | 16241 | 11% (1742) | 2.0% (4705 of 237834) | 4.71 |
| wide | 0.3 | 20068 | 12% (2490) | 3.1% (7344 of 237834) | 3.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 16241 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 11% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.71 (95% interval 4.01 to 5.52) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 76.76 (95% interval 50.77 to 116.07) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 330.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 11% (1244 of 11688), after 11% (498 of 4553)

## Leakage
- Signals with any linked tender: 3366. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 11% (1244 of 11688), after 11% (498 of 4553). Holds.

## Organisations
- 2294 organisations in the signals, 1814 found as buyers in the corpus (515 exact name, 31 by name inside name, 157 by key words, 1111 by national id); 480 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-01: Dopravní společnost Zlín-Otrokovice, s.r.o., měnírny DSZO - objednávka (RS-17253699). [source](https://smlouvy.gov.cz/smlouva/18567255)  
  **Predicted** If a Czech public buyer publishes a design-documentation contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 730 days. Window closes 2023-12-01.  
  **Happened** 2023-04-25, 510 days later: Dopravní společnost Zlín-Otrokovice, s.r.o. IČO 60730153, Doplnění a sjednocení dálkového ovládání měníren. [czrvz:RVZ2400120847](https://nen.nipez.cz/Zadavaci_postup/N006-23-V00011503)
- **Saw** 2022-05-17: statutární město Děčín, ZŠ Děčín IV, Máchovo nám. - výměna střešního pláště (RS-18955443). [source](https://smlouvy.gov.cz/smlouva/20366763)  
  **Predicted** If a Czech public buyer publishes a design-documentation contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 730 days. Window closes 2024-05-16.  
  **Happened** 2023-04-12, 330 days later: Statutární město Děčín IČO 00261238, Výměna střešního pláště a bleskosvodné soustavy objektu ZŠ Děčín IV, Máchovo nám.. [czvvz:F2023-014337](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-014337)
- **Saw** 2023-01-16: Královéhradecký kraj, +AD - II/318 Častolovice, obchvat (RS-21527705). [source](https://smlouvy.gov.cz/smlouva/23102117)  
  **Predicted** If a Czech public buyer publishes a design-documentation contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 730 days. Window closes 2025-01-15.  
  **Happened** 2024-10-04, 627 days later: Královéhradecký kraj IČO 70889546, „Technický dozor stavebníka a koordinátora BOZP na stavební akci II/318 Častolovice, obchvat“ v rámci projektu „Rozšíření strategické průmyslové zóny Solnice – Kvasiny a zlepšení veřejné infrastruktury v Královéhradeckém regionu“. [czrvz:RVZ2500072234](https://isvz.nipez.cz/opendata#RVZ2500072234)
- **Saw** 2023-12-08: Státní oblastní archiv v Praze, SOkA Mělník (RS-25038891). [source](https://smlouvy.gov.cz/smlouva/26803347)  
  **Predicted** If a Czech public buyer publishes a design-documentation contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 730 days. Window closes 2025-12-07.  
  **Happened** 2024-03-05, 88 days later: Státní oblastní archiv v Praze IČO 70979391, Úklid objektů SOA Praha. [czrvz:RVZ2400135217](https://nen.nipez.cz/Zadavaci_postup/N006-24-V00001934-004)
- **Saw** 2024-05-07: Moravskoslezský kraj, Stavební úpravy objektu na Divadelní ulici (Základní umělecká škola, Rýmařov, Čapkova 6, příspěvková organizace) (RS-26732639). [source](https://smlouvy.gov.cz/smlouva/28600631)  
  **Predicted** If a Czech public buyer publishes a design-documentation contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 730 days. Window closes 2026-05-07.  
  **Happened** 2024-10-25, 171 days later: Moravskoslezský kraj IČO 70890692, Zpracování projektové dokumentace ”Stavební úpravy objektů na ulicích Divadelní a Čapkova‟. [czrvz:RVZ2500097775](https://nen.nipez.cz/Zadavaci_postup/N006-24-V00034553)

Signals with no tender (false alarms): 2021-07-01 Statutární město Ostrava, městský obvod Ostrava-Jih (RS-15871999); 2022-09-26 Statutární město Ostrava, městský obvod Ostrava-Jih (RS-20278529); 2023-11-06 Město Jindřichův Hradec (RS-24630315).
Tenders with no signal (misses): [ted:749301-2026](https://ted.europa.eu/en/notice/-/detail/749301-2026) 2026-10-29; [ted:749646-2026](https://ted.europa.eu/en/notice/-/detail/749646-2026) 2026-10-29; [ted:750074-2026](https://ted.europa.eu/en/notice/-/detail/750074-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-03 to 2026-10-29; plus lab/corpus_extra/w4-precursors-czsk-national-ds.jsonl (194888 tenders). Thresholds: lab/bench.py, top of file.
