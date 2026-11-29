# PARTIAL: Latvia: a tender is opened with a single bid

**Idea.** On opening day the EIS record shows exactly one bidder: one in four of these procedures is cancelled and comes back.
**Rule.** If an EIS procedure is opened with exactly one bidder, expect a new call from the same buyer with the same title words within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Latvia EIS e-tendering open data: bid openings (data.gov.lv, CC0)

**Verdict: PARTIAL.** fails: lead time (median 23.0 days (need 30))

| | |
|---|---|
| Signals | 10993 in the file, 10330 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 1905 of 10330 (95% interval 18% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 18%; n=10330) |
| Baseline 2: matched organisations without the signal | 0.1% (125 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 2.91 (95% interval 2.67 to 3.16) |
| Lift over matched organisations | 224.18 (95% interval 114.34 to 439.51) |
| Lead time (signal to tender) | median 23.0 days; middle half 12.0 to 39.0; 37% at least 30 days ahead (n=1905) |
| Real tenders in scope | 77049; caught 2751 (3.6%); missed 74298 |
| Of those in Viran's dataset | 199 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 10785 | 12% (1287) | 2.1% (1614 of 77049) | 4.35 |
| balanced | 90 | 10330 | 18% (1905) | 3.6% (2751 of 77049) | 2.91 |
| wide | 180 | 9562 | 21% (2012) | 4.3% (3307 of 77049) | 1.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 10330 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 18% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.91 (95% interval 2.67 to 3.16) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 224.18 (95% interval 114.34 to 439.51) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 23.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-31: before 19% (1385 of 7241), after 17% (520 of 3089)

## Leakage
- Signals with any linked tender: 2442. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 235 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-31: before 19% (1385 of 7241), after 17% (520 of 3089). Holds.

## Organisations
- 756 organisations in the signals, 756 found as buyers in the corpus (185 exact name, 0 by name inside name, 0 by key words, 571 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-11: 'Daugavpils ūdens' SIA, Opened with one bid: Gaisa pūtēju uzstādīšanas darbi. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/98058)  
  **Predicted** If an EIS procedure is opened with exactly one bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2023-07-10.  
  **Happened** 2023-04-17, 6 days later: 'Daugavpils ūdens' SIA, Gaisa pūtēju uzstādīšanas darbi. [lveis:99780](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/99780)
- **Saw** 2023-05-03: Rīgas Austrumu klīniskā universitātes slimnīca, Opened with one bid: Negāzēta dzeramā ūdens piegāde SIA “Rīgas Austrumu klīniskā universitātes slimnīca”. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/99535)  
  **Predicted** If an EIS procedure is opened with exactly one bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2023-08-01.  
  **Happened** 2023-05-26, 23 days later: Rīgas Austrumu klīniskā universitātes slimnīca, Negāzēta dzeramā ūdens piegāde SIA “Rīgas Austrumu klīniskā universitātes slimnīca”. [lveis:101968](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/101968)
- **Saw** 2023-05-19: RD iestāde: RĪGAS DOMES SATIKSMES DEPARTAMENTS. RD iestādes kods: 213, Opened with one bid: Būvmateriālu testēšana. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/100841)  
  **Predicted** If an EIS procedure is opened with exactly one bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2023-08-17.  
  **Happened** 2023-05-31, 12 days later: RD iestāde: RĪGAS DOMES SATIKSMES DEPARTAMENTS. RD iestādes kods: 213, Būvmateriālu testēšana. [lveis:102375](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/102375)
- **Saw** 2023-10-26: Valsts ieņēmumu dienests, Opened with one bid: Tipogrāfiski iespiežamo veidlapu piegāde. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/106290)  
  **Predicted** If an EIS procedure is opened with exactly one bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2024-01-24.  
  **Happened** 2023-12-04, 39 days later: Valsts ieņēmumu dienests, Tipogrāfiski iespiežamo veidlapu piegāde. [lveis:113256](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/113256)
- **Saw** 2024-07-05: RD iestāde: Rīgas valstspilsētas pašvaldības aģentūra ''Rīgas digitālā aģentūra''. RD iestādes kods: 216, Opened with one bid: Rindu vadības sistēmu uzstādīšana un apkalpošana. [source](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/126088)  
  **Predicted** If an EIS procedure is opened with exactly one bidder, expect a new call from the same buyer with the same title words within 180 days. Window closes 2024-10-03.  
  **Happened** 2024-09-02, 59 days later: RD iestāde: Rīgas valstspilsētas pašvaldības aģentūra ''Rīgas digitālā aģentūra''. RD iestādes kods: 216, Rindu vadības sistēmu uzstādīšana un apkalpošana. [lveis:130918](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/130918)

Signals with no tender (false alarms): 2023-01-03 Valmieras tehnikums; 2024-04-09 Rīgas Austrumu klīniskā universitātes slimnīca; 2025-07-03 Rīgas namu pārvaldnieks, SIA.
Tenders with no signal (misses): [lveis:187008](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/187008) 2026-11-28; [lveis:187010](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/187010) 2026-11-28; [lveis:183588](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183588) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-28; plus lab/corpus_extra/w4cd-baltbg-lv-eis-calls.jsonl (71868 tenders). Thresholds: lab/bench.py, top of file.
