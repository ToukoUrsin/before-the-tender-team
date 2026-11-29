# PARTIAL: Slovakia: EIA report (správa o hodnotení) published for a project of a public buyer, then its works tender for the same named scheme

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the EIA report (správa o hodnotení) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the EIA report (správa o hodnotení) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: enough signals (16 scoreable signals (need 30)); fails: hit rate (19%, 95% interval 6.6% to 43% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.40 (95% interval 0.32 to 6.07) over a baseline of 13%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.39 to 125.45) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-04-02: before 18% (2 of 11), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 27 in the file, 16 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 3 of 16 (95% interval 6.6% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 20%; n=15) |
| Baseline 2: matched organisations without the signal | 0% (47 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 1.40 (95% interval 0.32 to 6.07) |
| Lift over matched organisations | 7.00 (95% interval 0.39 to 125.45) |
| Lead time (signal to tender) | median 237.0 days; middle half 188.0 to 240.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 744; caught 9 (1.2%); missed 735 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 22 | 14% (3) | 1.1% (8 of 744) | 1.92 |
| balanced | 730 | 16 | 19% (3) | 1.2% (9 of 744) | 1.40 |
| wide | 1095 | 8 | 38% (3) | 2.5% (19 of 744) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 16 scoreable signals (need 30)
- FAIL **hit rate**: 19%, 95% interval 6.6% to 43% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 0.32 to 6.07) over a baseline of 13%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.39 to 125.45) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 237.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-02: before 18% (2 of 11), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-02: before 18% (2 of 11), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 13 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-14: PW geoenergy a. s., Využitie geotermálnej energie na výrobu elektrickej energie v stredisku E-GEO-2 Lovča (165114). [source](https://www.enviroportal.sk/eia/detail/vyuzitie-geotermalnej-energie-na-vyrobu-elektrickej-energie-v-stredisk)  
  **Predicted** If a Slovak public buyer has the EIA report (správa o hodnotení) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-03-13.  
  **Happened** 2023-11-06, 237 days later: PW geoenergy a. s., Realizácia prieskumných geotermálnych vrtov GTŽ-1 a GTŽ-2. [ted:673285-2023](https://ted.europa.eu/en/notice/-/detail/673285-2023)
- **Saw** 2024-03-01: Národná diaľničná spoločnosť, a.s., Diaľnica D3 Žilina (Brodno) - Kysucké Nové Mesto (164738). [source](https://www.enviroportal.sk/eia/detail/dialnica-d3-zilina-brodno-kysucke-nove-mesto-)  
  **Predicted** If a Slovak public buyer has the EIA report (správa o hodnotení) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-03-01.  
  **Happened** 2024-10-31, 244 days later: Národná diaľničná spoločnosť, a.s., Diaľnica D3 Kysucké Nové Mesto - Oščadnica. [ted:664804-2024](https://ted.europa.eu/en/notice/-/detail/664804-2024)
- **Saw** 2024-06-14: Národná diaľničná spoločnosť, a.s., Úseky Diaľnice D3 Kysucké Nové Mesto – Oščadnica a Diaľnice D3 Oščadnica – Čadca, Bukov II. profil (164711). [source](https://www.enviroportal.sk/eia/detail/useky-dialnice-d3-kysucke-nove-mesto-oscadnica-dialnice-d3-oscadnica-c)  
  **Predicted** If a Slovak public buyer has the EIA report (správa o hodnotení) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-06-14.  
  **Happened** 2024-10-31, 139 days later: Národná diaľničná spoločnosť, a.s., Diaľnica D3 Kysucké Nové Mesto - Oščadnica. [ted:664804-2024](https://ted.europa.eu/en/notice/-/detail/664804-2024)

Signals with no tender (false alarms): 2021-04-29 DOPABAL s.r.o. (156291); 2022-06-07 Železnice Slovenskej republiky (155573); 2024-04-02 Železnice Slovenskej republiky (163291).
Tenders with no signal (misses): [ted:826362-2026](https://ted.europa.eu/en/notice/-/detail/826362-2026) 2026-11-27; [ted:811279-2026](https://ted.europa.eu/en/notice/-/detail/811279-2026) 2026-11-23; [ted:808714-2026](https://ted.europa.eu/en/notice/-/detail/808714-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
