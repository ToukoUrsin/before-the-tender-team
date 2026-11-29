# PARTIAL: Finland: start of planning of a road or rail project announced

**Idea.** The start-of-planning notice is the earliest dated record of a road or rail project.
**Rule.** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its works tender (CPV 45) naming the same road number and place within 1095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Väylävirasto: all public notices on road and rail plans since 1 Feb 2020 (Kuulutukset ja ilmoitukset)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.73 (95% interval 0.82 to 3.66) over a baseline of 9.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 362 in the file, 175 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 38 of 175 (95% interval 16% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 17%; n=95) |
| Baseline 2: matched organisations without the signal | 0.3% (5 control organisations) |
| Same organisations, same length of time just before the signal | 9.2% |
| Lift over random days | 1.73 (95% interval 0.82 to 3.66) |
| Lift over matched organisations | 35.00 (95% interval 5.32 to 230.23) |
| Lead time (signal to tender) | median 418.5 days; middle half 200.8 to 821.8; 97% at least 30 days ahead (n=38) |
| Real tenders in scope | 1034; caught 83 (8.0%); missed 951 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 234 | 13% (30) | 7.1% (73 of 1034) | 1.63 |
| balanced | 1095 | 175 | 22% (38) | 8.0% (83 of 1034) | 1.73 |
| wide | 1460 | 107 | 30% (32) | 8.6% (89 of 1034) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 175 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 16% to 28% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.73 (95% interval 0.82 to 3.66) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 35.00 (95% interval 5.32 to 230.23) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 418.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-27: before 24% (29 of 123), after 17% (9 of 52)

## Leakage
- Signals with any linked tender: 58. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-27: before 24% (29 of 123), after 17% (9 of 52). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-09: Väylävirasto, Kuulutus suunnittelun aloittamisesta : Lielahti-Lakiala kaksoisraide yleissuunnitelma. [source](https://vayla.fi/-/kuulutus-suunnittelun-aloittamisesta-lielahti-lakiala-kaksoisraide-yleissuunnitelma)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its works tender (CPV 45) naming the same road number and place within 1095 days. Window closes 2024-09-08.  
  **Happened** 2021-11-10, 62 days later: Väylävirasto, TASE Purku-urakka. [ted:575172-2021](https://ted.europa.eu/en/notice/-/detail/575172-2021)
- **Saw** 2021-10-06: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Nuojuan raakapuun kuormauspaikka, ratasuunnitelma, Vaala. [source](https://vayla.fi/-/kuulutus-suunnittelun-aloittamisesta-nuojuan-raakapuun-kuormauspaikka-ratasuunnitelma-vaala)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its works tender (CPV 45) naming the same road number and place within 1095 days. Window closes 2024-10-05.  
  **Happened** 2022-11-04, 394 days later: Väylävirasto, Nuojuan raakapuukuormauspaikan rakentaminen, ST. [ted:612481-2022](https://ted.europa.eu/en/notice/-/detail/612481-2022)
- **Saw** 2021-10-06: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Tasoristeysturvallisuuden parantaminen välillä Miettunen-Seipiö, ratasuunnitelma, Ii. [source](https://vayla.fi/-/kuulutus-suunnittelun-aloittamisesta-tasoristeysturvallisuuden-parantaminen-valilla-miettunen-seipio-ratasuunnitelma-ii-1)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its works tender (CPV 45) naming the same road number and place within 1095 days. Window closes 2024-10-05.  
  **Happened** 2024-01-05, 821 days later: Väylävirasto, Kontiomäki-Pesiökylä -radan parantaminen, Tasoristeys- ja tiejärjestelyt -urakka, ST. [ted:7717-2024](https://ted.europa.eu/en/notice/-/detail/7717-2024)
- **Saw** 2023-07-05: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Tasoristeysturvallisuuden parantaminen välillä Penttilä-Aaltokangas, ratasuunnitelma; Oulu ja Ii (RYXQ). [source](https://vayliensuunnittelu.fi/s/ryxq/aloituskuulutus)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its works tender (CPV 45) naming the same road number and place within 1095 days. Window closes 2026-07-04.  
  **Happened** 2024-01-05, 184 days later: Väylävirasto, Kontiomäki-Pesiökylä -radan parantaminen, Tasoristeys- ja tiejärjestelyt -urakka, ST. [ted:7717-2024](https://ted.europa.eu/en/notice/-/detail/7717-2024)
- **Saw** 2023-07-05: Väylävirasto, Kuulutus suunnittelun aloittamisesta: Kellon liikennepaikka, ratasuunnitelma; Oulu (SCB3). [source](https://vayliensuunnittelu.fi/s/scb3/aloituskuulutus)  
  **Predicted** If the Finnish Transport Infrastructure Agency or a regional road authority announces the start of planning of a road or rail project, expect its works tender (CPV 45) naming the same road number and place within 1095 days. Window closes 2026-07-04.  
  **Happened** 2025-11-06, 855 days later: Väylävirasto, OULA Kellon liikennepaikan rakentaminen, osallistumispyyntö. [hilma:33440](https://www.hankintailmoitukset.fi/fi/notice/33440)

Signals with no tender (false alarms): 2020-04-17 Väylävirasto; 2021-11-22 Väylävirasto; 2023-04-25 Väylävirasto (78FQ).
Tenders with no signal (misses): [ted:810530-2026](https://ted.europa.eu/en/notice/-/detail/810530-2026) 2026-11-20; [ted:790196-2026](https://ted.europa.eu/en/notice/-/detail/790196-2026) 2026-11-13; [ted:772433-2026](https://ted.europa.eu/en/notice/-/detail/772433-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-04 to 2026-11-23; plus lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl (3774 tenders). Thresholds: lab/bench.py, top of file.
