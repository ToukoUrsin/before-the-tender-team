# PARTIAL: Finland: vehicles named in county plans, calendar-year window (sensitivity variant)

**Idea.** A county budget or investment plan that names a fire engine, tanker, ambulance, command car or boat for a year tells a supplier, a year ahead, which county will tender it. SENSITIVITY VARIANT of fi-budget-lines-vehicles, added after its first score was seen: same events, the window is the budget year only. Not an independent signal.
**Rule.** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and inside the budget year Y (1 January to 31 December).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Adopted budgets and investment plans of Finnish wellbeing counties (council meeting systems and county sites)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.59 (95% interval 1.11 to 2.27) over a baseline of 28%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 144 in the file, 110 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 50 of 110 (95% interval 36% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 45%; n=110) |
| Baseline 2: matched organisations without the signal | 12% (37 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.59 (95% interval 1.11 to 2.27) |
| Lift over matched organisations | 3.69 (95% interval 2.16 to 6.30) |
| Lead time (signal to tender) | median 475.5 days; middle half 145.8 to 624.5; 98% at least 30 days ahead (n=50) |
| Real tenders in scope | 186; caught 55 (30%); missed 131 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (days)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 110 | 33% (36) | 25% (47 of 186) | 1.47 |
| balanced | 183 | 110 | 45% (50) | 30% (55 of 186) | 1.59 |
| wide | 365 | 74 | 51% (38) | 30% (56 of 186) | 1.43 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 110 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 36% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.59 (95% interval 1.11 to 2.27) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.69 (95% interval 2.16 to 6.30) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 13 of 144 dates are estimates; scored 45 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 475.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-21: before 43% (36 of 83), after 52% (14 of 27)

## Leakage
- Signals with any linked tender: 60. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.0%). Signals dated by an archive copy or an estimate: 13. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-21: before 43% (36 of 83), after 52% (14 of 27). Holds.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-29: Helsingin kaupungin pelastuslaitos, 2024: Ambulanssi HE 1381 (2024), (korvaushankinta)                          1   kpl           190                          190 / Ambulanssit 2024                                                      1   kpl          2800                        2 800 / Ambulanssi määrän lisäys (Ko. [source](https://ahjojulkaisu.hel.fi/B9093109-1772-C18B-AD37-82B115600008.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and inside the budget year Y (1 January to 31 December). Window closes 2025-07-02.  
  **Happened** 2024-12-06, 830 days later: Helsingin kaupungin pelastuslaitos, Ambulanssien hankinta. [hilma:2024-017713](https://www.hankintailmoitukset.fi/fi/public/procedure/12364/enotice/17713/)
- **Saw** 2022-09-27: Vantaan ja Keravan hyvinvointialue, 2023: Pelastuslaitoksen miehistö-, tarkastus- ja huoltoautojen uusiminen. [source](https://vakehyva.cloudnc.fi/download/noname/%7Bcf8087ee-6330-41d3-9099-b8e16c9ed5f4%7D/37833)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and inside the budget year Y (1 January to 31 December). Window closes 2024-07-01.  
  **Happened** 2023-02-15, 141 days later: Vantaan ja Keravan hyvinvointialue, Ajoneuvojen hankinta Keski-Uudenmaan Pelastuslaitokselle | Miehistöautot | Pikkubussi | Tarkastajan autot ja sähköautot. [hilma:2023-120060](https://www.hankintailmoitukset.fi/fi/public/procurement/82605/notice/120060/overview)
- **Saw** 2023-02-01: Itä-Uudenmaan hyvinvointialue, 2024: Nostolava. [source](https://web.archive.org/web/20230201021648/https://itauusimaa.fi/wp-content/uploads/2022/12/Investointisuunnitelma-2024-2027-Investeringsplan.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and inside the budget year Y (1 January to 31 December). Window closes 2025-07-02.  
  **Happened** 2024-09-22, 599 days later: Itä-Uudenmaan hyvinvointialue, Nostolavayksikkö 2024. [hilma:2024-014339](https://www.hankintailmoitukset.fi/fi/public/procedure/10176/enotice/14339/)
- **Saw** 2023-02-10: Varsinais-Suomen hyvinvointialue, 2023: Ambulanssit. [source](https://www.varha.fi/sites/default/files/2024-01/talousarvio_2023_ja_taloussuunnitelma_2023-2025.pdf)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and inside the budget year Y (1 January to 31 December). Window closes 2024-07-01.  
  **Happened** 2024-05-17, 462 days later: Varsinais-Suomen hyvinvointialue, TP16/24EU Ambulanssit. [hilma:2024-009801](https://www.hankintailmoitukset.fi/fi/public/procedure/7452/enotice/9801/)
- **Saw** 2024-05-02: Vantaan ja Keravan hyvinvointialue, 2024: 2 kärkiyksikköä ja 2 johtoyksikköä. [source](https://vakehyva.cloudnc.fi/download/noname/%7Bc0c4f3c7-75fa-4725-9d3b-0bc0885d94e8%7D/46884)  
  **Predicted** If an adopted budget or investment plan of a wellbeing county names an item for year Y, expect a Hilma purchase notice (call for tenders or direct-award notice, not upkeep) from that county, or a central buyer naming it, whose title, lot titles or description (first 700 characters) name the same item, after the document and inside the budget year Y (1 January to 31 December). Window closes 2025-07-02.  
  **Happened** 2024-06-21, 50 days later: Vantaan ja Keravan hyvinvointialue, Kärkiyksiköiden hankinta Keski-Uudenmaan pelastuslaitokselle. [hilma:2024-011376](https://www.hankintailmoitukset.fi/fi/public/procedure/8449/enotice/11376/)

Signals with no tender (false alarms): 2022-08-29 Helsingin kaupungin pelastuslaitos; 2022-12-13 Vantaan ja Keravan hyvinvointialue; 2023-12-19 Keski-Suomen hyvinvointialue.
Tenders with no signal (misses): [hilma:2026-063120](https://www.hankintailmoitukset.fi/fi/public/procedure/40845/enotice/63120/) 2026-11-26; [hilma:2026-063136](https://www.hankintailmoitukset.fi/fi/public/procedure/40856/enotice/63136/) 2026-11-25; [hilma:2026-062585](https://www.hankintailmoitukset.fi/fi/public/procedure/40531/enotice/62585/) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-06-01 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-fi-hilma-vehicles.jsonl (66687 tenders). Thresholds: lab/bench.py, top of file.
