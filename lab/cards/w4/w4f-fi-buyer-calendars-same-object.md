# PROVEN: Finland: a row on a buyer's own tender calendar, then the call for the same object

**Idea.** Finnish purchasing bodies keep public calendars of the tenders they are preparing; a row on the calendar is a working title of a real tender, so the call follows.
**Rule.** If a Finnish buyer lists an object on its tender calendar, expect a call from the same buyer (or the buyers it purchases for) with the same title start within 365 days of the first listing.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Buyer tender calendars: hankintakalenteri.fi (shared calendar of about 30 buyers), Tuomi Logistiikka, HUS list of upcoming tenders; history from the Internet Archive

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2781 in the file, 1820 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 620 of 1820 (95% interval 32% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 34%; n=1820) |
| Baseline 2: matched organisations without the signal | 0.8% (60 control organisations) |
| Same organisations, same length of time just before the signal | 7.8% |
| Lift over random days | 5.45 (95% interval 4.51 to 6.58) |
| Lift over matched organisations | 42.21 (95% interval 25.27 to 70.51) |
| Lead time (signal to tender) | median 93.5 days; middle half 40.8 to 162.2; 80% at least 30 days ahead (n=620) |
| Real tenders in scope | 20869; caught 2005 (9.6%); missed 18864 |
| Of those in Viran's dataset | 296 in scope, 74 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2440 | 25% (615) | 7.0% (1451 of 20869) | 6.70 |
| balanced | 365 | 1820 | 34% (620) | 9.6% (2005 of 20869) | 5.45 |
| wide | 540 | 1581 | 36% (572) | 11% (2253 of 20869) | 4.64 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1820 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 32% to 36% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.45 (95% interval 4.51 to 6.58) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 42.21 (95% interval 25.27 to 70.51) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-26: before 33% (421 of 1274), after 36% (199 of 546)

## Leakage
- Signals with any linked tender: 863. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 38 (6.1%). Signals dated by an archive copy or an estimate: 723. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-26: before 33% (421 of 1274), after 36% (199 of 546). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (26 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-04: Siun sote - Pohjois-Karjalan sosiaali- ja terveyspalvelujen kuntayhtymä, Tender calendar row (hankintakalenteri.fi shared calendar): Markkinointiviestinnän palvelut. [source](https://web.archive.org/web/20220517231100/http://hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat)  
  **Predicted** If a Finnish buyer lists an object on its tender calendar, expect a call from the same buyer (or the buyers it purchases for) with the same title start within 365 days of the first listing. Window closes 2023-03-04.  
  **Happened** 2022-04-13, 40 days later: Pohjois-Karjalan hankintatoimi, Markkinointiviestinnän palvelut Joensuun seutu 2022 - 2024. [ted:195483-2022](https://ted.europa.eu/en/notice/-/detail/195483-2022)
- **Saw** 2023-02-14: Pohjois-Karjalan hankintatoimi, Tender calendar row (hankintakalenteri.fi shared calendar): Liperin kunnan työterveyshuoltopalvelut. [source](https://web.archive.org/web/20230326204344/http://www.hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat)  
  **Predicted** If a Finnish buyer lists an object on its tender calendar, expect a call from the same buyer (or the buyers it purchases for) with the same title start within 365 days of the first listing. Window closes 2024-02-14.  
  **Happened** 2023-10-24, 252 days later: Pohjois-Karjalan hankintatoimi, Liperin kunnan työterveyshuoltopalvelut. [hilma:P1002](https://www.hankintailmoitukset.fi/fi/public/procedure/1002/enotice/1106/)
- **Saw** 2024-02-27: Tuomi Logistiikka Oy, Tender calendar row (Tuomi Logistiikka calendar): Kalan hankinta. [source](https://web.archive.org/web/20240227112533/https://www.tuomi.fi/palvelut/hankinta/hankintakalenteri/)  
  **Predicted** If a Finnish buyer lists an object on its tender calendar, expect a call from the same buyer (or the buyers it purchases for) with the same title start within 365 days of the first listing. Window closes 2025-02-26.  
  **Happened** 2024-08-07, 162 days later: Tuomi Logistiikka Oy, Kalan hankinta. [ted:475462-2024](https://ted.europa.eu/en/notice/-/detail/475462-2024)
- **Saw** 2024-03-14: Sansia Oy, Tender calendar row (hankintakalenteri.fi shared calendar): Sansia Oy:n ohjaamat koulukuljetukset, Kangaslampi reitti A, Varkauden kaupunki. [source](https://web.archive.org/web/20240527022235/http://www.hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat)  
  **Predicted** If a Finnish buyer lists an object on its tender calendar, expect a call from the same buyer (or the buyers it purchases for) with the same title start within 365 days of the first listing. Window closes 2025-03-14.  
  **Happened** 2024-03-27, 13 days later: Sansia Oy, Sansia Oy:n ohjaamat koulukuljetukset, Kangaslampi reitti A, Varkauden kaupunki. [hilma:P5925](https://www.hankintailmoitukset.fi/fi/public/procedure/5925/enotice/7506/)
- **Saw** 2024-03-26: Sansia Oy, Tender calendar row (hankintakalenteri.fi shared calendar): Autotransfuusiolaitteet. [source](https://web.archive.org/web/20240527022235/http://www.hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat)  
  **Predicted** If a Finnish buyer lists an object on its tender calendar, expect a call from the same buyer (or the buyers it purchases for) with the same title start within 365 days of the first listing. Window closes 2025-03-26.  
  **Happened** 2024-06-27, 93 days later: Sansia Oy, Autotransfuusiolaitteet. [hilma:P8586](https://www.hankintailmoitukset.fi/fi/public/procedure/8586/enotice/11601/)

Signals with no tender (false alarms): 2021-01-08 Pohjois-Karjalan hankintatoimi; 2022-12-05 Pohjois-Karjalan hankintatoimi; 2024-04-25 Kymenlaakson hyvinvointialue.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:825522-2026](https://ted.europa.eu/en/notice/-/detail/825522-2026) 2026-11-27; [ted:825617-2026](https://ted.europa.eu/en/notice/-/detail/825617-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-first-2021.jsonl (70288 tenders). Thresholds: lab/bench.py, top of file.
