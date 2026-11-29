# PARTIAL: Latvia: a tender is opened and nobody has bid

**Idea.** On opening day the EIS record shows no bidder at all: the buyer still needs the thing, so the same call comes back within weeks.
**Rule.** If an EIS procedure is opened with no bidder, expect a new call from the same buyer with the same title words within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Latvia EIS e-tendering open data: bid openings (data.gov.lv, CC0)

**Verdict: PARTIAL.** fails: lead time (median 15.0 days (need 30))

| | |
|---|---|
| Signals | 1882 in the file, 1767 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 1026 of 1767 (95% interval 56% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.8% (organisation level; after the signal: 58%; n=1767) |
| Baseline 2: matched organisations without the signal | 0.1% (220 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 9.97 (95% interval 8.23 to 12.08) |
| Lift over matched organisations | 603.82 (95% interval 134.32 to 2714.42) |
| Lead time (signal to tender) | median 15.0 days; middle half 7.0 to 34.0; 29% at least 30 days ahead (n=1026) |
| Real tenders in scope | 70331; caught 1455 (2.1%); missed 68876 |
| Of those in Viran's dataset | 179 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1848 | 42% (781) | 1.4% (955 of 70331) | 15.15 |
| balanced | 90 | 1767 | 58% (1026) | 2.1% (1455 of 70331) | 9.97 |
| wide | 180 | 1605 | 64% (1022) | 2.5% (1752 of 70331) | 7.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1767 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 56% to 60% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.97 (95% interval 8.23 to 12.08) over a baseline of 5.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 603.82 (95% interval 134.32 to 2714.42) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 15.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-29: before 59% (725 of 1237), after 57% (301 of 530)

## Leakage
- Signals with any linked tender: 1204. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 250 (24%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-29: before 59% (725 of 1237), after 57% (301 of 530). Holds.

## Organisations
- 413 organisations in the signals, 413 found as buyers in the corpus (77 exact name, 0 by name inside name, 0 by key words, 336 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-06: Meža pētīšanas stacija, Opened with no bids: Meža reproduktīvā materiāla piegāde. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/94202)  
  **Predicted** If an EIS procedure is opened with no bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2023-05-07.  
  **Happened** 2023-04-06, 59 days later: Meža pētīšanas stacija, Meža reproduktīvā materiāla piegāde. [lveis:98374](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/98374)
- **Saw** 2023-05-30: Latvijas Nacionālais kultūras centrs, Opened with no bids: Degvielas iegāde Latvijas Nacionālā kultūras centra vajadzībām. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/101623)  
  **Predicted** If an EIS procedure is opened with no bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2023-08-28.  
  **Happened** 2023-06-06, 7 days later: Latvijas Nacionālais kultūras centrs, Degvielas iegāde Latvijas Nacionālā kultūras centra vajadzībām. [lveis:102753](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/102753)
- **Saw** 2025-10-06: Valsts ugunsdzēsības un glābšanas dienests, Opened with no bids: Rezultātu fiksēšanas iekārta ar metāla arku iegāde. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/155855)  
  **Predicted** If an EIS procedure is opened with no bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-01-04.  
  **Happened** 2025-11-09, 34 days later: Valsts ugunsdzēsības un glābšanas dienests, Rezultātu fiksēšanas iekārta ar metāla arku iegāde. [lveis:158957](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/158957)
- **Saw** 2025-12-23: Līvānu novada pašvaldība, Opened with no bids: Projektēšanas un autoruzraudzības darbu veikšana objektam „Lietus ūdens notekgrāvju pārbūve Daugavas, Grīvas un Jersikas ielās, Līvānos''. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/161546)  
  **Predicted** If an EIS procedure is opened with no bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-03-23.  
  **Happened** 2026-01-07, 15 days later: Līvānu novada pašvaldība, Projektēšanas un autoruzraudzības darbu veikšana objektam „Lietus ūdens notekgrāvju pārbūve Daugavas, Grīvas un Jersikas ielās, Līvānos''. [lveis:163160](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/163160)
- **Saw** 2026-08-17: Ludzas novada pašvaldība, Opened with no bids: Nirzas ezera pludmales labiekārtošana. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/178767)  
  **Predicted** If an EIS procedure is opened with no bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2026-11-15.  
  **Happened** 2026-08-19, 2 days later: Ludzas novada pašvaldība, Nirzas ezera pludmales labiekārtošana. [lveis:180076](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/180076)

Signals with no tender (false alarms): 2023-01-03 Jelgavas valstspilsētas pašvaldība; 2024-03-20 ''Augstsprieguma tīkls'' AS; 2025-08-07 Bauskas novada pašvaldība.
Tenders with no signal (misses): [lveis:183588](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183588) 2026-11-28; [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27; [ted:824863-2026](https://ted.europa.eu/en/notice/-/detail/824863-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4cd-baltbg-lv-eis-calls.jsonl (71868 tenders). Thresholds: lab/bench.py, top of file.
