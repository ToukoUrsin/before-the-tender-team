# DEAD: Finland: heavy imaging and radiotherapy devices named in county plans (strict item classes)

**Idea.** A county budget or investment plan that names an MRI, CT, linear accelerator, angiography unit or PET/SPECT camera for a year tells a supplier, a year ahead, which county will tender it. STRICT VARIANT of fi-budget-lines-medical, added in round 2: only the five device types whose name is unambiguous. Not an independent signal.
**Rule.** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Adopted budgets and investment plans of Finnish wellbeing counties (council meeting systems and county sites)

**Verdict: DEAD.** these organisations publish such a tender anyway: 80% of random days are followed by one inside the window, so the best possible lift is 1.25 and the measured one is 1.24

| | |
|---|---|
| Signals | 24 in the file, 12 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 12 of 12 (95% interval 76% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 80% (organisation level; after the signal: 100%; n=10) |
| Baseline 2: matched organisations without the signal | 32% (7 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 1.24 (95% interval 0.87 to 1.75) |
| Lift over matched organisations | 2.91 (95% interval 1.33 to 6.35) |
| Lead time (signal to tender) | median 318.5 days; middle half 18.5 to 588.0; 67% at least 30 days ahead (n=12) |
| Real tenders in scope | 476; caught 34 (7.1%); missed 442 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (days)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 12 | 83% (10) | 6.7% (32 of 476) | 1.36 |
| balanced | 183 | 12 | 100% (12) | 7.1% (34 of 476) | 1.24 |
| wide | 365 | 6 | 100% (6) | 7.1% (34 of 476) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 12 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 76% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.24 (95% interval 0.87 to 1.75) over a baseline of 80%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.91 (95% interval 1.33 to 6.35) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5 of 24 dates are estimates; scored 45 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 318.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-02-10: before 100% (9 of 9), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-10: before 100% (9 of 9), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-27: Varsinais-Suomen hyvinvointialue, 2024: Tietokonetomografia / K147 (Loimaa) / Tietokonetomografia / K942 (Päivystys). [source](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2025-07-02.  
  **Happened** 2024-04-05, 465 days later: Varsinais-Suomen hyvinvointialue, Liikuteltava kartiokeila-TT toimenpidekuvantamiseen ja kaksi navigaatiolaitteistoa. [hilma:2024-007853](https://www.hankintailmoitukset.fi/fi/public/procedure/6165/enotice/7853/)
- **Saw** 2022-12-27: Varsinais-Suomen hyvinvointialue, 2025: magneettikuvauslaite / Magneettikuvauslaite /K947 (TC2) / Magneettikuvauslaitteen uusinta / 250120 Magneettikuvauslaite /K947 Ingenia 3T / 250093 magneettikuvauslaite /K940 Skyra fit 3T. [source](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-08-10, 957 days later: Varsinais-Suomen hyvinvointialue, Magneettikuvauslaite 3T. [hilma:2025-028100](https://www.hankintailmoitukset.fi/fi/public/procedure/18726/enotice/28100/)
- **Saw** 2023-02-10: Varsinais-Suomen hyvinvointialue, 2023: Sädehoitolaitteen uusinta (H3). [source](https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2024-07-01.  
  **Happened** 2023-02-21, 11 days later: Varsinais-Suomen hyvinvointialue, Sädehoitolaite ja tietokonetomografialaite | Sädehoitolaite | Tietokonetomografialaite. [hilma:2023-120704](https://www.hankintailmoitukset.fi/fi/public/procurement/83035/notice/120704/overview)
- **Saw** 2023-02-10: Varsinais-Suomen hyvinvointialue, 2023: Tietokonetomografia K941/T4 / Tietokonetomografia K946/Tmp / Tietokonetomografialaitteen uusinta. [source](https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2024-07-01.  
  **Happened** 2023-02-17, 7 days later: Varsinais-Suomen hyvinvointialue, Tietokonetomografialaitteet. [hilma:2023-120413](https://www.hankintailmoitukset.fi/fi/public/procurement/82817/notice/120413/overview)
- **Saw** 2024-04-29: Pirkanmaan hyvinvointialue, 2025: Angiolaite (TA209) / Angiolaitteen elinkaarivaihto (TA209). [source](https://pirha.cloudnc.fi/download/noname/%7B70509f36-72b8-4f84-a047-f182dc3a7c17%7D/54331)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title names the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2026-07-02.  
  **Happened** 2025-01-28, 274 days later: Pirkanmaan hyvinvointialue, Angiografialaitteisto HAN/1051/25. [hilma:2025-019676](https://www.hankintailmoitukset.fi/fi/public/procedure/13524/enotice/19676/)
Tenders with no signal (misses): [hilma:2026-062980](https://www.hankintailmoitukset.fi/fi/public/procedure/40767/enotice/62980/) 2026-11-25; [hilma:2026-062638](https://www.hankintailmoitukset.fi/fi/public/procedure/40564/enotice/62638/) 2026-11-20; [hilma:2026-062404](https://www.hankintailmoitukset.fi/fi/public/procedure/40436/enotice/62404/) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-06-01 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-fi-hilma.jsonl (66687 tenders). Thresholds: lab/bench.py, top of file.
