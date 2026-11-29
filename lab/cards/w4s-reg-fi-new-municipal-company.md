# PARTIAL: Finland: a newly registered company with a municipality's name and a public-service word becomes a buyer

**Idea.** A town that moves its water works, premises, catering or a new school into a company creates a buyer that did not exist before; the trade register shows the company the day it is registered, months before its first call for tenders.
**Rule.** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PRH (Finnish Patent and Registration Office) open data: trade register, all companies dump and YTJ API, CC BY 4.0

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.37 (95% interval 0.93 to 2.02) over a baseline of 54%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.22 (95% interval 0.90 to 1.67) over a baseline of 62%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 225 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 28 of 37 (95% interval 60% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 74%; n=31) |
| Baseline 2: matched organisations without the signal | 62% (100 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 1.37 (95% interval 0.93 to 2.02) |
| Lift over matched organisations | 1.22 (95% interval 0.90 to 1.67) |
| Lead time (signal to tender) | median 210.5 days; middle half 83.8 to 352.2; 82% at least 30 days ahead (n=28) |
| Real tenders in scope | 1117; caught 399 (36%); missed 718 |
| Of those in Viran's dataset | 32 in scope, 13 caught |

## What to tune: how long we wait for the new company's first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 42 | 55% (23) | 19% (217 of 1117) | 1.47 |
| balanced | 730 | 37 | 76% (28) | 36% (399 of 1117) | 1.37 |
| wide | 1095 | 26 | 85% (22) | 52% (582 of 1117) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 60% to 87% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 0.93 to 2.02) over a baseline of 54%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.22 (95% interval 0.90 to 1.67) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 210.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-27: before 69% (18 of 26), after 91% (10 of 11)

## Leakage
- Signals with any linked tender: 44. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 69% (18 of 26), after 91% (10 of 11). Holds.

## Organisations
- 225 organisations in the signals, 47 found as buyers in the corpus (24 exact name, 0 by name inside name, 5 by key words, 18 by national id); 178 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-04: Kiinteistöosakeyhtiö Laakson yhteissairaala, New company registered: Kiinteistöosakeyhtiö Laakson yhteissairaala (real-estate company named after a public building; business line 68203; seat HELSINKI) (3202258-9). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3202258-9)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2023-05-04.  
  **Happened** 2021-11-23, 203 days later: Kiinteistöosakeyhtiö Laakson yhteissairaala, LYS Laakson yhteissairaalan allianssi; talousasiantuntija. [ted:597590-2021](https://ted.europa.eu/en/notice/-/detail/597590-2021)
- **Saw** 2021-07-13: Kiinteistö Oy Lempäälän Uimahalli, New company registered: Kiinteistö Oy Lempäälän Uimahalli (real-estate company named after a public building; business line 68203; seat LEMPÄÄLÄ) (3216682-2). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3216682-2)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2023-07-13.  
  **Happened** 2021-10-04, 83 days later: Lempäälän uimahalli-kylpylä Koy, Lempäälän uimahalli-kylpylän rakennuttajakonsultti. [ted:500078-2021](https://ted.europa.eu/en/notice/-/detail/500078-2021)
- **Saw** 2021-09-10: Larsmo Vatten och Avlopp Ab, New company registered: Larsmo Vatten och Avlopp Ab (utility word; business line 43220; seat LUOTO) (3231252-7). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3231252-7)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2023-09-10.  
  **Happened** 2022-08-19, 343 days later: Larsmo kommun, Sähköenergian hankinta. [ted:452271-2022](https://ted.europa.eu/en/notice/-/detail/452271-2022)
- **Saw** 2024-04-08: Vimpelin Invest Oy, New company registered: Vimpelin Invest Oy (municipal service word; business line 68203; seat VIMPELI) (3437576-7). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3437576-7)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2026-04-08.  
  **Happened** 2025-07-08, 456 days later: Vimpelin Invest Oy, Vimpelin Invest Oy (Tikli Group Oy:n tuotanto- ja toimistorakennus) KVR-urakka. [ted:443037-2025](https://ted.europa.eu/en/notice/-/detail/443037-2025)
- **Saw** 2024-08-28: Pöytyän Vuokra-asunnot Oy, New company registered: Pöytyän Vuokra-asunnot Oy (municipal service word; business line 68201; seat RIIHIKOSKI) (3459636-7). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3459636-7)  
  **Predicted** If a company is registered in the Finnish trade register with a municipality's name plus a public-service word (or as a real-estate company named after a public building), expect that company's own first call for tenders on Hilma or TED within 730 days. Window closes 2026-08-28.  
  **Happened** 2024-09-11, 14 days later: Pöytyän Vuokra-asunnot Oy, Isännöintipalvelut. [hilma:2024-148975](https://www.hankintailmoitukset.fi/fi/public/procurement/102135/notice/148975/overview)

Signals with no tender (false alarms): 2021-01-04 Kihniön Vesi ja Lämpö Oy (3179458-7); 2021-06-29 Haminan Kaukolämpö Oy (3219597-3); 2022-08-03 Isonkyrön Kehitys Oy (3294149-7).
Tenders with no signal (misses): [ted:827632-2026](https://ted.europa.eu/en/notice/-/detail/827632-2026) 2026-11-27; [ted:827720-2026](https://ted.europa.eu/en/notice/-/detail/827720-2026) 2026-11-27; [ted:819209-2026](https://ted.europa.eu/en/notice/-/detail/819209-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-2021.jsonl (56946 tenders). Thresholds: lab/bench.py, top of file.
