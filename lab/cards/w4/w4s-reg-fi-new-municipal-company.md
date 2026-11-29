# PARTIAL: Finland: a newly registered company with a municipality's name and a public-service word becomes a buyer

**Idea.** A town that moves its water works, premises, catering or a new school into a company creates a buyer that did not exist before; the trade register shows the company the day it is registered, months before its first call for tenders.
**Rule.** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PRH (Finnish Patent and Registration Office) open data: trade register, all companies dump and YTJ API, CC BY 4.0

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.48 (95% interval 0.97 to 2.25) over a baseline of 49%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.21 (95% interval 0.90 to 1.64) over a baseline of 63%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 225 in the file, 38 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 29 of 38 (95% interval 61% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 49% (organisation level; after the signal: 73%; n=30) |
| Baseline 2: matched organisations without the signal | 63% (110 control organisations) |
| Same organisations, same length of time just before the signal | 5.6% |
| Lift over random days | 1.48 (95% interval 0.97 to 2.25) |
| Lift over matched organisations | 1.21 (95% interval 0.90 to 1.64) |
| Lead time (signal to tender) | median 209.0 days; middle half 83.0 to 323.0; 83% at least 30 days ahead (n=29) |
| Real tenders in scope | 1155; caught 425 (37%); missed 730 |
| Of those in Viran's dataset | 32 in scope, 13 caught |

## What to tune: how long we wait for the new company's first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 43 | 58% (25) | 19% (225 of 1155) | 1.70 |
| balanced | 730 | 38 | 76% (29) | 37% (425 of 1155) | 1.48 |
| wide | 1095 | 26 | 85% (22) | 53% (613 of 1155) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 38 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 61% to 87% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.48 (95% interval 0.97 to 2.25) over a baseline of 49%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.21 (95% interval 0.90 to 1.64) over a baseline of 63%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 209.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-27: before 69% (18 of 26), after 92% (11 of 12)

## Leakage
- Signals with any linked tender: 45. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 69% (18 of 26), after 92% (11 of 12). Holds.

## Organisations
- 225 organisations in the signals, 48 found as buyers in the corpus (25 exact name, 0 by name inside name, 5 by key words, 18 by national id); 177 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-18: Helsingin Velvoitepysäköinti Oy, New company registered: Helsingin Velvoitepysäköinti Oy (municipal service word; business line 82100; seat HELSINKI) (3398040-4). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3398040-4)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2025-12-17.  
  **Happened** 2024-03-10, 83 days later: Helsingin Velvoitepysäköinti Oy, Malmin uimahallin pysäköintitalon projektinjohtourakka. [hilma:2024-007418](None)
- **Saw** 2024-04-08: Vimpelin Invest Oy, New company registered: Vimpelin Invest Oy (municipal service word; business line 68203; seat VIMPELI) (3437576-7). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3437576-7)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2026-04-08.  
  **Happened** 2025-07-08, 456 days later: Vimpelin Invest Oy, Vimpelin Invest Oy (Tikli Group Oy:n tuotanto- ja toimistorakennus) KVR-urakka. [hilma:2025-030044](None)
- **Saw** 2024-04-11: Simonkylän valokuitu osk, New company registered: Simonkylän valokuitu osk (utility word; business line 42220; seat FILPUS) (3429695-4). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3429695-4)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2026-04-11.  
  **Happened** 2025-02-28, 323 days later: Simonkylän valokuitu osk, Simonkylän valokuituverkon rakentaminen. [hilma:2025-155202](None)
- **Saw** 2024-08-15: Heinolan Tilapalvelut Oy, New company registered: Heinolan Tilapalvelut Oy (municipal service word; business line 81100; seat HEINOLA) (3466787-4). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3466787-4)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2026-08-15.  
  **Happened** 2025-03-12, 209 days later: Heinolan Tilapalvelut Oy, Lyseonmäen koulun pihan rakentaminen. [hilma:2025-155658](None)
- **Saw** 2024-08-28: Pöytyän Vuokra-asunnot Oy, New company registered: Pöytyän Vuokra-asunnot Oy (municipal service word; business line 68201; seat RIIHIKOSKI) (3459636-7). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3459636-7)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2026-08-28.  
  **Happened** 2024-09-11, 14 days later: Pöytyän Vuokra-asunnot Oy, Isännöintipalvelut. [hilma:2024-148975](https://www.hankintailmoitukset.fi/fi/public/procurement/102135/notice/148975/overview)

Signals with no tender (false alarms): 2021-01-04 Kihniön Vesi ja Lämpö Oy (3179458-7); 2021-06-29 Haminan Kaukolämpö Oy (3219597-3); 2022-08-03 Isonkyrön Kehitys Oy (3294149-7).
Tenders with no signal (misses): [ted:827632-2026](https://ted.europa.eu/en/notice/-/detail/827632-2026) 2026-11-27; [ted:827720-2026](https://ted.europa.eu/en/notice/-/detail/827720-2026) 2026-11-27; [ted:819209-2026](https://ted.europa.eu/en/notice/-/detail/819209-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4s-fi-hilma-calls-firstpub.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
