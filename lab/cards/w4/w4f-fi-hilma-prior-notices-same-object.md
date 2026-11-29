# PROVEN: Finland: a prior notice or market consultation on Hilma, then the buyer's call for the same object

**Idea.** A Finnish buyer that posts a prior notice, a request for information or a market dialogue invitation on Hilma is preparing a purchase, so its call follows.
**Rule.** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi), the Finnish national procurement portal: prior information notices, requests for information and market consultation notices, EU-level and national

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 11978 in the file, 9099 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 3315 of 9099 (95% interval 35% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 36%; n=9080) |
| Baseline 2: matched organisations without the signal | 0.2% (323 control organisations) |
| Same organisations, same length of time just before the signal | 3.1% |
| Lift over random days | 12.76 (95% interval 11.28 to 14.43) |
| Lift over matched organisations | 183.18 (95% interval 115.52 to 290.47) |
| Lead time (signal to tender) | median 80.0 days; middle half 45.0 to 141.0; 90% at least 30 days ahead (n=3315) |
| Real tenders in scope | 96440; caught 9789 (10%); missed 86651 |
| Of those in Viran's dataset | 1487 in scope, 267 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 10528 | 31% (3278) | 8.0% (7687 of 96440) | 15.35 |
| balanced | 365 | 9099 | 36% (3315) | 10% (9789 of 96440) | 12.76 |
| wide | 540 | 8065 | 37% (3020) | 11% (10294 of 96440) | 10.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9099 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 35% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 12.76 (95% interval 11.28 to 14.43) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 183.18 (95% interval 115.52 to 290.47) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-27: before 37% (2334 of 6374), after 36% (981 of 2725)

## Leakage
- Signals with any linked tender: 4210. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 37% (2334 of 6374), after 36% (981 of 2725). Holds.

## Organisations
- 1049 organisations in the signals, 1033 found as buyers in the corpus (406 exact name, 0 by name inside name, 0 by key words, 627 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-22: AEL-Amiedu Oy, Hilma prior notice (national, form 9901): Tietopyyntö: ICT- perustietotekniikan palveluiden hankinta. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/80144/notice/116135/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2023-12-22.  
  **Happened** 2023-05-12, 141 days later: AEL-Amiedu Oy, Osallistumispyyntö: ICT-perustietotekniikan palveluiden hankinta. [hilma:O87940](https://www.hankintailmoitukset.fi/fi/public/procurement/87940/notice/128283/overview)
- **Saw** 2025-01-16: Jyväskylän koulutuskuntayhtymä Gradia, Hilma prior notice (national, form 9901): Kutsu markkinavuoropuheluun: Matkatoimistopalvelut. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/104903/notice/152500/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-04-06, 80 days later: Jyväskylän koulutuskuntayhtymä Gradia, Matkatoimistopalveluiden hankinta. [hilma:P15559](https://www.hankintailmoitukset.fi/fi/public/procedure/15559/enotice/22917/)
- **Saw** 2025-01-16: Hansel Oy, Hilma prior notice (EU, form 4): Autonvuokraus- ja minileasingpalvelut 2025-2027 (2029). [source](https://www.hankintailmoitukset.fi/fi/public/procedure/13225/enotice/19171/)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-08-15, 211 days later: Hansel Oy, Autonvuokraus- ja minileasingpalvelut 2025 (00708). [hilma:P18845](https://www.hankintailmoitukset.fi/fi/public/procedure/18845/enotice/28283/)
- **Saw** 2025-01-27: Pirkanmaan hyvinvointialue, Hilma prior notice (national, form 9901): Kutsu markkinavuoropuheluun: Pohjois-Pirkanmaan sosiaali- ja terveyspalvelut. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/104804/notice/152372/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-01-27.  
  **Happened** 2025-03-13, 45 days later: Pirkanmaan hyvinvointialue, Osallistumispyyntö: Pohjois-Pirkanmaan sosiaali- ja terveyspalvelut. [ted:163708-2025](https://ted.europa.eu/en/notice/-/detail/163708-2025)
- **Saw** 2025-02-12: Etelä-Pohjanmaan hyvinvointialue, Hilma prior notice (EU, form 4): TIETOPYYNTÖ: Laboratoriotarvikkeet. [source](https://www.hankintailmoitukset.fi/fi/public/procedure/13999/enotice/20387/)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) with the same title start within 365 days. Window closes 2026-02-12.  
  **Happened** 2025-03-13, 29 days later: Etelä-Pohjanmaan hyvinvointialue, Laboratoriotarvikkeet. [hilma:P14774](https://www.hankintailmoitukset.fi/fi/public/procedure/14774/enotice/21657/)

Signals with no tender (false alarms): 2021-01-05 Senaatti-kiinteistöt; 2022-12-29 Keski-Uudenmaan hyvinvointialue; 2024-08-01 Pääkaupunkiseudun Kaupunkiliikenne Oy.
Tenders with no signal (misses): [hilma:P40928](https://www.hankintailmoitukset.fi/fi/public/procedure/40928/enotice/63272/) 2026-11-28; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824748-2026](https://ted.europa.eu/en/notice/-/detail/824748-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-first-2021.jsonl (70288 tenders). Thresholds: lab/bench.py, top of file.
