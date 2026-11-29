# PARTIAL: Germany: council paper before a purchase, sector energy -> the tender

**Idea.** Rules 1 and 2 together (tender authorised or purchase approved), only papers of sector energy.
**Rule.** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector energy, expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PARTIAL.** fails: enough signals (19 scoreable signals (need 30)); fails: hit rate (11%, 95% interval 2.9% to 31% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.08 (95% interval 0.26 to 16.79) over a baseline of 3.7%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.78 (95% interval 0.27 to 28.50) over a baseline of 2.1%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-11: before 15% (2 of 13), after 0% (0 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 25 in the file, 19 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 2 of 19 (95% interval 2.9% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.7% (organisation level; after the signal: 11%; n=19) |
| Baseline 2: matched organisations without the signal | 2.1% (59 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 2.08 (95% interval 0.26 to 16.79) |
| Lift over matched organisations | 2.78 (95% interval 0.27 to 28.50) |
| Lead time (signal to tender) | median 158.0 days; middle half 86.0 to 230.0; 50% at least 30 days ahead (n=2) |
| Real tenders in scope | 10497; caught 2 (0.0%); missed 10495 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 24 | 4.2% (1) | 0.0% (1 of 10497) | 1.50 |
| balanced | 365 | 19 | 11% (2) | 0.0% (2 of 10497) | 2.08 |
| wide | 540 | 18 | 11% (2) | 0.0% (2 of 10497) | 1.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 19 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 2.9% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.08 (95% interval 0.26 to 16.79) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.78 (95% interval 0.27 to 28.50) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 158.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-11: before 15% (2 of 13), after 0% (0 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-11: before 15% (2 of 13), after 0% (0 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-07: Stadt Bad Münstereifel, Sanierung der Innenbeleuchtung auf LED in der Heinz-Gerlach Mehrzweckhalle Hier: Ausschreibung und Auftragsvergabe (BAD-MUENSTEREIFEL:725-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZVq3TuBduB4icqR3akBT8jM)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector energy, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-06-07.  
  **Happened** 2022-06-21, 14 days later: Stadt Bad Münstereifel, Umrüstung der Innenbeleuchtung der Heinz-Gerlach-Halle auf LED. [bkms:18106088](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18106088)
- **Saw** 2022-09-13: Stadt Bad Münstereifel, Photovoltaikanlage auf dem Dach der Kindertagesstätte Arloff-Kirspenich hier: Ausschreibungsunterlagen (BAD-MUENSTEREIFEL:816-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZaAWd4m9iCKqdc4-WaFOt44)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector energy, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-09-13.  
  **Happened** 2023-07-12, 302 days later: Stadt Bad Münstereifel, Photovoltaikanlage - KiGa Kirspenich. [bkms:20372532](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20372532)

Signals with no tender (false alarms): 2025-05-22 Kreisstadt Bergheim (BERGHEIM:190/2025); 2023-07-17 Stadt Lahr (LAHR:146/2023); 2024-01-24 Stadt Bochum (BOCHUM:20240004).
Tenders with no signal (misses): [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27; [ted:825486-2026](https://ted.europa.eu/en/notice/-/detail/825486-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.
