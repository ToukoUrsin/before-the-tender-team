# PARTIAL: Norway: KOFA finds a breach in the evaluation or a rejection (control class)

**Idea.** Control: the board found a breach in how tenders were scored or rejected; the buyer can re-evaluate.
**Rule.** If KOFA finds a breach in the evaluation or in the rejection of a tender, a new call from the same buyer for the same object 14 to 365 days later is not required (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** KOFA (Norwegian complaints board for public procurement) decided cases

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.20 (95% interval 0.75 to 1.93) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 121 in the file, 94 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 27 of 94 (95% interval 21% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 29%; n=94) |
| Baseline 2: matched organisations without the signal | 3.2% (187 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.20 (95% interval 0.75 to 1.93) |
| Lift over matched organisations | 7.86 (95% interval 2.68 to 23.03) |
| Lead time (signal to tender) | median 81.0 days; middle half 48.5 to 135.5; 85% at least 30 days ahead (n=27) |
| Real tenders in scope | 38249; caught 113 (0.3%); missed 38136 |
| Of those in Viran's dataset | 474 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 108 | 19% (21) | 0.1% (54 of 38249) | 1.30 |
| balanced | 365 | 94 | 29% (27) | 0.3% (113 of 38249) | 1.20 |
| wide | 540 | 85 | 33% (28) | 0.4% (162 of 38249) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 94 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 21% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 0.75 to 1.93) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.86 (95% interval 2.68 to 23.03) over a baseline of 3.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 81.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-09: before 29% (19 of 66), after 29% (8 of 28)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-09: before 29% (19 of 66), after 29% (8 of 28). Holds.

## Organisations
- 95 organisations in the signals, 93 found as buyers in the corpus (40 exact name, 4 by name inside name, 1 by key words, 48 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-23: Kvæfjord kommune, breach found in the evaluation or rejection: anskaffelse av totalentreprisekontrakt om «byggeprosjekt Borkenes skole» (KOFA:2021/348). [source](https://www.klagenemndssekretariatet.no/sak/2021-348)  
  **Predicted** If KOFA finds a breach in the evaluation or in the rejection of a tender, a new call from the same buyer for the same object 14 to 365 days later is not required (control). Window closes 2022-06-23.  
  **Happened** 2022-02-01, 223 days later: Kvæfjord kommune, Borkenes skole - anskaffelse inventar og utstyr. [doffin:2022-337444](https://www.doffin.no/notices/2022-337444)
- **Saw** 2021-11-19: Bergen kommune, breach found in the evaluation or rejection: etablering av et flerbruksanlegg ved Nesttun Idrettsplass (KOFA:2021/1937). [source](https://www.klagenemndssekretariatet.no/sak/2021-1937)  
  **Predicted** If KOFA finds a breach in the evaluation or in the rejection of a tender, a new call from the same buyer for the same object 14 to 365 days later is not required (control). Window closes 2022-11-19.  
  **Happened** 2022-02-08, 81 days later: Bergen kommune - Etat for idrett, EFI - NOR 001-2022 Nesttun Idrettspark (ny konkurranse). [doffin:2022-329123](https://www.doffin.no/notices/2022-329123)
- **Saw** 2023-02-15: Suldal kommune, breach found in the evaluation or rejection: anskaffelse av ny feiebil (KOFA:2022/1670). [source](https://www.klagenemndssekretariatet.no/sak/2022-1670)  
  **Predicted** If KOFA finds a breach in the evaluation or in the rejection of a tender, a new call from the same buyer for the same object 14 to 365 days later is not required (control). Window closes 2024-02-15.  
  **Happened** 2023-03-07, 20 days later: Suldal Kommune, Feiebil. [doffin:2023-620026](https://www.doffin.no/notices/2023-620026)
- **Saw** 2024-11-27: Øygarden kommune, breach found in the evaluation or rejection: anskaffelse av rammeavtaler om håndverker- og entreprenørtjenester til drift og vedlikehold av kommunens bygg og veier (KOFA:2024/1470). [source](https://www.klagenemndssekretariatet.no/sak/2024-1470)  
  **Predicted** If KOFA finds a breach in the evaluation or in the rejection of a tender, a new call from the same buyer for the same object 14 to 365 days later is not required (control). Window closes 2025-11-27.  
  **Happened** 2025-01-14, 48 days later: Øygarden kommune, Rammeavtale entreprenørtenester. [doffin:2025-100446](https://www.doffin.no/notices/2025-100446)
- **Saw** 2025-03-04: Os kommune, breach found in the evaluation or rejection: anskaffelse av totalentreprise for ombygging av Os skole (KOFA:2024/2030). [source](https://www.klagenemndssekretariatet.no/sak/2024-2030)  
  **Predicted** If KOFA finds a breach in the evaluation or in the rejection of a tender, a new call from the same buyer for the same object 14 to 365 days later is not required (control). Window closes 2026-03-04.  
  **Happened** 2025-07-02, 120 days later: Os kommune, OS-25-03 Os skole 2.0 - prekvalifisering. [doffin:2025-110437](https://www.doffin.no/notices/2025-110437)

Signals with no tender (false alarms): 2021-01-04 Norsk Institutt for Bioøkonomi (KOFA:2020/416); 2022-06-22 Norges Bank (KOFA:2022/631); 2024-05-24 Oslo Kommune (KOFA:2023/975).
Tenders with no signal (misses): [doffin:2026-118461](https://www.doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118464](https://www.doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118468](https://www.doffin.no/notices/2026-118468) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4frt-no-doffin.jsonl (62984 tenders). Thresholds: lab/bench.py, top of file.
