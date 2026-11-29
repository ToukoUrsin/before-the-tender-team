# DEAD: Czechia: site-supervision contracts in the contract register

**Idea.** When a Czech public buyer orders site supervision that names a project, a tender for that project follows from the same buyer.
**Rule.** If a Czech public buyer publishes a site-supervision contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr smluv (Czech contract register), monthly open-data dumps

**Verdict: DEAD.** almost never followed by a tender: 3.6% of 5701, interval tops out at 4.2%

| | |
|---|---|
| Signals | 11535 in the file, 5701 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.6%: 207 of 5701 (95% interval 3.2% to 4.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.2% (organisation level; after the signal: 3.6%; n=5570) |
| Baseline 2: matched organisations without the signal | 0.1% (522 control organisations) |
| Same organisations, same length of time just before the signal | 0.2% |
| Lift over random days | 3.10 (95% interval 2.35 to 4.09) |
| Lift over matched organisations | 31.92 (95% interval 14.64 to 69.63) |
| Lead time (signal to tender) | median 201.0 days; middle half 68.5 to 344.0; 86% at least 30 days ahead (n=207) |
| Real tenders in scope | 205199; caught 577 (0.3%); missed 204622 |
| Of those in Viran's dataset | 182 in scope, 0 caught |

## What to tune: how specific the project name must be (0.3 = one distinctive word, 0.6 = two, 0.9 = three or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 3315 | 3.0% (98) | 0.1% (286 of 205199) | 3.08 |
| balanced | 0.6 | 5701 | 3.6% (207) | 0.3% (577 of 205199) | 3.10 |
| wide | 0.3 | 7048 | 4.6% (324) | 0.5% (1014 of 205199) | 2.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5701 scoreable signals (need 30)
- FAIL **hit rate**: 3.6%, 95% interval 3.2% to 4.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.10 (95% interval 2.35 to 4.09) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.92 (95% interval 14.64 to 69.63) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 201.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 3.7% (121 of 3270), after 3.5% (86 of 2431)

## Leakage
- Signals with any linked tender: 416. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 3.7% (121 of 3270), after 3.5% (86 of 2431). Holds.

## Organisations
- 1147 organisations in the signals, 1006 found as buyers in the corpus (237 exact name, 16 by name inside name, 61 by key words, 692 by national id); 141 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-20: Statutární město Brno, městská část Brno - Královo Pole, stavebníka při opravách volných bytů (RS-19633883). [source](https://smlouvy.gov.cz/smlouva/21103515)  
  **Predicted** If a Czech public buyer publishes a site-supervision contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-01-11.  
  **Happened** 2023-10-09, 446 days later: Statutární město Brno IČO 44992785, Dynamický nákupní systém na opravy volných bytů a nebytových prostor v bytových domech. [czvvz:F2023-044621](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-044621)
- **Saw** 2022-10-26: Svazek vodovodů a kanalizací Ivančice, Oddílná kanalizace Babice u Rosic (RS-20607837). [source](https://smlouvy.gov.cz/smlouva/22128977)  
  **Predicted** If a Czech public buyer publishes a site-supervision contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-04-18.  
  **Happened** 2023-05-15, 201 days later: Svazek vodovodů a kanalizací Ivančice IČO 49458892, Oddílná kanalizace Babice u Rosic. [czvvz:F2023-020273](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-020273)
- **Saw** 2023-04-05: Technická správa komunikací hl. m. Prahy, a.s., CYKLO KAČEROV-KAMÝK, etapa I Kačerov-U Labutě, č. akce 2950061 – zajištění (RS-22393309). [source](https://smlouvy.gov.cz/smlouva/24015093)  
  **Predicted** If a Czech public buyer publishes a site-supervision contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-09-26.  
  **Happened** 2023-04-24, 19 days later: Technická správa komunikací hl. m. Prahy, a.s. IČO 03447286, „Cyklo Kačerov-Kamýk, 1. etapa Kačerov – U Labutě, číslo akce: 2950061/1". [czrvz:RVZ2500190155](https://tenderarena.cz/dodavatel/zakazka/577471)
- **Saw** 2023-12-21: LANŠKROUNSKO, Cyklostezka Lanškroun - Luková (RS-25238083). [source](https://smlouvy.gov.cz/smlouva/27029551)  
  **Predicted** If a Czech public buyer publishes a site-supervision contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2025-06-13.  
  **Happened** 2024-02-27, 68 days later: LANŠKROUNSKO IČO 70902640, „Cyklostezka s pěším provozem Lanškroun - Luková“. [czrvz:RVZ2400137473](https://nen.nipez.cz/Zadavaci_postup/N006-24-V00005185)
- **Saw** 2024-07-16: Olomouc - vazební věznice (Vězeňská služba České republiky), eskortní dvůr (RS-27589244). [source](https://smlouvy.gov.cz/smlouva/29493380)  
  **Predicted** If a Czech public buyer publishes a site-supervision contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-01-07.  
  **Happened** 2025-06-23, 342 days later: Vězeňská služba České republiky IČO 00212423, Olomouc dvůr. [czrvz:RVZ2500212605](https://nen.nipez.cz/Zadavaci_postup/N006-25-V00010660)

Signals with no tender (false alarms): 2021-07-01 Správa a údržba silnic Plzeňského kraje, příspěvková organizace (RS-15873855); 2023-01-03 Domov důchodců Dobrá Voda (RS-21386933); 2024-05-03 Město Český Těšín (RS-26707315).
Tenders with no signal (misses): [ted:749301-2026](https://ted.europa.eu/en/notice/-/detail/749301-2026) 2026-10-29; [ted:749646-2026](https://ted.europa.eu/en/notice/-/detail/749646-2026) 2026-10-29; [ted:750074-2026](https://ted.europa.eu/en/notice/-/detail/750074-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-03 to 2026-10-29; plus lab/corpus_extra/w4-precursors-czsk-national-ds.jsonl (194888 tenders). Thresholds: lab/bench.py, top of file.
