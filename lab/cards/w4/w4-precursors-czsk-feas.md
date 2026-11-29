# PARTIAL: Czechia: feasibility-study contracts in the contract register

**Idea.** When a Czech public buyer orders a feasibility study that names a project, the main tender for that project follows from the same buyer.
**Rule.** If a Czech public buyer publishes a feasibility-study contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr smluv (Czech contract register), monthly open-data dumps

**Verdict: PARTIAL.** fails: hit rate (9.6%, 95% interval 7.9% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1657 in the file, 948 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.6%: 91 of 948 (95% interval 7.9% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 9.6%; n=948) |
| Baseline 2: matched organisations without the signal | 0.3% (424 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 3.31 (95% interval 2.18 to 5.01) |
| Lift over matched organisations | 26.14 (95% interval 9.02 to 75.74) |
| Lead time (signal to tender) | median 287.0 days; middle half 172.5 to 408.5; 93% at least 30 days ahead (n=91) |
| Real tenders in scope | 180978; caught 321 (0.2%); missed 180657 |
| Of those in Viran's dataset | 187 in scope, 0 caught |

## What to tune: how specific the project name must be (0.3 = one distinctive word, 0.6 = two, 0.9 = three or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 563 | 8.7% (49) | 0.1% (156 of 180978) | 3.82 |
| balanced | 0.6 | 948 | 9.6% (91) | 0.2% (321 of 180978) | 3.31 |
| wide | 0.3 | 1222 | 12% (143) | 0.3% (554 of 180978) | 3.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 948 scoreable signals (need 30)
- FAIL **hit rate**: 9.6%, 95% interval 7.9% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.31 (95% interval 2.18 to 5.01) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.14 (95% interval 9.02 to 75.74) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 287.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 9.4% (58 of 618), after 10% (33 of 330)

## Leakage
- Signals with any linked tender: 162. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 9.4% (58 of 618), after 10% (33 of 330). Holds.

## Organisations
- 580 organisations in the signals, 529 found as buyers in the corpus (93 exact name, 2 by name inside name, 16 by key words, 418 by national id); 51 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-04: Jihočeské muzeum v Českých Budějovicích, a kompletní elektronické žádosti k akci: Návštěvnické a vzdělávací centrum v NKP Rodiště Jana Žižky v Trocnově (RS-20362261). [source](https://smlouvy.gov.cz/smlouva/21871373)  
  **Predicted** If a Czech public buyer publishes a feasibility-study contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-03-27.  
  **Happened** 2023-11-15, 407 days later: Jihočeské muzeum v Českých Budějovicích IČO 00073539, Návštěvnické a vzdělávací centrum v areálu NKP Rodiště Jana Žižky v Trocnově. [czrvz:RVZ2500188633](https://tenderarena.cz/dodavatel/zakazka/657596)
- **Saw** 2023-04-03: Statutární město Ostrava, městský obvod Moravská Ostrava a Přívoz, Hezky pěšky po Výstavní (RS-22350993). [source](https://smlouvy.gov.cz/smlouva/23970657)  
  **Predicted** If a Czech public buyer publishes a feasibility-study contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-09-24.  
  **Happened** 2024-01-15, 287 days later: Statutární město Ostrava IČO 00845451, Rekonstrukce chodníku ul. Výstavní. [czrvz:RVZ2500186128](https://tenderarena.cz/dodavatel/zakazka/675628)
- **Saw** 2023-04-24: Statutární město Jablonec nad Nisou, pro realizaci rekonstrukce datové infrastruktury MKDS v Jablonci nad Nisou (RS-22570533). [source](https://smlouvy.gov.cz/smlouva/24200589)  
  **Predicted** If a Czech public buyer publishes a feasibility-study contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-10-15.  
  **Happened** 2023-06-29, 66 days later: Statutární město Jablonec nad Nisou IČO 00262340, Poskytování datové konektivity MKDS. [czrvz:RVZ2400125254](https://nen.nipez.cz/Zadavaci_postup/N006-23-V00018747)
- **Saw** 2024-04-09: Město Jindřichův Hradec, Děbolín - spolkový dům (RS-26413835). [source](https://smlouvy.gov.cz/smlouva/28268131)  
  **Predicted** If a Czech public buyer publishes a feasibility-study contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2025-10-01.  
  **Happened** 2024-09-25, 169 days later: Město Jindřichův Hradec IČO 00246875, PD - Spolkový dům Děbolín. [czrvz:RVZ2400190261](https://nen.nipez.cz/Zadavaci_postup/N006-24-V00030170)
- **Saw** 2024-07-23: Základní škola Bystřice pod Hostýnem, Pod Dubíčkem, a žádosti o podporu na projekt: Multismyslová a relaxační místnost (RS-27661864). [source](https://smlouvy.gov.cz/smlouva/29569800)  
  **Predicted** If a Czech public buyer publishes a feasibility-study contract that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-01-14.  
  **Happened** 2025-11-28, 493 days later: Základní škola Bystřice pod Hostýnem, Pod Dubíčkem IČO 70859957, „ZŠ Bystřice pod Hostýnem, Pod Dubíčkem – Multismyslové a relaxační místnosti“ – stavební práce. [czrvz:RVZ2500221218](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00040585)

Signals with no tender (false alarms): 2021-07-08 TEPVOS, spol. s r.o. (RS-15917847); 2022-11-24 Regionální muzeum v Kolíně, příspěvková organizace (RS-20920537); 2024-01-29 Správa a údržba silnic Pardubického kraje (RS-25621951).
Tenders with no signal (misses): [ted:749301-2026](https://ted.europa.eu/en/notice/-/detail/749301-2026) 2026-10-29; [ted:749646-2026](https://ted.europa.eu/en/notice/-/detail/749646-2026) 2026-10-29; [ted:750074-2026](https://ted.europa.eu/en/notice/-/detail/750074-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-03 to 2026-10-29; plus lab/corpus_extra/w4-precursors-czsk-national-ajf.jsonl (160512 tenders). Thresholds: lab/bench.py, top of file.
