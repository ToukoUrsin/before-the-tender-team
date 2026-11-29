# DEAD: Norway: KOFA finds no breach (control class)

**Idea.** Control: no breach, the award stands.
**Rule.** If KOFA finds no breach, a new call from the same buyer for the same object 14 to 365 days later is not expected (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** KOFA (Norwegian complaints board for public procurement) decided cases

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.94, interval 0.65 to 1.36, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 230 in the file, 178 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 41 of 178 (95% interval 17% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 23%; n=178) |
| Baseline 2: matched organisations without the signal | 2.5% (260 control organisations) |
| Same organisations, same length of time just before the signal | 64% |
| Lift over random days | 0.94 (95% interval 0.65 to 1.36) |
| Lift over matched organisations | 8.47 (95% interval 3.40 to 21.10) |
| Lead time (signal to tender) | median 108.0 days; middle half 37.0 to 224.0; 80% at least 30 days ahead (n=41) |
| Real tenders in scope | 52525; caught 136 (0.3%); missed 52389 |
| Of those in Viran's dataset | 655 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 203 | 15% (30) | 0.1% (74 of 52525) | 0.88 |
| balanced | 365 | 178 | 23% (41) | 0.3% (136 of 52525) | 0.94 |
| wide | 540 | 159 | 25% (39) | 0.3% (177 of 52525) | 0.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 178 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 17% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.94 (95% interval 0.65 to 1.36) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.47 (95% interval 3.40 to 21.10) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 108.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-27: before 24% (30 of 124), after 20% (11 of 54)

## Leakage
- Signals with any linked tender: 57. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 24% (30 of 124), after 20% (11 of 54). Does not hold.

## Organisations
- 158 organisations in the signals, 150 found as buyers in the corpus (47 exact name, 9 by name inside name, 1 by key words, 93 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-17: Karmøy kommune, no breach found: inngåelse av en rammeavtale om transport og sluttbehandling av avfallsfraksjonen «Blandet metall» (KOFA:2021/1032). [source](https://www.klagenemndssekretariatet.no/sak/2021-1032)  
  **Predicted** If KOFA finds no breach, a new call from the same buyer for the same object 14 to 365 days later is not expected (control). Window closes 2022-08-17.  
  **Happened** 2022-03-29, 224 days later: Karmøy Kommune, Bioposer og sekker for plastemballasje og restavfall. [doffin:2022-326401](https://www.doffin.no/notices/2022-326401)
- **Saw** 2024-03-19: Innherred Anskaffelser KO, no breach found: parallelle rammeavtaler for vikartjenester innen helse og omsorg (KOFA:2024/39). [source](https://www.klagenemndssekretariatet.no/sak/2024-39)  
  **Predicted** If KOFA finds no breach, a new call from the same buyer for the same object 14 to 365 days later is not expected (control). Window closes 2025-03-19.  
  **Happened** 2024-04-25, 37 days later: Innherred Anskaffelser, Vikartjenester leger - parallelle rammeavtaler. [doffin:2024-106034](https://www.doffin.no/notices/2024-106034)
- **Saw** 2025-01-08: Bærum kommune, no breach found: anskaffelse av brøyting og strøing av kommunale veier, gang- og sykkelveier, stier og trapper (KOFA:2024/973). [source](https://www.klagenemndssekretariatet.no/sak/2024-973)  
  **Predicted** If KOFA finds no breach, a new call from the same buyer for the same object 14 to 365 days later is not expected (control). Window closes 2026-01-08.  
  **Happened** 2025-12-12, 338 days later: Bærum kommune, Kantklipping og kvisting langs kommunal vei i Bærum kommune. [doffin:2025-119900](https://www.doffin.no/notices/2025-119900)
- **Saw** 2025-05-20: Forsvarsbygg, no breach found: en totalentreprisekontrakt for etablering av kontorbygg med tilhørende haller (KOFA:2025/0058). [source](https://www.klagenemndssekretariatet.no/sak/2025-0058)  
  **Predicted** If KOFA finds no breach, a new call from the same buyer for the same object 14 to 365 days later is not expected (control). Window closes 2026-05-20.  
  **Happened** 2025-09-05, 108 days later: Forsvarsbygg, Konkurranse - 900928 - Totalrehabilitering av kontorbygg Ørland. [doffin:2025-112767](https://www.doffin.no/notices/2025-112767)
- **Saw** 2025-06-10: Os kommune, no breach found: anskaffelse av totalentreprise for ombygging av Os skole (KOFA:2025/0641). [source](https://www.klagenemndssekretariatet.no/sak/2025-0641)  
  **Predicted** If KOFA finds no breach, a new call from the same buyer for the same object 14 to 365 days later is not expected (control). Window closes 2026-06-10.  
  **Happened** 2025-07-02, 22 days later: Os kommune, OS-25-03 Os skole 2.0 - prekvalifisering. [doffin:2025-110437](https://www.doffin.no/notices/2025-110437)

Signals with no tender (false alarms): 2021-01-27 Vestland fylkeskommune (KOFA:2020/146); 2023-01-24 Boligbygg Oslo KF (KOFA:2022/1657); 2024-11-06 Åseral kommune (KOFA:2024/1469).
Tenders with no signal (misses): [doffin:2026-118461](https://www.doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://www.doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://www.doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4frt-no-doffin.jsonl (62984 tenders). Thresholds: lab/bench.py, top of file.
