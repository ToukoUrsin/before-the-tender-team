# PARTIAL: Norway: KOFA finds or fines an illegal direct award

**Idea.** A buyer bought without a call, the board says that was unlawful: the need is real and must now be put out to tender.
**Rule.** If KOFA fines a Norwegian buyer for an illegal direct award or finds one, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days after the decision.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** KOFA (Norwegian complaints board for public procurement) decided cases

**Verdict: PARTIAL.** fails: hit rate (16%, 95% interval 8.3% to 29% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.54 (95% interval 0.57 to 4.19) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.15 (95% interval 0.85 to 11.70) over a baseline of 4.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 68 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 8 of 50 (95% interval 8.3% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 16%; n=50) |
| Baseline 2: matched organisations without the signal | 4.4% (180 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.54 (95% interval 0.57 to 4.19) |
| Lift over matched organisations | 3.15 (95% interval 0.85 to 11.70) |
| Lead time (signal to tender) | median 109.0 days; middle half 65.2 to 202.5; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 22318; caught 16 (0.1%); missed 22302 |
| Of those in Viran's dataset | 270 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 54 | 11% (6) | 0.0% (9 of 22318) | 1.44 |
| balanced | 365 | 50 | 16% (8) | 0.1% (16 of 22318) | 1.54 |
| wide | 540 | 50 | 18% (9) | 0.1% (20 of 22318) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- FAIL **hit rate**: 16%, 95% interval 8.3% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.54 (95% interval 0.57 to 4.19) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.15 (95% interval 0.85 to 11.70) over a baseline of 4.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-02: before 14% (5 of 35), after 20% (3 of 15)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-02: before 14% (5 of 35), after 20% (3 of 15). Holds.

## Organisations
- 62 organisations in the signals, 54 found as buyers in the corpus (18 exact name, 2 by name inside name, 0 by key words, 34 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-16: Sykehusinnkjøp HF, illegal direct award found: anskaffelse av taxitjenester for ikke-akutt pasienttransport til Helse Fonna HF (KOFA:2021/351). [source](https://www.klagenemndssekretariatet.no/sak/2021-351)  
  **Predicted** If KOFA fines a Norwegian buyer for an illegal direct award or finds one, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days after the decision. Window closes 2022-04-16.  
  **Happened** 2022-02-10, 300 days later: SYKEHUSINNKJØP HF, Ikke-akutt pasienttransport for Helse Førde - Delområder Skei og Hyllestad. [doffin:2022-345514](https://www.doffin.no/notices/2022-345514)
- **Saw** 2022-04-29: Universitetet i Oslo, illegal direct award found: inngåelse av rammeavtale om kjøp av renholdsrekvisita (KOFA:2022/322). [source](https://www.klagenemndssekretariatet.no/sak/2022-322)  
  **Predicted** If KOFA fines a Norwegian buyer for an illegal direct award or finds one, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days after the decision. Window closes 2023-04-29.  
  **Happened** 2022-08-16, 109 days later: Universitetet i Oslo, Rammeavtale Renholdsrekvisita 2022. [doffin:2022-350583](https://www.doffin.no/notices/2022-350583)
- **Saw** 2022-12-13: Storfjord kommune, fine for an illegal direct award: vintervedlikeholdtjenester (KOFA:2021/1604). [source](https://www.klagenemndssekretariatet.no/sak/2021-1604)  
  **Predicted** If KOFA fines a Norwegian buyer for an illegal direct award or finds one, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days after the decision. Window closes 2023-12-13.  
  **Happened** 2023-01-25, 43 days later: Storfjord Kommune, Vintervedlikehold - mars-april 2023. [doffin:2023-635858](https://www.doffin.no/notices/2023-635858)
- **Saw** 2024-11-28: Bane NOR SF, illegal direct award found: signalfaglige arbeider under en parallell rammeavtale for jernbanetekniske entrepriser (KOFA:2024/851). [source](https://www.klagenemndssekretariatet.no/sak/2024-851)  
  **Predicted** If KOFA fines a Norwegian buyer for an illegal direct award or finds one, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days after the decision. Window closes 2025-11-28.  
  **Happened** 2025-05-17, 170 days later: Bane NOR SF, UDK31 - Riving og tilgjengeliggjøring gamle spor Drammen. [doffin:2025-107729](https://www.doffin.no/notices/2025-107729)
- **Saw** 2024-12-20: Statens vegvesen, fine for an illegal direct award: levering av beredskaps- og krisestøttesystem (KOFA:2024/796). [source](https://www.klagenemndssekretariatet.no/sak/2024-796)  
  **Predicted** If KOFA fines a Norwegian buyer for an illegal direct award or finds one, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days after the decision. Window closes 2025-12-20.  
  **Happened** 2025-02-12, 54 days later: Statens vegvesen, Kjøp av fanggjerder. [doffin:2025-102023](https://www.doffin.no/notices/2025-102023)

Signals with no tender (false alarms): 2021-01-27 Sauda kommune (KOFA:2020/1); 2022-12-21 Sykehuset i Vestfold HF (KOFA:2021/1432); 2023-02-09 Fauske kommune (KOFA:2022/291).
Tenders with no signal (misses): [doffin:2026-118467](https://www.doffin.no/notices/2026-118467) 2026-11-28; [doffin:2026-118468](https://www.doffin.no/notices/2026-118468) 2026-11-28; [doffin:2026-118469](https://www.doffin.no/notices/2026-118469) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4frt-no-doffin.jsonl (62984 tenders). Thresholds: lab/bench.py, top of file.
