# PARTIAL: Finland: road or rail plan approved (strict name join)

**Idea.** The transport regulator approves the plan; the works tender follows.
**Rule.** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-10-11: before 30% (36 of 119), after 14% (7 of 50))

| | |
|---|---|
| Signals | 316 in the file, 169 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 43 of 169 (95% interval 19% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 25%; n=168) |
| Baseline 2: matched organisations without the signal | 0.1% (5 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 3.30 (95% interval 1.84 to 5.93) |
| Lift over matched organisations | 62.14 (95% interval 5.92 to 652.80) |
| Lead time (signal to tender) | median 114.0 days; middle half 38.5 to 341.0; 77% at least 30 days ahead (n=43) |
| Real tenders in scope | 981; caught 86 (8.8%); missed 895 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 246 | 17% (41) | 6.5% (64 of 981) | 4.62 |
| balanced | 730 | 169 | 25% (43) | 8.8% (86 of 981) | 3.30 |
| wide | 1095 | 124 | 30% (37) | 9.4% (92 of 981) | 3.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 169 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 19% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.30 (95% interval 1.84 to 5.93) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 62.14 (95% interval 5.92 to 652.80) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 114.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-11: before 30% (36 of 119), after 14% (7 of 50)

## Leakage
- Signals with any linked tender: 62. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-11: before 30% (36 of 119), after 14% (7 of 50). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-12-22: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Niskan ja Utajärven liikennepaikat ratasuunnitelma; Utajärvi. [source](https://vayla.fi/-/kuulutus-suunnitelman-hyvaksymispaatoksesta-niskan-ja-utajarven-liikennepaikat-ratasuunnitelma-utajarvi)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2022-12-22.  
  **Happened** 2021-11-10, 323 days later: Väylävirasto, Oulu-Kontiomäki uudet liikennepaikat, DrS-asetinlaiteurakka. [ted:575164-2021](https://ted.europa.eu/en/notice/-/detail/575164-2021)
- **Saw** 2023-04-25: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Maantien 181 parantaminen rakentamalla kiertoliittymä Saustilantie ja Karunantien liittymään, Sauvo, tiesuunnitelma (4WP8). [source](https://vayliensuunnittelu.fi/s/4wp8/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2025-04-24.  
  **Happened** 2023-05-04, 9 days later: Elinkeino-, liikenne- ja ympäristökeskus, Mt181 kiertoliittymä Saustilantien ja Karunantien liittymään, Sauvo, KU. [hilma:127655](https://www.hankintailmoitukset.fi/fi/notice/127655)
- **Saw** 2023-06-01: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Maantie 192 parantaminen rakentamalla jalankulku- ja pyöräilyväylä välille Seikeläntie-Tanilantie,Masku (TKNV). [source](https://vayliensuunnittelu.fi/s/tknv/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2025-05-31.  
  **Happened** 2023-07-07, 36 days later: Elinkeino-, liikenne- ja ympäristökeskus, Maantien 192 parantaminen rakentamalla jalankulku- ja pyöräilyväylä välille Seikeläntie-Tanilantie, Masku. [hilma:132821](https://www.hankintailmoitukset.fi/fi/notice/132821)
- **Saw** 2023-10-04: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Kantatien 82 parantaminen Kalliosalmen sillan kohdalla, tie- ja rakentamissuunnittelu, Kemijärvi (FS69). [source](https://vayliensuunnittelu.fi/s/fs69/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2025-10-03.  
  **Happened** 2024-01-26, 114 days later: Elinkeino-, liikenne- ja ympäristökeskus, LAPELY Kantatien 82 parantaminen Kalliosalmen sillan kohdalla, Kemijärvi; KU. [hilma:141516](https://www.hankintailmoitukset.fi/fi/notice/141516)
- **Saw** 2024-10-16: Väylävirasto, Kuulutus suunnitelman hyväksymispäätöksestä: Valtatien 5 parantaminen välillä Leppävirta - Palokangas, Leppävirta, tiesuunnitelma (P6CZ). [source](https://vayliensuunnittelu.fi/s/p6cz/hyvaksymispaatos)  
  **Predicted** If the approval decision of a road or rail plan of the Finnish Transport Infrastructure Agency or a regional road authority is announced, expect its works tender (CPV 45) naming the same road number and a place name of the plan, or two different place names of the plan, within 730 days. Window closes 2026-10-16.  
  **Happened** 2026-01-13, 454 days later: Väylävirasto, Vt 5 Leppävirta-Palokangas, ST, osallistumishakemusvaihe. [ted:21868-2026](https://ted.europa.eu/en/notice/-/detail/21868-2026)

Signals with no tender (false alarms): 2020-07-29 Väylävirasto; 2022-11-16 Väylävirasto; 2023-10-26 Väylävirasto (JHE6).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [ted:772433-2026](https://ted.europa.eu/en/notice/-/detail/772433-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
