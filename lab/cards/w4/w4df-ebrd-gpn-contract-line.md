# PROVEN: EBRD: a contract named on its own line in a general procurement notice -> the tender for that contract, same project number

**Idea.** A general procurement notice often lists the planned contracts one per line; each line should come back as a tender with nearly the same title under the same project number.
**Rule.** If a general procurement notice for an EBRD project names a works or goods contract on its own line, expect a tender notice with the same project number whose title names that contract on ECEPP within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD client e-procurement portal (ECEPP), general procurement notices, the list of planned contracts in the notice text

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 499 in the file, 453 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 80 of 453 (95% interval 14% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 91%; n=453) |
| Baseline 2: matched organisations without the signal | 26% (397 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 4.24 (95% interval 3.55 to 5.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.52 (95% interval 3.01 to 4.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 141 codes ever seen in a notice |
| Lead time (signal to tender) | median 67.5 days; middle half 16.0 to 145.5; 65% at least 30 days ahead (n=80) |
| Real tenders in scope | 1521; caught 94 (6.2%); missed 1427 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 472 | 14% (64) | 4.5% (68 of 1521) | 5.01 |
| balanced | 365 | 453 | 18% (80) | 6.2% (94 of 1521) | 4.24 |
| wide | 730 | 411 | 23% (93) | 8.3% (127 of 1521) | 3.64 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 453 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 14% to 21% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 141 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.24 (95% interval 3.55 to 5.07) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 67.5 days (need 30)
- PASS **holds after the cut date**: cut 2021-07-16: before 19% (60 of 317), after 15% (20 of 136)

## Leakage
- Signals with any linked tender: 141. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 1.4%.
- Hits inside 7 days: 12 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 141; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-07-16: before 19% (60 of 317), after 15% (20 of 136). Holds.

## Organisations
- 198 organisations in the signals, 198 found as buyers in the corpus (198 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-01-27: Jadrova a vyrad'ovacia spolocnost', a.s., Line 01 of the general procurement notice of EBRD project 8001 (Bohunice International Decommissioning Support Fund - Jadrova a vyrad'ovacia spolocnost', a.s.): A5-A2a Correction of the JAVYS Power Supply System (EBRD-8001-L01). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=10374218)  
  **Predicted** If a general procurement notice for an EBRD project names a works or goods contract on its own line, expect a tender notice with the same project number whose title names that contract on ECEPP within 365 days. Window closes 2021-01-26.  
  **Happened** 2020-04-01, 65 days later: Jadrova a vyrad'ovacia spolocnost', a.s., Slovak Republic: A5-A2a Correction of the JAVYS Power Supply System. [ecepp:10436902](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=10436902)
- **Saw** 2020-06-19: Vitebskoblvodokanal, Line 03 of the general procurement notice of EBRD project 49085 (Vitebsk Region Clean Water Project): Water de-ironing plants - Phase 3 (EBRD-49085-L03). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=11965686)  
  **Predicted** If a general procurement notice for an EBRD project names a works or goods contract on its own line, expect a tender notice with the same project number whose title names that contract on ECEPP within 365 days. Window closes 2021-06-19.  
  **Happened** 2021-03-24, 278 days later: Vitebskoblvodokanal, Belarus: Water de-ironing plants - Phase 3. [ecepp:15507824](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=15507824)
- **Saw** 2020-07-29: Municipal Services, Line 01 of the general procurement notice of EBRD project 51474 (GrCF2 W2- Ankara Bus Project): The Project aims at developing public transport in Ankara Metropolitan Municipality with the purchase of up to 250 CNG Buses and up to 30 diesel buses as well as the construction of 2 CNG fuelling station (EBRD-51474-L01). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12502117)  
  **Predicted** If a general procurement notice for an EBRD project names a works or goods contract on its own line, expect a tender notice with the same project number whose title names that contract on ECEPP within 365 days. Window closes 2021-07-29.  
  **Happened** 2020-12-21, 145 days later: Municipal Services, Turkey: Procurement of buses and related services. [ecepp:12528250](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12528250)
- **Saw** 2024-12-10: Ukrnafta PJSC, Line 01 of the general procurement notice of EBRD project 55678 (RFL - Ukrnafta Emergency Distributed Generation Support): Gas piston engine power and cogeneration plants for 3 sites (approx. 70MW total capacity), main auxiliary equipment and related services (EBRD-55678-L01). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=35234283)  
  **Predicted** If a general procurement notice for an EBRD project names a works or goods contract on its own line, expect a tender notice with the same project number whose title names that contract on ECEPP within 365 days. Window closes 2025-12-10.  
  **Happened** 2024-12-26, 16 days later: Ukrnafta PJSC, Ukraine: Supply of gas engine power and cogeneration plants for 3 sites (approx.70MW total electric output power), main auxiliary equipment and related services. [ecepp:35806354](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=35806354)
- **Saw** 2025-10-01: Ukrhydroenergo PJSC, Line 03 of the general procurement notice of EBRD project 56257 (RLF - UHE Hydro Power Plants Restoration): Supply of sealed metal covers over hydro-units for Kyiv HPP (17 pcs.) (EBRD-56257-L03). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=40480017)  
  **Predicted** If a general procurement notice for an EBRD project names a works or goods contract on its own line, expect a tender notice with the same project number whose title names that contract on ECEPP within 365 days. Window closes 2026-10-01.  
  **Happened** 2025-10-06, 5 days later: Ukrhydroenergo PJSC, Ukraine: Supply of sealed (metal) covers for hydro-units for Kyiv HPP (17 pcs.) and Kaniv HPP (24 pcs.). [ecepp:40522511](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=40522511)

Signals with no tender (false alarms): 2023-04-11 Municipal Development Fund of Georgia (MDF) (EBRD-51145-L01); 2019-09-09 Karakol Municipal Enterprise Vodokanal (EBRD-48955-L02); 2021-06-11 Elektroprijenos BIH (EBRD-52458-L02).
Tenders with no signal (misses): [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27; [ecepp:37043155](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=37043155) 2026-11-24; [ted:810806-2026](https://ted.europa.eu/en/notice/-/detail/810806-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp-lines.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
