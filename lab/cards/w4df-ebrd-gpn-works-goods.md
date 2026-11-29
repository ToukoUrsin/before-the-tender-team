# PROVEN: EBRD: general procurement notice -> first works or goods tender for the same project number

**Idea.** A general procurement notice lists what a project will buy; the works or goods tender for that project number follows on the same portal.
**Rule.** If a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender notice quoting that project number on ECEPP within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD client e-procurement portal (ECEPP), general procurement notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 410 in the file, 372 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 210 of 372 (95% interval 51% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 92%; n=372) |
| Baseline 2: matched organisations without the signal | 27% (435 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 4.98 (95% interval 4.02 to 6.18) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.42 (95% interval 2.89 to 4.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 14 of 330 codes ever seen in a notice |
| Lead time (signal to tender) | median 50.5 days; middle half 12.2 to 126.8; 61% at least 30 days ahead (n=210) |
| Real tenders in scope | 3601; caught 363 (10%); missed 3238 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 395 | 48% (191) | 7.3% (263 of 3601) | 5.91 |
| balanced | 365 | 372 | 56% (210) | 10% (363 of 3601) | 4.98 |
| wide | 730 | 326 | 73% (237) | 15% (550 of 3601) | 4.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 372 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 51% to 61% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 10 of 324 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.98 (95% interval 4.02 to 6.18) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-23: before 62% (162 of 260), after 43% (48 of 112)

## Leakage
- Signals with any linked tender: 324. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 1.9%.
- Hits inside 7 days: 32 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 330; already in a notice on or before the signal date: 14; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2023-03-23: before 62% (162 of 260), after 43% (48 of 112). Holds.

## Organisations
- 347 organisations in the signals, 347 found as buyers in the corpus (347 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-02-25: Public Enterprise for State Roads, General procurement notice: Kriva Palanka - Bulgarian Border Road [Goods,Works,Consultancy] (EBRD-49118-WG). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=8089620)  
  **Predicted** If a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender notice quoting that project number on ECEPP within 365 days. Window closes 2020-02-25.  
  **Happened** 2019-04-16, 50 days later: Public Enterprise for State Roads, FYR Macedonia: Kriva Palanka - Bulgarian Border Road. [ecepp:8176090](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=8176090)
- **Saw** 2019-04-19: Ministry of Transport, General procurement notice: ULAANBAATAR DARKHAN ROAD PROJECT [Works,Consultancy] (EBRD-50766-WG). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=8107993)  
  **Predicted** If a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender notice quoting that project number on ECEPP within 365 days. Window closes 2020-04-18.  
  **Happened** 2019-04-23, 4 days later: Ministry of Transport, Mongolia: Construction of new road of IB Category between Ulaanbaatar and Darkhan Cities.. [ecepp:8448094](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=8448094)
- **Saw** 2020-07-22: SCE Kostanay Su, General procurement notice: Kostanay Water [Goods] (EBRD-47497-WG). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=11967462)  
  **Predicted** If a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender notice quoting that project number on ECEPP within 365 days. Window closes 2021-07-22.  
  **Happened** 2020-08-03, 12 days later: Simple, SCE Kostanay Su, Kazakhstan: KWP-6.1-03 Purchase of equipment.. [ecepp:12064687](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12064687)
- **Saw** 2021-01-29: Kyivteploenergo CE, General procurement notice: Kyiv District Heating [Works,Consultancy] (EBRD-50839-WG). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=14952171)  
  **Predicted** If a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender notice quoting that project number on ECEPP within 365 days. Window closes 2022-01-29.  
  **Happened** 2021-09-01, 215 days later: Kyivteploenergo CE, Ukraine: Supply, installation and commissioning of cogeneration units at CHP-6. [ecepp:15278882](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=15278882)
- **Saw** 2023-12-08: ELEKTROPRIVREDA SRBIJE BELGRADE JSC, General procurement notice: EPS Vlasinske HPP rehabilitation [Works,Consultancy] (EBRD-54355-WG). [source](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=28867671)  
  **Predicted** If a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender notice quoting that project number on ECEPP within 365 days. Window closes 2024-12-07.  
  **Happened** 2024-04-12, 126 days later: ELEKTROPRIVREDA SRBIJE BELGRADE JSC, Serbia: Reconstruction of the Vlasinske hydro power plant. [ecepp:28867845](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=28867845)

Signals with no tender (false alarms): 2023-04-11 Municipal Development Fund of Georgia (MDF) (EBRD-51145-WG); 2024-06-13 CGES (EBRD-54749-WG); 2022-06-28 OSHEE - Albania Energy Company (EBRD-52360-WG).
Tenders with no signal (misses): [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27; [ted:820792-2026](https://ted.europa.eu/en/notice/-/detail/820792-2026) 2026-11-26; [ted:819788-2026](https://ted.europa.eu/en/notice/-/detail/819788-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
