# PARTIAL: EBRD: board approval -> first works or goods tender on ECEPP with the same project number

**Idea.** Once the EBRD board approves a public-sector project, the client tenders the works or goods on the EBRD client portal and quotes the project number.
**Rule.** If the EBRD board approves a state-sector project, expect the first works or goods tender notice quoting that EBRD project number on ECEPP within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (56 of 207 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.53 (95% interval 2.07 to 3.10) over a baseline of 25%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 456 in the file, 350 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 109 of 350 (95% interval 27% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 65%; n=325) |
| Baseline 2: matched organisations without the signal | 47% (491 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 2.53 (95% interval 2.07 to 3.10) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.39 (95% interval 1.20 to 1.60) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 120 of 269 codes ever seen in a notice |
| Lead time (signal to tender) | median 354.0 days; middle half 146.0 to 532.0; 91% at least 30 days ahead (n=109) |
| Real tenders in scope | 4487; caught 233 (5.2%); missed 4254 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 400 | 18% (71) | 2.6% (115 of 4487) | 2.55 |
| balanced | 730 | 350 | 31% (109) | 5.2% (233 of 4487) | 2.53 |
| wide | 1095 | 273 | 40% (108) | 7.3% (328 of 4487) | 2.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 350 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 27% to 36% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 56 of 207 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.53 (95% interval 2.07 to 3.10) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 18% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 354.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-08: before 31% (76 of 245), after 31% (33 of 105)

## Leakage
- Signals with any linked tender: 207. Tender on or before the signal (and none after): 37. Same procedure as the signal: 0. Share not ahead: 18%.
- Hits inside 7 days: 4 (3.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 269; already in a notice on or before the signal date: 120; only ever in awards, direct awards or prior notices (no call): 62.

## Out of time
- cut 2023-02-08: before 31% (76 of 245), after 31% (33 of 105). Holds.

## Organisations
- 404 organisations in the signals, 363 found as buyers in the corpus (241 exact name, 5 by name inside name, 117 by key words, 0 by national id); 41 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-10: Komunalno Brcko, Board approval: GrCF2 W2 - Brcko Water [Municipal Infrastructure; status Repaying; total cost EUR 13,000,000.00] (EBRD-52273-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52273.html)  
  **Predicted** If the EBRD board approves a state-sector project, expect the first works or goods tender notice quoting that EBRD project number on ECEPP within 730 days. Window closes 2023-08-10.  
  **Happened** 2022-07-30, 354 days later: Komunalno Brcko, Bosnia And Herzegovina: Construction of Main Transmission Pipeline (GTC) Plazulje - Potocari. [ecepp:18452467](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=18452467)
- **Saw** 2022-04-27: NATIONAL PORT AGENCY, Board approval: Agence Nationale des Ports Climate Resilience [Transport; status Repaying; total cost EUR 57,355,893.34] (EBRD-51827-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51827.html)  
  **Predicted** If the EBRD board approves a state-sector project, expect the first works or goods tender notice quoting that EBRD project number on ECEPP within 730 days. Window closes 2024-04-26.  
  **Happened** 2022-09-20, 146 days later: NATIONAL PORT AGENCY, Morocco: PP3 W. [ecepp:22456120](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=22456120)
- **Saw** 2022-06-09: Ministry of Environment and Physical Planning (MoEPP), Board approval: Regional Solid Waste Project [Municipal Infrastructure; status Disbursing; total cost EUR 68,000,000.00] (EBRD-52828-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52828.html)  
  **Predicted** If the EBRD board approves a state-sector project, expect the first works or goods tender notice quoting that EBRD project number on ECEPP within 730 days. Window closes 2024-06-08.  
  **Happened** 2024-04-08, 669 days later: Ministry of Environment and Physical Planning (MoEPP), North Macedonia: Supply of equipment for waste collection and TS in PSW. [ecepp:29981719](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=29981719)
- **Saw** 2022-11-08: Water Utilities of Kadamzhai, Aidarken, Kok-Jangak and Tash-Komur, Board approval: Kok-Dzhangak water [Municipal Infrastructure; status Disbursing; total cost EUR 4,000,000.00] (EBRD-52283-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52283.html)  
  **Predicted** If the EBRD board approves a state-sector project, expect the first works or goods tender notice quoting that EBRD project number on ECEPP within 730 days. Window closes 2024-11-07.  
  **Happened** 2024-04-23, 532 days later: Water Utilities of Kadamzhai, Aidarken, Kok-Jangak and Tash-Komur, Kyrgyz Republic: 3. Procurement of Operational and Technical Equipment. [ecepp:30674779](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=30674779)
- **Saw** 2024-11-20: Gaziantep Water and Sewage Administration ("GASKI"), Board approval: GrCF2 W2 E2 - EQR - Gaziantep Duzbag Water Project [Municipal Infrastructure; status Disbursing; total cost EUR 110,000,000.00] (EBRD-55262-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/55262.html)  
  **Predicted** If the EBRD board approves a state-sector project, expect the first works or goods tender notice quoting that EBRD project number on ECEPP within 730 days. Window closes 2026-11-20.  
  **Happened** 2024-12-20, 30 days later: Gaziantep Water and Sewage Administration ("GASKI"), Turkey: Construction of Duzbag DWTP. [ecepp:35057858](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=35057858)

Signals with no tender (false alarms): 2024-07-24 TUNISIE TELECOM SA (EBRD-54140-WG); 2024-10-09 National Electric Power Company (NEPCO) (EBRD-53334-WG); 2020-10-21 CITY OF WALBRZYCH (EBRD-51552-WG).
Tenders with no signal (misses): [ted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27; [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
