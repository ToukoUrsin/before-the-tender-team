# PROVEN: Czechia: joint-procurement agreements in the contract register

**Idea.** When Czech public buyers sign a joint-procurement agreement that names a purchase, the tender for it follows.
**Rule.** If a Czech public buyer publishes a joint or central procurement agreement that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr smluv (Czech contract register), monthly open-data dumps

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1035 in the file, 370 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 58 of 370 (95% interval 12% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.2% (organisation level; after the signal: 16%; n=370) |
| Baseline 2: matched organisations without the signal | 0.9% (313 control organisations) |
| Same organisations, same length of time just before the signal | 1.8% |
| Lift over random days | 3.61 (95% interval 2.12 to 6.14) |
| Lift over matched organisations | 15.81 (95% interval 5.58 to 44.77) |
| Lead time (signal to tender) | median 61.0 days; middle half 21.8 to 308.8; 71% at least 30 days ahead (n=58) |
| Real tenders in scope | 112134; caught 258 (0.2%); missed 111876 |
| Of those in Viran's dataset | 117 in scope, 0 caught |

## What to tune: how specific the project name must be (0.3 = one distinctive word, 0.6 = two, 0.9 = three or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 203 | 16% (32) | 0.1% (165 of 112134) | 4.85 |
| balanced | 0.6 | 370 | 16% (58) | 0.2% (258 of 112134) | 3.61 |
| wide | 0.3 | 628 | 14% (85) | 0.3% (321 of 112134) | 1.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 370 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 12% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.61 (95% interval 2.12 to 6.14) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.81 (95% interval 5.58 to 44.77) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 13% (28 of 212), after 19% (30 of 158)

## Leakage
- Signals with any linked tender: 104. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 13% (28 of 212), after 19% (30 of 158). Holds.

## Organisations
- 178 organisations in the signals, 174 found as buyers in the corpus (44 exact name, 0 by name inside name, 8 by key words, 122 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-13: Správa a údržba silnic Pardubického kraje, Modernizace silnice III/305 23, Vraclav (RS-22449485). [source](https://smlouvy.gov.cz/smlouva/24073865)  
  **Predicted** If a Czech public buyer publishes a joint or central procurement agreement that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-10-04.  
  **Happened** 2023-06-07, 55 days later: Správa a údržba silnic Pardubického kraje IČO 00085031, Modernizace silnice III/305 23, Vraclav. [czvvz:F2023-024231](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-024231)
- **Saw** 2023-05-10: Zlínský kraj, Putujme Moravou a Slezskem Cyrilometodějskou stezkou (RS-22728829). [source](https://smlouvy.gov.cz/smlouva/24367365)  
  **Predicted** If a Czech public buyer publishes a joint or central procurement agreement that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-10-31.  
  **Happened** 2024-07-02, 419 days later: Zlínský kraj IČO 70891320, Informační publikace „Putujme Moravou a Slezskem Cyrilometodějskou stezkou". [czrvz:RVZ2400144354](https://nen.nipez.cz/Zadavaci_postup/N006-24-V00019987)
- **Saw** 2023-06-19: Krajská správa a údržba silnic Vysočiny, příspěvková organizace, veřejných zadavatelů - III/03824 Jihlava, ul. R. Havelky, Pražská (RS-23173475). [source](https://smlouvy.gov.cz/smlouva/24834211)  
  **Predicted** If a Czech public buyer publishes a joint or central procurement agreement that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-12-10.  
  **Happened** 2023-07-10, 21 days later: Krajská správa a údržba silnic Vysočiny, příspěvková organizace IČO 00090450, III/03824 Jihlava, ul. Romana Havelky, Pražská. [czvvz:F2023-029563](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-029563)
- **Saw** 2023-07-13: Město Trutnov, Nákup a nájem zařízení pro meření úsekové rychlosti (RS-23434799). [source](https://smlouvy.gov.cz/smlouva/25110087)  
  **Predicted** If a Czech public buyer publishes a joint or central procurement agreement that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2025-01-03.  
  **Happened** 2023-07-17, 4 days later: MĚSTO TRUTNOV IČO 00278360, Nákup a nájem zařízení pro měření úsekové rychlosti. [czvvz:F2023-030824](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-030824)
- **Saw** 2024-02-29: Karlovarský kraj, Zdravotnická záchranná služba Karlovarského kraje, příspěvková organizace (RS-25972879). [source](https://smlouvy.gov.cz/smlouva/27805035)  
  **Predicted** If a Czech public buyer publishes a joint or central procurement agreement that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2025-08-22.  
  **Happened** 2024-12-27, 302 days later: Karlovarský kraj IČO 70891168, „Letecká záchranná služba v Karlovarském kraji“ - zpracování projektové dokumentace. [czrvz:RVZ2500077174](https://isvz.nipez.cz/opendata#RVZ2500077174)

Signals with no tender (false alarms): 2021-07-01 KruV - RS (Kraj Vysočina) (RS-15885135); 2022-08-26 Jihočeský kraj (RS-19969087); 2024-02-29 Státní pozemkový úřad (RS-25981503).
Tenders with no signal (misses): [ted:750421-2026](https://ted.europa.eu/en/notice/-/detail/750421-2026) 2026-10-29; [ted:750466-2026](https://ted.europa.eu/en/notice/-/detail/750466-2026) 2026-10-29; [ted:750751-2026](https://ted.europa.eu/en/notice/-/detail/750751-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-03 to 2026-10-29; plus lab/corpus_extra/w4-precursors-czsk-national-ajf.jsonl (160512 tenders). Thresholds: lab/bench.py, top of file.
