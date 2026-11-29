# PARTIAL: Finland: vehicles and boats named in county budgets and investment plans

**Idea.** A county budget or investment plan that names a fire engine, tanker, ambulance, command car or boat for a year tells a supplier, a year ahead, which county will tender it.
**Rule.** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and between 1 July of Y-1 and 31 December of Y.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Adopted budgets and investment plans of Finnish wellbeing counties (council meeting systems and county sites)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.47 (95% interval 1.01 to 2.13) over a baseline of 34%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 144 in the file, 110 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 55 of 110 (95% interval 41% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 51%; n=79) |
| Baseline 2: matched organisations without the signal | 13% (37 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.47 (95% interval 1.01 to 2.13) |
| Lift over matched organisations | 3.88 (95% interval 2.31 to 6.52) |
| Lead time (signal to tender) | median 309.0 days; middle half 150.5 to 543.0; 98% at least 30 days ahead (n=55) |
| Real tenders in scope | 186; caught 57 (31%); missed 129 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (days)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 110 | 38% (42) | 26% (49 of 186) | 1.31 |
| balanced | 183 | 110 | 50% (55) | 31% (57 of 186) | 1.47 |
| wide | 365 | 74 | 57% (42) | 31% (58 of 186) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 110 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 41% to 59% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 1.01 to 2.13) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.88 (95% interval 2.31 to 6.52) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 13 of 144 dates are estimates; scored 45 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 309.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-21: before 49% (41 of 83), after 52% (14 of 27)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.8%). Signals dated by an archive copy or an estimate: 13. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-21: before 49% (41 of 83), after 52% (14 of 27). Holds.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-27: Vantaan ja Keravan hyvinvointialue, 2023: Pelastuslaitoksen miehistö-, tarkastus- ja huoltoautojen uusiminen. [source](https://vakehyva.cloudnc.fi/download/noname/%7Bcf8087ee-6330-41d3-9099-b8e16c9ed5f4%7D/37833)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2024-07-01.  
  **Happened** 2023-02-15, 141 days later: Vantaan ja Keravan hyvinvointialue, Ajoneuvojen hankinta Keski-Uudenmaan Pelastuslaitokselle | Miehistöautot | Pikkubussi | Tarkastajan autot ja sähköautot. [hilma:2023-120060](https://www.hankintailmoitukset.fi/fi/public/procurement/82605/notice/120060/overview)
- **Saw** 2022-12-27: Varsinais-Suomen hyvinvointialue, 2024: säiliöautot. [source](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2025-07-02.  
  **Happened** 2024-12-22, 726 days later: Varsinais-Suomen hyvinvointialue, TP50/24EU Säiliöautot ja kevytyksikkö | A02 Säiliöauto | A01 Raskas säiliöauto | A03 Kevytyksikkö. [hilma:2024-018487](https://www.hankintailmoitukset.fi/fi/public/procedure/12843/enotice/18487/)
- **Saw** 2023-02-10: Varsinais-Suomen hyvinvointialue, 2023: johtoautot. [source](https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2024-07-01.  
  **Happened** 2023-12-16, 309 days later: Varsinais-Suomen hyvinvointialue, TP36/23EU Pelastuslaitoksen johtoautot. [hilma:2023-003215](https://www.hankintailmoitukset.fi/fi/public/procedure/2745/enotice/3215/)
- **Saw** 2023-12-21: Kanta-Hämeen hyvinvointialue, 2024: Miehistöauto. [source](https://omahame.fi/documents/680684/1483949/Talousarvio_2024_ja_taloussuunnitelma_2024-2026.pdf/74e84df1-9a21-8812-7973-7df4e6e4d5ae?t=1703153120125)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2025-07-02.  
  **Happened** 2025-06-16, 543 days later: Kanta-Hämeen hyvinvointialue, Miehistöauton hankinta Kanta-Hämeen hyvinvointialueen pelastuslaitokselle. [hilma:2025-158410](https://www.hankintailmoitukset.fi/fi/public/procurement/109563/notice/158410/overview)
- **Saw** 2024-05-02: Vantaan ja Keravan hyvinvointialue, 2024: 2 kärkiyksikköä ja 2 johtoyksikköä. [source](https://vakehyva.cloudnc.fi/download/noname/%7Bc0c4f3c7-75fa-4725-9d3b-0bc0885d94e8%7D/46884)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and between 1 July of Y-1 and 31 December of Y. Window closes 2025-07-02.  
  **Happened** 2024-06-21, 50 days later: Vantaan ja Keravan hyvinvointialue, Kärkiyksiköiden hankinta Keski-Uudenmaan pelastuslaitokselle. [hilma:2024-011376](https://www.hankintailmoitukset.fi/fi/public/procedure/8449/enotice/11376/)

Signals with no tender (false alarms): 2022-08-29 Helsingin kaupungin pelastuslaitos; 2022-12-27 Varsinais-Suomen hyvinvointialue; 2023-12-19 Keski-Suomen hyvinvointialue.
Tenders with no signal (misses): [hilma:2026-063120](https://www.hankintailmoitukset.fi/fi/public/procedure/40845/enotice/63120/) 2026-11-26; [hilma:2026-063136](https://www.hankintailmoitukset.fi/fi/public/procedure/40856/enotice/63136/) 2026-11-25; [hilma:2026-062585](https://www.hankintailmoitukset.fi/fi/public/procedure/40531/enotice/62585/) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-06-01 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-fi-hilma-vehicles.jsonl (66687 tenders). Thresholds: lab/bench.py, top of file.
