# PROVEN: Finland: a planned-procurement entry on Hilma, then the buyer's call for the same object

**Idea.** A Finnish buyer that lists a purchase among its planned procurements on Hilma has decided to buy, so its call follows.
**Rule.** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi): planned procurement entries (Suunnitellut hankinnat), the buyers' own advance list

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1257 in the file, 838 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 154 of 838 (95% interval 16% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 18%; n=838) |
| Baseline 2: matched organisations without the signal | 0.8% (208 control organisations) |
| Same organisations, same length of time just before the signal | 3.0% |
| Lift over random days | 5.77 (95% interval 3.87 to 8.59) |
| Lift over matched organisations | 22.39 (95% interval 10.51 to 47.72) |
| Lead time (signal to tender) | median 82.0 days; middle half 38.0 to 163.2; 80% at least 30 days ahead (n=154) |
| Real tenders in scope | 13113; caught 442 (3.4%); missed 12671 |
| Of those in Viran's dataset | 402 in scope, 8 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1078 | 14% (147) | 2.5% (327 of 13113) | 6.32 |
| balanced | 365 | 838 | 18% (154) | 3.4% (442 of 13113) | 5.77 |
| wide | 540 | 628 | 21% (131) | 3.7% (489 of 13113) | 7.70 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 838 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 16% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.77 (95% interval 3.87 to 8.59) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 22.39 (95% interval 10.51 to 47.72) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 82.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-07: before 18% (105 of 586), after 19% (49 of 252)

## Leakage
- Signals with any linked tender: 215. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-07: before 18% (105 of 586), after 19% (49 of 252). Holds.

## Organisations
- 73 organisations in the signals, 69 found as buyers in the corpus (36 exact name, 0 by name inside name, 0 by key words, 33 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-29: Istekki Oy, Hilma planned procurement: Itseilmoittautumisjärjestelmä. [source](https://www.hankintailmoitukset.fi/fi/public/plan/160)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2025-02-28.  
  **Happened** 2024-11-24, 269 days later: Istekki Oy, Itseilmoittautumisjärjestelmä ja itseilmoittautumislaitteet. [hilma:P11979](https://www.hankintailmoitukset.fi/fi/public/procedure/11979/enotice/17126/)
- **Saw** 2024-05-06: Pohjois-Pohjanmaan hyvinvointialue, Hilma planned procurement: Mielenterveys- ja päihdeasumispalveluiden hankinta. [source](https://www.hankintailmoitukset.fi/fi/public/plan/226)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2025-05-06.  
  **Happened** 2024-06-13, 38 days later: Pohjois-Pohjanmaan hyvinvointialue, Mielenterveys- ja päihdeasumispalveluiden hankinta. [ted:348557-2024](https://ted.europa.eu/en/notice/-/detail/348557-2024)
- **Saw** 2024-11-01: Turun kaupunki, Hilma planned procurement: Kiinteistöjenhoitopalvelut, Hirvensalo. [source](https://www.hankintailmoitukset.fi/fi/public/plan/388)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2025-11-01.  
  **Happened** 2025-01-21, 81 days later: Turun kaupunki, Kiinteistöjenhoitopalvelut, Hirvensalo. [hilma:P13363](https://www.hankintailmoitukset.fi/fi/public/procedure/13363/enotice/19399/)
- **Saw** 2025-02-25: Päijät-Hämeen hyvinvointialue, Hilma planned procurement: Henkilökuljetusten välityskeskuskilpailutus. [source](https://www.hankintailmoitukset.fi/fi/public/plan/653)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-02-25.  
  **Happened** 2025-03-09, 12 days later: Päijät-Hämeen hyvinvointialue, Henkilökuljetusten välityskeskuspalvelu Päijät-Hämeen hyvinvointialueelle. [hilma:P14676](https://www.hankintailmoitukset.fi/fi/public/procedure/14676/enotice/21515/)
- **Saw** 2025-09-12: Istekki Oy, Hilma planned procurement: Sijaisvälitysjärjestelmä. [source](https://www.hankintailmoitukset.fi/fi/public/plan/838)  
  **Predicted** If a Finnish buyer publishes a planned-procurement entry on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-09-12.  
  **Happened** 2026-02-20, 161 days later: Istekki Oy, Sijaisvälitysjärjestelmä. [ted:120679-2026](https://ted.europa.eu/en/notice/-/detail/120679-2026)

Signals with no tender (false alarms): 2024-01-02 Lahden kaupunki; 2024-07-01 Pohjois-Pohjanmaan hyvinvointialue; 2025-02-28 Hansel Oy.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-first-2021.jsonl (70288 tenders). Thresholds: lab/bench.py, top of file.
