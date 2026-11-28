# DEAD: Finland: a council meeting says aloud that a tender is coming

**Idea.** When an official or member says in a streamed council meeting that something will be put out to tender, the tender follows.
**Rule.** If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** YouTube automatic captions of streamed meetings of 20 Finnish wellbeing-county and city councils, 2024-09 to 2026-11

**Verdict: DEAD.** these organisations publish such a tender anyway: 79% of random days are followed by one inside the window, so the best possible lift is 1.26 and the measured one is 1.09

| | |
|---|---|
| Signals | 39 in the file, 15 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 87%: 13 of 15 (95% interval 62% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 79% (organisation level; after the signal: 87%; n=15) |
| Baseline 2: matched organisations without the signal | 83% (29 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.09 (95% interval 0.78 to 1.52) |
| Lift over matched organisations | 1.05 (95% interval 0.76 to 1.44) |
| Lead time (signal to tender) | median 33.0 days; middle half 13.0 to 49.0; 62% at least 30 days ahead (n=13) |
| Real tenders in scope | 2558; caught 243 (9.5%); missed 2315 |
| Of those in Viran's dataset | 167 in scope, 6 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 28 | 71% (20) | 3.7% (95 of 2558) | 1.27 |
| balanced | 365 | 15 | 87% (13) | 9.5% (243 of 2558) | 1.09 |
| wide | 730 | 1 | 0% (0) | 13% (328 of 2558) | 0.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 15 scoreable signals (need 30)
- PASS **hit rate**: 87%, 95% interval 62% to 96% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.78 to 1.52) over a baseline of 79%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.05 (95% interval 0.76 to 1.44) over a baseline of 83%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-09-23: before 80% (8 of 10), after 100% (5 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (7.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-23: before 80% (8 of 10), after 100% (5 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-10: Länsi-Uudenmaan hyvinvointialue, Spoken in a council meeting (announced): telephone system / puhelinjärjestelmä | timing said: during 2025 (E7LLLL2AO_O@13647). [source](https://www.youtube.com/watch?v=E7LlLl2AO_o&t=13647s)  
  **Predicted** If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 days. Window closes 2025-12-10.  
  **Happened** 2024-12-23, 13 days later: Länsi-Uudenmaan hyvinvointialue, Taloushallinnon järjestelmäkokonaisuuden ja siihen liittyvien palveluiden hankinta. [ted:788876-2024](https://ted.europa.eu/en/notice/-/detail/788876-2024)
- **Saw** 2024-12-13: Vantaan kaupunki, Spoken in a council meeting (announced): maintenance of rest and stop areas / levähdys- ja pysähdysalueiden ylläpito | timing said: re-tender needed; depends on ELY funding beyond 27 June (7RCQUBTANUG@6869). [source](https://www.youtube.com/watch?v=7RcQUbTAnUg&t=6869s)  
  **Predicted** If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 days. Window closes 2025-12-13.  
  **Happened** 2025-01-15, 33 days later: Vantaan kaupunki, Asiakkuudenhallintajärjestelmän hankinta. [ted:26074-2025](https://ted.europa.eu/en/notice/-/detail/26074-2025)
- **Saw** 2025-09-23: Tampereen kaupunki, Spoken in a council meeting (announced): cafe and sauna pavilion building / kahvila- ja saunapaviljonkirakennus (PK6YOPT_AWQ@4398). [source](https://www.youtube.com/watch?v=PK6yOpt_AwQ&t=4398s)  
  **Predicted** If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 days. Window closes 2026-09-23.  
  **Happened** 2025-09-30, 7 days later: Tampereen kaupunki, Tampereen kaupungintalon ravintola-, kahvila- ja kokoustarjoilupalvelut sekä Raatihuoneen edustuspalvelut. [ted:636614-2025](https://ted.europa.eu/en/notice/-/detail/636614-2025)
- **Saw** 2025-10-20: Vantaan kaupunki, Spoken in a council meeting (announced): tram vehicles / raitiovaunut (NYVAGAOFRYG@3733). [source](https://www.youtube.com/watch?v=NyVAGAofRyg&t=3733s)  
  **Predicted** If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 days. Window closes 2026-10-20.  
  **Happened** 2026-01-02, 74 days later: Vantaan kaupunki, Suurtalouskeittiölaitteiden, tarjoilu- ja rst-kalusteiden, elintarvikevarastokalusteiden ja lämpökuljetusvaunujen hankinta sekä niiden ja kylmälaitteiden huolto- ja korjauspalvelujen hankinta. [ted:1159-2026](https://ted.europa.eu/en/notice/-/detail/1159-2026)
- **Saw** 2025-11-03: Pirkanmaan hyvinvointialue, Spoken in a council meeting (announced): respite care services for disabled persons (carer leave and short-term care) / vammaisten henkilöiden omaishoidonvapaiden ja lyhytaikaisen huolenpidon palvelut | timing said: early next year (CCHCBAIVFRS@1737). [source](https://www.youtube.com/watch?v=CChCBaIVFrs&t=1737s)  
  **Predicted** If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 days. Window closes 2026-11-03.  
  **Happened** 2025-12-22, 49 days later: Pirkanmaan hyvinvointialue, Täydentävä kilpailutus: Apteekkipalvelut ikäihmisten ja vammaisten kotona asumista tukevien ja asumisen palveluiden toimintayksiköihin. [ted:852285-2025](https://ted.europa.eu/en/notice/-/detail/852285-2025)

Signals with no tender (false alarms): 2024-09-04 Etelä-Karjalan hyvinvointialue (NXKBO0BPZEE@5843); 2025-05-28 Vantaan kaupunki (LT3PPMSWRJG@1485).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27; [ted:826098-2026](https://ted.europa.eu/en/notice/-/detail/826098-2026) 2026-11-27.

## Earlier claim
- {"where": "w3-meetings-wide.md, first measured result; council-audio.md; signals_summary.csv row council-audio", "n_signals": 39, "hit_rate": 0.33, "median_lead_days": 95, "baseline": 0.0, "verdict": "PARTIAL", "text": "13 of 39 statements have a TED notice of the same buyer for the same object after the statement (model match, hand check in progress); 8 only before; wrong-buyer placebo 0 of 39. council-audio: 4 spoken statements with a later notice at 95, 86, 21 and 204/231 days, 3 misses"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
