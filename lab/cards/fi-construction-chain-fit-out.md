# PARTIAL: Finland: a works call for a named building, then the calls for what goes inside

**Idea.** A buyer that tenders the main works of a school, hall or hospital it names will later tender the furniture, equipment, IT and cleaning for that same building.
**Rule.** If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Hilma, the Finnish national procurement portal: works calls that name a public building (list from the construction-chain lane)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.7% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 902 in the file, 458 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 57 of 458 (95% interval 9.7% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.4% (203 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 25.00 (95% interval 6.73 to 92.80) |
| Lead time (signal to tender) | median 340.0 days; middle half 168.0 to 598.0; 96% at least 30 days ahead (n=57) |
| Real tenders in scope | 5872; caught 268 (4.6%); missed 5604 |
| Of those in Viran's dataset | 283 in scope, 30 caught |

## What to tune: how long we wait for the fit-out call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 716 | 8.2% (59) | 2.7% (159 of 5872) | 2.00 |
| balanced | 1095 | 458 | 12% (57) | 4.6% (268 of 5872) | n/a |
| wide | 1460 | 303 | 14% (42) | 4.8% (279 of 5872) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 458 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.7% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 6.73 to 92.80) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 340.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-18: before 13% (41 of 320), after 12% (16 of 138)

## Leakage
- Signals with any linked tender: 105. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-18: before 13% (41 of 320), after 12% (16 of 138). Holds.

## Organisations
- 321 organisations in the signals, 319 found as buyers in the corpus (318 exact name, 1 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-20: Akaan kaupunki, Works call for Viialan koulu (school, main contract, type not stated): Viialan yhtenäiskoulun tekninen KVR-urakka. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/47121/notice/65268/overview)  
  **Predicted** If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months. Window closes 2024-02-20.  
  **Happened** 2022-01-26, 340 days later: Akaan kaupunki, Viialan yhtenäiskoulun erityislasten tilojen kattonostinjärjestelmä. [hilma:2022-091296](https://www.hankintailmoitukset.fi/fi/public/procurement/64178/notice/91296/overview)
- **Saw** 2021-10-09: HUS Kiinteistöt Oy, Works call for Jorvin sairaala (hospital, new build or extension): HUS Jorvin sairaala, uusi osastorakennus, päätoteuttajan hankinta. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/54420/notice/74782/overview)  
  **Predicted** If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months. Window closes 2024-10-08.  
  **Happened** 2023-12-15, 797 days later: HUS Kiinteistöt Oy, 183001 Jorvin sairaala Uusi osastorakennus KSL Hankintaosio 1. [ted:761516-2023](https://ted.europa.eu/en/notice/-/detail/761516-2023)
- **Saw** 2022-09-01: Pohjois-Karjalan hankintatoimi, Works call for Rantakylän kirjasto (library or culture, renovation): Rantakylän kirjaston ja nuorisotilojen peruskorjauksen sähköurakka. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/74733/notice/107571/overview)  
  **Predicted** If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months. Window closes 2025-08-31.  
  **Happened** 2023-02-16, 168 days later: Pohjois-Karjalan hankintatoimi, Rantakylän kirjaston kirjastokalusteet. [hilma:2023-120416](https://www.hankintailmoitukset.fi/fi/public/procurement/82819/notice/120416/overview)
- **Saw** 2022-10-02: Ranuan kunta, Works call for Ranuan koulu (school, main contract, type not stated): Ranuan yläkoulu-lukion KVR-urakka. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/76015/notice/109618/overview)  
  **Predicted** If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months. Window closes 2025-10-01.  
  **Happened** 2024-05-22, 598 days later: Ranuan kunta, Ranuan yläkoulu-lukion irtokalustehankinta. [hilma:2024-146471](https://www.hankintailmoitukset.fi/fi/public/procurement/100142/notice/146471/overview)
- **Saw** 2023-03-25: Varsinais-Suomen hyvinvointialue, Works call for Salon sairaala (hospital, new build or extension): Salon sairaala uudisrakennus putkiurakka. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/80200/notice/123904/overview)  
  **Predicted** If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months. Window closes 2026-03-24.  
  **Happened** 2023-05-05, 41 days later: Varsinais-Suomen hyvinvointialue, Salon sairaalan endoskooppien pesu- ja desinfektiokone ja kuivauskaappijärjestelmä. [ted:268801-2023](https://ted.europa.eu/en/notice/-/detail/268801-2023)

Signals with no tender (false alarms): 2021-01-09 Mäntsälän kunta; 2021-11-12 Pohjois-Karjalan hankintatoimi; 2022-12-16 Helsingin kaupunki, kaupunkiympäristön toimiala.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:827994-2026](https://ted.europa.eu/en/notice/-/detail/827994-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-construction-chain.md", "n_signals": 862, "hit_rate": 0.122, "median_lead_days": 422, "baseline": 0.023, "verdict": null, "text": "105 of 862 named buildings (works calls 2019 to 2023) got a fit-out call naming the building within 36 months, median 422 days; placebo 58 after against 11 before, of 481"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-2021.jsonl (56946 tenders). Thresholds: lab/bench.py, top of file.
