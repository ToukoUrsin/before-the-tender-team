# DEAD: Finland: medical devices named in county budgets and investment plans

**Idea.** A county budget or investment plan that names a scanner, linear accelerator, robot or other medical device for a year tells a supplier, a year ahead, which county will tender it.
**Rule.** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Adopted budgets and investment plans of Finnish wellbeing counties (council meeting systems and county sites)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.90, interval 0.58 to 1.40, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 56 in the file, 31 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 18 of 31 (95% interval 41% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 62% (organisation level; after the signal: 56%; n=27) |
| Baseline 2: matched organisations without the signal | 32% (12 control organisations) |
| Same organisations, same length of time just before the signal | 63% |
| Lift over random days | 0.90 (95% interval 0.58 to 1.40) |
| Lift over matched organisations | 1.80 (95% interval 1.00 to 3.22) |
| Lead time (signal to tender) | median 414.0 days; middle half 116.0 to 876.5; 78% at least 30 days ahead (n=18) |
| Real tenders in scope | 564; caught 45 (8.0%); missed 519 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (days)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 31 | 42% (13) | 7.4% (42 of 564) | 0.97 |
| balanced | 183 | 31 | 58% (18) | 8.0% (45 of 564) | 0.90 |
| wide | 365 | 9 | 78% (7) | 8.2% (46 of 564) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 41% to 74% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.90 (95% interval 0.58 to 1.40) over a baseline of 62%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.80 (95% interval 1.00 to 3.22) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5 of 56 dates are estimates; scored 45 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 414.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-21: before 71% (12 of 17), after 43% (6 of 14)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-21: before 71% (12 of 17), after 43% (6 of 14). Does not hold.

## Organisations
- 5 organisations in the signals, 5 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-27: Varsinais-Suomen hyvinvointialue, 2025: magneettikuvauslaite / Magneettikuvauslaite /K947 (TC2) / Magneettikuvauslaitteen uusinta / 250120 Magneettikuvauslaite /K947 Ingenia 3T / 250093 magneettikuvauslaite /K940 Skyra fit 3T. [source](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-08-10, 957 days later: Varsinais-Suomen hyvinvointialue, Magneettikuvauslaite 3T. [hilma:2025-028100](https://www.hankintailmoitukset.fi/fi/public/procedure/18726/enotice/28100/)
- **Saw** 2023-02-10: Varsinais-Suomen hyvinvointialue, 2023: Tietokonetomografia K941/T4 / Tietokonetomografia K946/Tmp / Tietokonetomografialaitteen uusinta. [source](https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2024-07-01.  
  **Happened** 2023-02-17, 7 days later: Varsinais-Suomen hyvinvointialue, Tietokonetomografialaitteet. [hilma:2023-120413](https://www.hankintailmoitukset.fi/fi/public/procurement/82817/notice/120413/overview)
- **Saw** 2023-12-21: Kanta-Hämeen hyvinvointialue, 2025: KHKS, RMK, Dialyysilaitteet. [source](https://omahame.fi/documents/680684/1483949/Talousarvio_2024_ja_taloussuunnitelma_2024-2026.pdf/74e84df1-9a21-8812-7973-7df4e6e4d5ae?t=1703153120125)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2026-05-05, 866 days later: Kanta-Hämeen hyvinvointialue, Hemodialyysilaitteiden hankinta Assi-sairaalaan. [hilma:2026-048149](https://www.hankintailmoitukset.fi/fi/public/procedure/32099/enotice/48149/)
- **Saw** 2024-04-29: Pirkanmaan hyvinvointialue, 2025: Tietokonetomografialaite, K-kuv (TA209) / Tietokonetomografialaite, VALS (TA209) / KKTT-laite, Acuta (TA209) / Kartiokeilatietokonetomografialaite, S (TA209) / TT-laite, K/2 (TA209) / Tietokonetomografialiate VALS (TA209). [source](https://pirha.cloudnc.fi/download/noname/%7B70509f36-72b8-4f84-a047-f182dc3a7c17%7D/54331)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-04-27, 363 days later: Pirkanmaan hyvinvointialue, Toimenpide-TT-laitteisto HAN/1635/25. [hilma:2025-023868](https://www.hankintailmoitukset.fi/fi/public/procedure/16181/enotice/23868/)
- **Saw** 2024-12-17: Pohjois-Pohjanmaan hyvinvointialue, 2025: Läpivalaisulaite / Natiivikuvauslaite, Kuusamo / Mammografiakuvauslaite, Kuusamo. [source](https://pohde.fi/wp-content/uploads/2024/12/Taloussuunnitelma_2025-2027_aluevaltuuston-hyvaksyma-16.12.2024.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-04-03, 107 days later: Pohjois-Pohjanmaan hyvinvointialue, Läpivalaisulaite. [hilma:2025-022804](https://www.hankintailmoitukset.fi/fi/public/procedure/15484/enotice/22804/)

Signals with no tender (false alarms): 2022-12-27 Varsinais-Suomen hyvinvointialue; 2023-12-21 Kanta-Hämeen hyvinvointialue; 2024-12-17 Pohjois-Pohjanmaan hyvinvointialue.
Tenders with no signal (misses): [hilma:2026-062980](https://www.hankintailmoitukset.fi/fi/public/procedure/40767/enotice/62980/) 2026-11-25; [hilma:2026-062638](https://www.hankintailmoitukset.fi/fi/public/procedure/40564/enotice/62638/) 2026-11-20; [hilma:2026-062404](https://www.hankintailmoitukset.fi/fi/public/procedure/40436/enotice/62404/) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-06-01 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-fi-hilma.jsonl (66687 tenders). Thresholds: lab/bench.py, top of file.
