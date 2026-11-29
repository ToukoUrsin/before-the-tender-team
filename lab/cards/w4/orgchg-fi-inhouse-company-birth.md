# PARTIAL: Finland: a new publicly owned in-house company is registered -> its first own call

**Idea.** A newly registered in-house company has no purchasing history; does a register birth predict a first call, and how soon?
**Rule.** If a publicly owned in-house company is entered in the business register on day S, expect its first own call for tenders within 24 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PRH business register open data (YTJ) for the in-house units named in the State Treasury in-house contract register

**Verdict: PARTIAL.** fails: enough signals (12 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.16 (95% interval 0.57 to 2.38) over a baseline of 50%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.15 (95% interval 0.56 to 2.36) over a baseline of 50%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-12-23: before 50% (4 of 8), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 24 in the file, 12 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 7 of 12 (95% interval 32% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 50% (organisation level; after the signal: 58%; n=12) |
| Baseline 2: matched organisations without the signal | 50% (65 control organisations) |
| Same organisations, same length of time just before the signal | 8.3% |
| Lift over random days | 1.16 (95% interval 0.57 to 2.38) |
| Lift over matched organisations | 1.15 (95% interval 0.56 to 2.36) |
| Lead time (signal to tender) | median 146.0 days; middle half 126.0 to 231.0; 86% at least 30 days ahead (n=7) |
| Real tenders in scope | 274; caught 36 (13%); missed 238 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how long after registration we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 12 | 33% (4) | 5.5% (15 of 274) | 0.86 |
| balanced | 365 | 12 | 58% (7) | 13% (36 of 274) | 1.16 |
| wide | 730 | 11 | 73% (8) | 26% (72 of 274) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 12 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 32% to 81% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 0.57 to 2.38) over a baseline of 50%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.15 (95% interval 0.56 to 2.36) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 146.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-12-23: before 50% (4 of 8), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-23: before 50% (4 of 8), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 24 organisations in the signals, 17 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 11 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-29: PPP-Köökki Oy, In-house company PPP-Köökki Oy entered in the business register (business ID 3297457-1); owned by 4 contracting authorities in the State Treasury in-house contract register (3297457-1). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3297457-1)  
  **Predicted** If a publicly owned in-house company is entered in the business register on day S, expect its first own call for tenders within 24 months. Window closes 2023-06-29.  
  **Happened** 2022-10-21, 114 days later: PPE-Köökki Oy, PPE-Köökki Oy:n ja PPP-Köökki Oy:n vahinkovakuutuspalveluiden hankinta. [ted:580394-2022](https://ted.europa.eu/en/notice/-/detail/580394-2022)
- **Saw** 2022-10-14: PPE-Köökki, In-house company PPE-Köökki entered in the business register (business ID 3319133-3); owned by 11 contracting authorities in the State Treasury in-house contract register (3319133-3). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3319133-3)  
  **Predicted** If a publicly owned in-house company is entered in the business register on day S, expect its first own call for tenders within 24 months. Window closes 2023-10-14.  
  **Happened** 2022-10-21, 7 days later: PPE-Köökki Oy, PPE-Köökki Oy:n ja PPP-Köökki Oy:n vahinkovakuutuspalveluiden hankinta. [ted:580394-2022](https://ted.europa.eu/en/notice/-/detail/580394-2022)
- **Saw** 2022-11-30: Kokkaamo Ateriapalvelut Oy, In-house company Kokkaamo Ateriapalvelut Oy entered in the business register (business ID 3329087-6); owned by 2 contracting authorities in the State Treasury in-house contract register (3329087-6). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3329087-6)  
  **Predicted** If a publicly owned in-house company is entered in the business register on day S, expect its first own call for tenders within 24 months. Window closes 2023-11-30.  
  **Happened** 2023-07-26, 238 days later: Etelä-Pohjanmaan hyvinvointialue, Perunoiden hankinta kaudelle 1.10.2023-30.11.2024. [ted:454051-2023](https://ted.europa.eu/en/notice/-/detail/454051-2023)
- **Saw** 2023-02-09: Keräämö Oy, In-house company Keräämö Oy entered in the business register (business ID 3344353-7); owned by 6 contracting authorities in the State Treasury in-house contract register (3344353-7). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3344353-7)  
  **Predicted** If a publicly owned in-house company is entered in the business register on day S, expect its first own call for tenders within 24 months. Window closes 2024-02-09.  
  **Happened** 2023-07-05, 146 days later: Keräämö Oy, Biojätteiden käsittely ja hyödyntäminen. [ted:403674-2023](https://ted.europa.eu/en/notice/-/detail/403674-2023)
- **Saw** 2023-11-29: Tervia Logistiikka Oy, In-house company Tervia Logistiikka Oy entered in the business register (business ID 3409128-9); owned by 2 contracting authorities in the State Treasury in-house contract register (3409128-9). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3409128-9)  
  **Predicted** If a publicly owned in-house company is entered in the business register on day S, expect its first own call for tenders within 24 months. Window closes 2024-11-28.  
  **Happened** 2024-07-10, 224 days later: Tervia Logistiikka Oy, Tervia Logistiikka Oy - henkilökuljetusten tilaus- ja välitysjärjestelmän hankinnan markkinakartoitus. [ted:411333-2024](https://ted.europa.eu/en/notice/-/detail/411333-2024)

Signals with no tender (false alarms): 2022-09-21 Meri-Lapin kuntapalvelut Oy (3313879-4); 2022-11-10 Hyvinvointialueyhtiö Hyvil Oy (3324881-1); 2022-11-15 Jämsän Ateria- ja Puhtauspalvelut Oy (3325511-4).
Tenders with no signal (misses): [ted:800199-2026](https://ted.europa.eu/en/notice/-/detail/800199-2026) 2026-11-18; [ted:800065-2026](https://ted.europa.eu/en/notice/-/detail/800065-2026) 2026-11-17; [ted:728230-2026](https://ted.europa.eu/en/notice/-/detail/728230-2026) 2026-10-21.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
