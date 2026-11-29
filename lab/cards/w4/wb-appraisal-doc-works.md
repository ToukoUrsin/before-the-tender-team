# PROVEN: World Bank: appraisal document at board approval, then the first works tender

**Idea.** When the board approves a project its appraisal document is published; the first works tender quoting the project number comes about 14 months later.
**Rule.** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2074 in the file, 1861 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 402 of 1861 (95% interval 20% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 62%; n=1665) |
| Baseline 2: matched organisations without the signal | 38% (145 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.81 (95% interval 1.68 to 1.95) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.33 (95% interval 1.08 to 1.64) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 45 of 955 codes ever seen in a notice |
| Lead time (signal to tender) | median 447.5 days; middle half 286.2 to 574.5; 99% at least 30 days ahead (n=402) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2036 | 8.3% (169) | n/a (0 of 0) | 1.41 |
| balanced | 730 | 1861 | 22% (402) | n/a (0 of 0) | 1.81 |
| wide | 1095 | 1674 | 34% (572) | n/a (0 of 0) | 2.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1861 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 20% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 45 of 955 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.81 (95% interval 1.68 to 1.95) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 447.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-31: before 20% (266 of 1306), after 24% (136 of 555)

## Leakage
- Signals with any linked tender: 955. Tender on or before the signal (and none after): 8. Same procedure as the signal: 0. Share not ahead: 0.8%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 955; already in a notice on or before the signal date: 45; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-31: before 20% (266 of 1306), after 24% (136 of 555). Holds.

## Organisations
- 2074 organisations in the signals, 1831 found as buyers in the corpus (954 exact name, 0 by name inside name, 877 by key words, 0 by national id); 243 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-03-22: World Bank project P162149 (Dominica), Project appraisal document: Dominica - Geothermal Risk Mitigation Project (P162149). [source](http://documents.worldbank.org/curated/en/870501553220067293)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2021-03-21.  
  **Happened** 2019-09-12, 174 days later: World Bank project P162149 (Dominica), EPC Contract for a nominal 7MWe geothermal power plant. [OP00075183](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00075183)
- **Saw** 2019-11-09: World Bank project P162762 (Turkiye), Project appraisal document: Turkey - Energy Efficiency in Public Buildings Project (P162762). [source](http://documents.worldbank.org/curated/en/195431573268453378)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2021-11-08.  
  **Happened** 2021-01-29, 447 days later: World Bank project P162762 (Turkiye), Construction Works for Renovation of public buildings by IBRD  in Ankara and Karabük. [OP00114706](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00114706)
- **Saw** 2020-05-11: World Bank project P173315 (Somalia), Project appraisal document: Somalia - Crisis Recovery Project (P173315). [source](http://documents.worldbank.org/curated/en/155201589207732331)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2022-05-11.  
  **Happened** 2022-03-16, 674 days later: World Bank project P173315 (Somalia), Rehabilitation of 5 sites ( Kaluundi 1 &2, Garaash and Mokyo 1& 3) in Jowhar District. [OP00170647](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00170647)
- **Saw** 2022-03-24: World Bank project P174495 (Chad), Project appraisal document: Chad - Energy Access Scale Up Project (P174495). [source](http://documents.worldbank.org/curated/en/860701648216750651)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2024-03-23.  
  **Happened** 2023-10-18, 573 days later: World Bank project P174495 (Chad), Réalisation des travaux en 4 lots pour renforcer l'électrification des 12 villes secondaires où la SNE opère des mini réseaux. [OP00253192](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00253192)
- **Saw** 2024-05-23: World Bank project P176769 (Togo), Project appraisal document: Togo - Inclusive Development Through Electricity Access Project
 (P176769). [source](http://documents.worldbank.org/curated/en/099050624095535381)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2026-05-23.  
  **Happened** 2025-03-05, 286 days later: World Bank project P176769 (Togo), Travaux d’extension du réseau électrique dans 323 localités rurales au Togo. [OP00332732](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00332732)

Signals with no tender (false alarms): 2023-12-06 World Bank project P179365 (Brazil) (P179365); 2021-11-18 World Bank project P174012 (Zambia) (P174012); 2019-03-15 World Bank project P167534 (Lao People's Democratic Republic) (P167534).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.
