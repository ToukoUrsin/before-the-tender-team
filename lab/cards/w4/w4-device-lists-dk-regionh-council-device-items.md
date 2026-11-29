# PARTIAL: Denmark, Region Hovedstaden: one-off council item that names a device to be bought -> the region's own call for tenders for that device

**Idea.** Region Hovedstaden has no yearly device list, but now and then its executive committee and regional council decide on one named device (a leasing frame, a donation, an investment over DKK 10 million). The item names the device and the hospital before the call for tenders, or so the idea goes.
**Rule.** If a Region Hovedstaden council item names a device to be bought, expect a call for tenders on TED from the region naming that device within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Hovedstaden, executive committee (forretningsudvalget) and regional council agendas with decisions

**Verdict: PARTIAL.** fails: enough signals (6 scoreable signals (need 30)); fails: hit rate (33%, 95% interval 9.7% to 70% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.21 (95% interval 0.27 to 5.49) over a baseline of 26%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.29 to 86.43) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-01-01: before 40% (2 of 5), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 8 in the file, 6 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 2 of 6 (95% interval 9.7% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 33%; n=6) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.21 (95% interval 0.27 to 5.49) |
| Lift over matched organisations | 5.00 (95% interval 0.29 to 86.43) |
| Lead time (signal to tender) | median 36.0 days; middle half 36.0 to 36.0; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 256; caught 3 (1.2%); missed 253 |
| Of those in Viran's dataset | 33 in scope, 0 caught |

## What to tune: days we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 7 | 29% (2) | 1.2% (3 of 256) | 1.42 |
| balanced | 365 | 6 | 33% (2) | 1.2% (3 of 256) | 1.21 |
| wide | 730 | 5 | 60% (3) | 1.6% (4 of 256) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 6 scoreable signals (need 30)
- FAIL **hit rate**: 33%, 95% interval 9.7% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.21 (95% interval 0.27 to 5.49) over a baseline of 26%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.29 to 86.43) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-01: before 40% (2 of 5), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 40% (2 of 5), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-14: Region Hovedstaden, Nordsjællands Hospital: hjerte-CT-skanner (heart CT scanner), in the leasing frame of DKK 42 million for equipment. [source](https://edagsorden.regionh.dk/cms/HtmlPublication-7523/HtmlPublication-7523.html)  
  **Predicted** If a Region Hovedstaden council item names a device to be bought, expect a call for tenders on TED from the region naming that device within 365 days. Window closes 2023-06-14.  
  **Happened** 2022-07-20, 36 days later: Region Hovedstaden, Levering, installation og idriftsættelse af 1 stk. CT skanner til primært til kardiologisk anvendelse til Nordsjællands Hospital Hillerød. [ted:393940-2022](https://ted.europa.eu/en/notice/-/detail/393940-2022)
- **Saw** 2022-06-14: Region Hovedstaden, Nordsjællands Hospital: alm. CT-skanner (general CT scanner), in the leasing frame of DKK 42 million for equipment. [source](https://edagsorden.regionh.dk/cms/HtmlPublication-7523/HtmlPublication-7523.html)  
  **Predicted** If a Region Hovedstaden council item names a device to be bought, expect a call for tenders on TED from the region naming that device within 365 days. Window closes 2023-06-14.  
  **Happened** 2022-07-20, 36 days later: Region Hovedstaden, Levering, installation og idriftsættelse af 1 stk. CT skanner til primært til kardiologisk anvendelse til Nordsjællands Hospital Hillerød. [ted:393940-2022](https://ted.europa.eu/en/notice/-/detail/393940-2022)

Signals with no tender (false alarms): 2022-06-14 Region Hovedstaden; 2022-06-14 Region Hovedstaden; 2022-12-06 Region Hovedstaden.
Tenders with no signal (misses): [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27; [ted:823483-2026](https://ted.europa.eu/en/notice/-/detail/823483-2026) 2026-11-26; [ted:808583-2026](https://ted.europa.eu/en/notice/-/detail/808583-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
