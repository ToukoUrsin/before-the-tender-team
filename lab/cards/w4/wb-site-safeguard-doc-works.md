# PROVEN: World Bank: site-level environmental or resettlement document, then the works tender

**Idea.** A project that discloses an environmental and social management plan, impact assessment or resettlement plan for one named site is about to tender the works on that site.
**Rule.** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** World Bank Documents and Reports API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 626 in the file, 572 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 223 of 572 (95% interval 35% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 39%; n=572) |
| Baseline 2: matched organisations without the signal | 21% (626 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 3.54 (95% interval 2.74 to 4.56) |
| Lift over matched organisations | 1.87 (95% interval 1.55 to 2.27) |
| Lead time (signal to tender) | median 84.0 days; middle half 30.5 to 199.0; 75% at least 30 days ahead (n=223) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 588 | 28% (166) | n/a (0 of 0) | 3.40 |
| balanced | 365 | 572 | 39% (223) | n/a (0 of 0) | 3.54 |
| wide | 730 | 540 | 53% (286) | n/a (0 of 0) | 4.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 572 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 35% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.54 (95% interval 2.74 to 4.56) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.87 (95% interval 1.55 to 2.27) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-04-16: before 40% (160 of 400), after 37% (63 of 172)

## Leakage
- Signals with any linked tender: 367. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (8.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-04-16: before 40% (160 of 400), after 37% (63 of 172). Holds.

## Organisations
- 253 organisations in the signals, 238 found as buyers in the corpus (236 exact name, 0 by name inside name, 2 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-08-29: World Bank project P152309 (Vietnam), Vietnam - Dam Rehabilitation and Safety Improvement Project : Environmental Assessment (Vol. 7 of 52) : Environmental and social impact assessment for Dong Be Dam rehabilitation and safety improvement, Xuan Du Commune, Nhu Thanh District, Thanh Hoa Province (P152309). [source](http://documents.worldbank.org/curated/en/134201468340838659)  
  **Predicted** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2019-08-29.  
  **Happened** 2019-06-16, 291 days later: World Bank project P152309 (Vietnam), Construction of Termite Treatment of subproject: Improvement of Dam safety in Quang Binh province (Phase 2). [OP00074104](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00074104)
- **Saw** 2019-12-05: World Bank project P160911 (Botswana), Botswana - Emergency Water Security and Efficiency Project : Environmental Assessment (Vol. 2 of 6) : Updated Environmental and Social Impact Assessment for the North East District and Tutume Sub District Water Supply Upgrading Project (P160911). [source](http://documents.worldbank.org/curated/en/637691575639691954)  
  **Predicted** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2020-12-04.  
  **Happened** 2020-06-19, 197 days later: World Bank project P160911 (Botswana), CONSTRUCTION OF THE SELEBI PHIKWE - SERULE WATER TRANSFER SCHEME. [OP00091065](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00091065)
- **Saw** 2021-02-01: World Bank project P156634 (Kenya), Kenya - Water and Sanitation Development Project : Resettlement Plan (Vol. 4 of 7) : Resettlement Action Plan for Rehabilitation of Sanitary Lanes for Wajir Project Area (P156634). [source](http://documents.worldbank.org/curated/en/934141612176646254)  
  **Predicted** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2022-02-01.  
  **Happened** 2021-03-03, 30 days later: World Bank project P156634 (Kenya), Rehabilitation and Extension of Sewer Networks in Westmainland and Island.. [OP00119451](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00119451)
- **Saw** 2022-11-22: World Bank project P163730 (Lao People's Democratic Republic), Lao People's Democratic Republic - National Road 13 North Improvement and Maintenance Project : Resettlement Action Plan (RAP) for Improvement of Sikeut-Sikhai Section (P163730). [source](http://documents.worldbank.org/curated/en/099815011222252285)  
  **Predicted** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2023-11-22.  
  **Happened** 2022-12-02, 10 days later: World Bank project P163730 (Lao People's Democratic Republic), Improvement and Maintenance of National Road 13 North Section from Sikhai to Sikeut, 6 km length. [OP00208108](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00208108)
- **Saw** 2023-03-01: World Bank project P147689 (Jordan), Jordan - Municipal Services and Social Resilience Project : Environmental Assessment : Environmental and Social Impact Assessment and Environmental and Social Management Plan for Ajloun Touristic Market - Innovation Fund (IF) Sub-project
 (P147689). [source](http://documents.worldbank.org/curated/en/099092503012338464)  
  **Predicted** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2024-02-29.  
  **Happened** 2023-05-24, 84 days later: World Bank project P147689 (Jordan), Rehabilitation of roads Sahab. [OP00227298](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00227298)

Signals with no tender (false alarms): 2017-01-12 World Bank project P113971 (Madagascar) (P113971); 2019-01-23 World Bank project P121648 (West Bank and Gaza) (P121648); 2022-02-06 World Bank project P167350 (India) (P167350).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.
