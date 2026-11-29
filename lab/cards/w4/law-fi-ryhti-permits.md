# PARTIAL: Finland: municipalities must deliver building-permit data to the national Ryhti system (Acts 431/2023, 751/2023)

**Idea.** Every municipality must feed permit and plan data to Ryhti, so each needs a permit, register or GIS system that can: expect its call for such a system after the law took effect.
**Rule.** For every municipality, expect a call for a building-control, municipal-register, GIS or Ryhti-compatible plan-data system within 730 days of 1 Jan 2024.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Act 431/2023 (Finlex) + list of municipalities

**Verdict: PARTIAL.** fails: hit rate (4.5%, 95% interval 2.6% to 7.7% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.51 (95% interval 0.64 to 3.58) over a baseline of 2.9%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.08 (95% interval 0.04 to 0.13) over a baseline of 60%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-01-01: before 4.5% (12 of 268), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 268 in the file, 268 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.5%: 12 of 268 (95% interval 2.6% to 7.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 4.6%; n=263) |
| Baseline 2: matched organisations without the signal | 60% (14 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 1.51 (95% interval 0.64 to 3.58) |
| Lift over matched organisations | 0.08 (95% interval 0.04 to 0.13) |
| Lead time (signal to tender) | median 251.5 days; middle half 120.8 to 613.8; 100% at least 30 days ahead (n=12) |
| Real tenders in scope | 37; caught 17 (46%); missed 20 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait after the law took effect
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 268 | 2.6% (7) | 22% (8 of 37) | 1.26 |
| balanced | 730 | 268 | 4.5% (12) | 46% (17 of 37) | 1.51 |
| wide | 1060 | 268 | 8.2% (22) | 100% (37 of 37) | 1.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 268 scoreable signals (need 30)
- FAIL **hit rate**: 4.5%, 95% interval 2.6% to 7.7% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.51 (95% interval 0.64 to 3.58) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.08 (95% interval 0.04 to 0.13) over a baseline of 60%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 268 of 268 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 251.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-01: before 4.5% (12 of 268), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 268. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 4.5% (12 of 268), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 268 organisations in the signals, 268 found as buyers in the corpus (83 exact name, 0 by name inside name, 0 by key words, 185 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-01: Rovaniemen kaupunki, Municipality Rovaniemi must deliver building-permit and land-use data in machine-readable form to the national Ryhti system (Act 431/2023 in force 1 Jan 2024; machine-readable from 2026, direct delivery to Ryhti from Jan 2029). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/431)  
  **Predicted** For every municipality, expect a call for a building-control, municipal-register, GIS or Ryhti-compatible plan-data system within 730 days of 1 Jan 2024. Window closes 2025-12-31.  
  **Happened** 2024-07-19, 200 days later: Rovaniemen kaupunki, Kuntatietojärjestelmä SaaS-palveluna. [ted:434697-2024](https://ted.europa.eu/en/notice/-/detail/434697-2024)
- **Saw** 2024-01-01: Paimion kaupunki, Municipality Paimio must deliver building-permit and land-use data in machine-readable form to the national Ryhti system (Act 431/2023 in force 1 Jan 2024; machine-readable from 2026, direct delivery to Ryhti from Jan 2029). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/431)  
  **Predicted** For every municipality, expect a call for a building-control, municipal-register, GIS or Ryhti-compatible plan-data system within 730 days of 1 Jan 2024. Window closes 2025-12-31.  
  **Happened** 2024-04-15, 105 days later: Paimion kaupunki, Ohjelmistokehittäjän valinta OSKaTi-kumppanitestaushankkeeseen 2024-2025. [hilma:2024-144976](https://www.hankintailmoitukset.fi/fi/public/procurement/98933/notice/144976/overview)
- **Saw** 2024-01-01: Oulun kaupunki, Municipality Oulu must deliver building-permit and land-use data in machine-readable form to the national Ryhti system (Act 431/2023 in force 1 Jan 2024; machine-readable from 2026, direct delivery to Ryhti from Jan 2029). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/431)  
  **Predicted** For every municipality, expect a call for a building-control, municipal-register, GIS or Ryhti-compatible plan-data system within 730 days of 1 Jan 2024. Window closes 2025-12-31.  
  **Happened** 2025-09-04, 612 days later: Oulun kaupunki, Yleiskaavoituksen kaavatuotannon työkalu. [hilma:2025-029348](https://www.hankintailmoitukset.fi/fi/public/procedure/19541/enotice/29348/)
- **Saw** 2024-01-01: Järvenpään kaupunki, Municipality Järvenpää must deliver building-permit and land-use data in machine-readable form to the national Ryhti system (Act 431/2023 in force 1 Jan 2024; machine-readable from 2026, direct delivery to Ryhti from Jan 2029). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/431)  
  **Predicted** For every municipality, expect a call for a building-control, municipal-register, GIS or Ryhti-compatible plan-data system within 730 days of 1 Jan 2024. Window closes 2025-12-31.  
  **Happened** 2024-02-12, 42 days later: Järvenpään kaupunki, Ilmakuvaus, laserkeilaus ja viistokuvaus / Aerial photography, laser scanning and oblique photography. [hilma:2024-142206](https://www.hankintailmoitukset.fi/fi/public/procurement/96780/notice/142206/overview)
- **Saw** 2024-01-01: Lapuan kaupunki, Municipality Lapua must deliver building-permit and land-use data in machine-readable form to the national Ryhti system (Act 431/2023 in force 1 Jan 2024; machine-readable from 2026, direct delivery to Ryhti from Jan 2029). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/431)  
  **Predicted** For every municipality, expect a call for a building-control, municipal-register, GIS or Ryhti-compatible plan-data system within 730 days of 1 Jan 2024. Window closes 2025-12-31.  
  **Happened** 2025-09-11, 619 days later: Lapuan kaupunki, Paikkatieto- ja kuntarekisterikilpailutus. [hilma:2025-159693](https://www.hankintailmoitukset.fi/fi/public/procurement/110527/notice/159693/overview)

Signals with no tender (false alarms): 2024-01-01 Akaan kaupunki; 2024-01-01 Kristiinankaupungin kaupunki; 2024-01-01 Pyhärannan kunta.
Tenders with no signal (misses): [ted:790448-2026](https://ted.europa.eu/en/notice/-/detail/790448-2026) 2026-11-13; [ted:786570-2026](https://ted.europa.eu/en/notice/-/detail/786570-2026) 2026-11-12; [hilma:2026-060844](https://www.hankintailmoitukset.fi/fi/public/procedure/39471/enotice/60844/) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4-law-deadlines-fi-hilma-calls-2021-firstpub.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
