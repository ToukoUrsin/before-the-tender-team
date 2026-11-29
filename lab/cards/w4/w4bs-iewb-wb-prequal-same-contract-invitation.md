# PARTIAL: World Bank: prequalification notice, then the public invitation for bids for the same contract

**Idea.** A prequalification notice is the first public step of a large works contract; the invitation for bids should follow.
**Rule.** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a public invitation for bids for the same contract on the bank's notice list within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API, notice type 'Invitation for Prequalification'

**Verdict: PARTIAL.** fails: hit rate (6.9%, 95% interval 4.9% to 9.6% (lower end must reach 10%))

| | |
|---|---|
| Signals | 529 in the file, 463 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.9%: 32 of 463 (95% interval 4.9% to 9.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 70%; n=427) |
| Baseline 2: matched organisations without the signal | 23% (915 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 4.35 (95% interval 3.47 to 5.45) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.08 (95% interval 2.56 to 3.72) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 39 codes ever seen in a notice |
| Lead time (signal to tender) | median 352.5 days; middle half 239.5 to 469.8; 97% at least 30 days ahead (n=32) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 504 | 3.6% (18) | n/a (0 of 0) | 4.01 |
| balanced | 730 | 463 | 6.9% (32) | n/a (0 of 0) | 4.35 |
| wide | 1095 | 431 | 7.7% (33) | n/a (0 of 0) | 4.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 463 scoreable signals (need 30)
- FAIL **hit rate**: 6.9%, 95% interval 4.9% to 9.6% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 39 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.35 (95% interval 3.47 to 5.45) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 352.5 days (need 30)
- PASS **holds after the cut date**: cut 2019-06-21: before 5.9% (19 of 324), after 9.3% (13 of 139)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 39; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2019-06-21: before 5.9% (19 of 324), after 9.3% (13 of 139). Holds.

## Organisations
- 284 organisations in the signals, 261 found as buyers in the corpus (251 exact name, 0 by name inside name, 10 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2009-11-02: World Bank project P100580 (Ukraine), IFP # 2/11/09 | ROAD SAFETY IMPROVEMENT # #BLACK SPOTS# ELIMINATION | roads and bridges | Europe and Central Asia | ICB | applications due not given (PQOP00002736). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00002736)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a public invitation for bids for the same contract on the bank's notice list within 730 days. Window closes 2011-11-02.  
  **Happened** 2010-10-18, 350 days later: World Bank project P100580 (Ukraine), ROAD SAFETY IMPROVEMENT # #BLACK SPOTS# ELIMINATION. [OP00005939](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00005939)
- **Saw** 2009-12-23: World Bank project P108023 (Belarus), EEP/ICB/09/05 | RECONSTRUCTION OF BOILER HOUSE NO. 3 OF THE ZHODINO THERMAL POWER PLANT IN THE TOWN OF BORISOV WITH THE BUILDING OF COMBINED CYCLE GAS TURBINE UNIT | power | Europe and Central Asia | ICB | applications due not given (PQOP00003138). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00003138)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a public invitation for bids for the same contract on the bank's notice list within 730 days. Window closes 2011-12-23.  
  **Happened** 2011-07-12, 566 days later: World Bank project P108023 (Belarus), RECONSTRUCTION OF BOILER HOUSE NO.3 OF ZHODINO THERMAL POWER PLANT LOCATED IN THE TOWN OF BORISOV WITH THE BUILDING OF COMBINED CYCLE PLANT. [OP00009668](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00009668)
- **Saw** 2013-01-21: World Bank project P108078 (Maldives), IFB No.: 016/4427-MAL | Design, Supply, and Installation of a Waste incineration plant for Raa. Vandhoo Regional Waste Management Facility | other buildings | South Asia | ICB | applications due not given (PQOP00019543). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00019543)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a public invitation for bids for the same contract on the bank's notice list within 730 days. Window closes 2015-01-21.  
  **Happened** 2013-06-18, 148 days later: World Bank project P108078 (Maldives), Design, Supply, and Installation of a Waste Incineration Plant in R.Vandhoo. [OP00021973](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00021973)
- **Saw** 2014-10-09: World Bank project P122770 (India), IFB-02/ICB/IWCA/2014-15 | Invitation to Prequalification for Cement Concrete Lining using Paver Machine in  Parallel Lower Ganga Canal (PLGC). | water, sanitation, irrigation, dams | South Asia | ICB | applications due not given (PQOP00029617). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00029617)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a public invitation for bids for the same contract on the bank's notice list within 730 days. Window closes 2016-10-08.  
  **Happened** 2015-05-11, 214 days later: World Bank project P122770 (India), Cement Concrete Lining using Paver Machine in Parallel Lower Ganga Canal (PLGC) - Lot 1. [OP00031879](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00031879)
- **Saw** 2023-10-09: World Bank project P178362 (Cote d'Ivoire), CI-CC-PRICI-383485-CW-RFB | TRAVAUX DE REHABILITATION DE ROUTES RURALES STRATEGIQUES DE LA REGION DE LA BAGOUE | roads and bridges | Western and Central Africa | RFB | applications due 2023-11-24 (PQOP00251550). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00251550)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a public invitation for bids for the same contract on the bank's notice list within 730 days. Window closes 2025-10-08.  
  **Happened** 2025-01-13, 462 days later: World Bank project P178362 (Cote d'Ivoire), TRAVAUX DE REHABILITATION DES ROUTES RURALES STRATEGIQUES DANS LA REGION DE LA BAGOUE. [OP00333141](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00333141)

Signals with no tender (false alarms): 2024-11-13 World Bank project P177073 (Micronesia, Federated States of) (PQOP00322424); 2018-04-25 World Bank project P152359 (Western and Central Africa) (PQOP00052265); 2012-12-28 World Bank project P085133 (Indonesia) (PQOP00019054).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4bs-iewb-wb-notices.jsonl (62955 tenders). Thresholds: lab/bench.py, top of file.
