# PARTIAL: Norway: KOFA rejects a direct-award complaint (control class)

**Idea.** Control: the complaint about a direct award did not succeed.
**Rule.** If KOFA rejects a complaint about an illegal direct award or finds no breach, a call from that buyer for the same object 14 to 365 days later is not expected (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** KOFA (Norwegian complaints board for public procurement) decided cases

**Verdict: PARTIAL.** fails: hit rate (6.6%, 95% interval 2.6% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 5.47 (95% interval 0.54 to 55.93) over a baseline of 0.5%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 9.00 (95% interval 0.49 to 163.65) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 82 in the file, 61 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.6%: 4 of 61 (95% interval 2.6% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 6.6%; n=61) |
| Baseline 2: matched organisations without the signal | 0% (210 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 5.47 (95% interval 0.54 to 55.93) |
| Lift over matched organisations | 9.00 (95% interval 0.49 to 163.65) |
| Lead time (signal to tender) | median 351.5 days; middle half 325.5 to 355.5; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 12413; caught 4 (0.0%); missed 12409 |
| Of those in Viran's dataset | 304 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 72 | 0% (0) | 0% (0 of 12413) | 0.52 |
| balanced | 365 | 61 | 6.6% (4) | 0.0% (4 of 12413) | 5.47 |
| wide | 540 | 52 | 5.8% (3) | 0.0% (5 of 12413) | 2.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 61 scoreable signals (need 30)
- FAIL **hit rate**: 6.6%, 95% interval 2.6% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.47 (95% interval 0.54 to 55.93) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 9.00 (95% interval 0.49 to 163.65) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 351.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-14: before 4.5% (2 of 44), after 12% (2 of 17)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-14: before 4.5% (2 of 44), after 12% (2 of 17). Holds.

## Organisations
- 72 organisations in the signals, 67 found as buyers in the corpus (19 exact name, 2 by name inside name, 0 by key words, 46 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-17: Oslo kommune Bymiljøetaten, no illegal direct award found: badeartikler for videresalg uten å gjennomføre en konkurranse (KOFA:2021/889). [source](https://www.klagenemndssekretariatet.no/sak/2021-889)  
  **Predicted** If KOFA rejects a complaint about an illegal direct award or finds no breach, a call from that buyer for the same object 14 to 365 days later is not expected (control). Window closes 2023-01-17.  
  **Happened** 2022-09-26, 252 days later: Oslo kommune v/ Bymiljøetaten, 70-BYM-2022 - Rammeavtale for instrumenter til måling av luftkvalitet i Oslo. [v:doffin:NO:2022-911369](https://doffin.no/en/Notice/Details/2022-911369) (in Viran's dataset)
- **Saw** 2022-12-13: Hitra kommune, no illegal direct award found: boring, sprenging og planering av et område ved Hitra Kysthavn (KOFA:2022/1040). [source](https://www.klagenemndssekretariatet.no/sak/2022-1040)  
  **Predicted** If KOFA rejects a complaint about an illegal direct award or finds no breach, a call from that buyer for the same object 14 to 365 days later is not expected (control). Window closes 2023-12-13.  
  **Happened** 2023-12-01, 353 days later: Hitra Kommune, Prequalification - Expansion of Hitra Kysthavn (Jøsnøya, site N5). [ted:731803-2023](https://ted.europa.eu/en/notice/-/detail/731803-2023)
- **Saw** 2025-01-06: Finnmark fylkeskommune, direct-award complaint rejected or withdrawn: drift- og vedlikehold av veinettet i Porsanger-Nordkyn (KOFA:2024/848). [source](https://www.klagenemndssekretariatet.no/sak/2024-848)  
  **Predicted** If KOFA rejects a complaint about an illegal direct award or finds no breach, a call from that buyer for the same object 14 to 365 days later is not expected (control). Window closes 2026-01-06.  
  **Happened** 2025-12-22, 350 days later: FINNMARK FYLKESKOMMUNE, DK5610 Porsanger-Nordkyn 2026-2031. [ted:855012-2025](https://ted.europa.eu/en/notice/-/detail/855012-2025)
- **Saw** 2025-09-19: Sykehusinnkjøp HF, no illegal direct award found: en Da Vinci X operasjonsrobot til Helse Stavanger HF på bakgrunn av eneleverandørunntaket (KOFA:2025/0872). [source](https://www.klagenemndssekretariatet.no/sak/2025-0872)  
  **Predicted** If KOFA rejects a complaint about an illegal direct award or finds no breach, a call from that buyer for the same object 14 to 365 days later is not expected (control). Window closes 2026-09-19.  
  **Happened** 2026-09-17, 363 days later: SYKEHUSINNKJØP HF, Droplet Digital PCR til Sykehuset Østfold. [v:doffin:NO:2026-114623](https://doffin.no/en/Notice/Details/2026-114623) (in Viran's dataset)

Signals with no tender (false alarms): 2022-07-08 Kripos (KOFA:2020/408); 2022-03-28 Oslo kommune v/Helseetaten (KOFA:2021/385); 2025-01-27 Nord-Fron kommune (KOFA:2024/1784).
Tenders with no signal (misses): [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27; [ted:824776-2026](https://ted.europa.eu/en/notice/-/detail/824776-2026) 2026-11-27; [ted:824986-2026](https://ted.europa.eu/en/notice/-/detail/824986-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
