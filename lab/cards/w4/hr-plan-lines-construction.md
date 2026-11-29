# PROVEN: Croatia: plan lines for construction works (CPV 45)

**Idea.** A works line in the plan announces the works tender.
**Rule.** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 45, expect that buyer's tender on EOJN RH linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** EOJN RH procurement plans (plan nabave), every published version

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 755 in the file, 627 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 276 of 627 (95% interval 40% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 68% (organisation level; after the signal: 84%; n=575) |
| Baseline 2: matched organisations without the signal | 62% (173 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.23 (95% interval 1.15 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.36 (95% interval 1.27 to 1.46) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 324 codes ever seen in a notice |
| Lead time (signal to tender) | median 52.0 days; middle half 14.0 to 140.2; 60% at least 30 days ahead (n=276) |
| Real tenders in scope | 1433; caught 343 (24%); missed 1090 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 737 | 35% (260) | 20% (283 of 1433) | 1.27 |
| balanced | 365 | 627 | 44% (276) | 24% (343 of 1433) | 1.23 |
| wide | 540 | 570 | 42% (239) | 24% (343 of 1433) | 1.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 627 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 40% to 48% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 323 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.23 (95% interval 1.15 to 1.32) over a baseline of 68%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-20: before 42% (189 of 450), after 49% (87 of 177)

## Leakage
- Signals with any linked tender: 323. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (3.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 324; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2025-01-20: before 42% (189 of 450), after 49% (87 of 177). Holds.

## Organisations
- 163 organisations in the signals, 158 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 82 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-20: KOMUNALAC d.o.o., Rekonstrukcija transportnog cjevovoda VS Umac-VS Švica (evid. broj 7; Otvoreni postupak; planned 1. kvartal 2024) (HRPLAN-112586). [source](https://eojn.hr/plan-eo/3226)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 45, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-02-19.  
  **Happened** 2024-04-11, 51 days later: KOMUNALAC d.o.o., Rekonstrukcija transportnog cjevovoda VS Umac-VS Švica. [eojn:6533](https://eojn.hr/tender-eo/6533)
- **Saw** 2024-05-06: Županijska uprava za ceste na području Županije Dubrovačko-Neretvanske, Radovi izvanrednog održavanja lokalne ceste L69034 na dionici između naselja Zaklopatica - Lastovo – Stabilizacija trupa ceste izgradnjom potpornog zida (evid. broj 31-24-MV; Otvoreni postupak; planned 2. kvartal 2024) (HRPLAN-130671). [source](https://eojn.hr/plan-eo/1147)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 45, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-05-06.  
  **Happened** 2024-05-15, 9 days later: Županijska uprava za ceste na području Županije Dubrovačko-Neretvanske, Radovi izvanrednog održavanja lokalne ceste L69034 na dionici između naselja Zaklopatica - Lastovo – Stabilizacija trupa ceste izgradnjom potpornog zida. [eojn:10308](https://eojn.hr/tender-eo/10308)
- **Saw** 2025-01-10: OPĆINA MARIJA GORICA, Sanacija klizišta i stabilnosti nasipa na groblju Marija Gorica s izgradnjom grobnih mjesta (evid. broj MV-05/2025; Otvoreni postupak; planned 1. kvartal 2025) (HRPLAN-234552). [source](https://eojn.hr/plan-eo/6756)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 45, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-01-10.  
  **Happened** 2025-05-28, 138 days later: OPĆINA MARIJA GORICA, Sanacija klizišta i stabilnosti nasipa na groblju Marija Gorica s izgradnjom grobnih mjesta. [eojn:47890](https://eojn.hr/tender-eo/47890)
- **Saw** 2025-01-22: OPĆINA KOPRIVNIČKI IVANEC, Izgradnja biciklističko - pješačke staze u naselju Kunovec (evid. broj 4/25 - MV; Otvoreni postupak; planned 1. kvartal 2025) (HRPLAN-270497). [source](https://eojn.hr/plan-eo/7891)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 45, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-02-05, 14 days later: OPĆINA KOPRIVNIČKI IVANEC, Izgradnja biciklističko - pješačke staze u naselju Kunovec. [eojn:36907](https://eojn.hr/tender-eo/36907)
- **Saw** 2025-01-23: DOM ZA STARIJE I NEMOĆNE OSOBE ČAKOVEC, Preuređenje i obnova dijela zgrade - Matice hrvatske 1 (evid. broj 3-25-JN-MV; Otvoreni postupak; planned 2. kvartal 2025) (HRPLAN-272844). [source](https://eojn.hr/plan-eo/5702)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 45, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-09-15, 235 days later: DOM ZA STARIJE I NEMOĆNE OSOBE ČAKOVEC, Preuređenje i obnova dijela zgrade - Matice hrvatske 1. [eojn:58090](https://eojn.hr/tender-eo/58090)

Signals with no tender (false alarms): 2024-01-10 BRODSKO-POSAVSKA ŽUPANIJA (HRPLAN-45171); 2024-12-19 Sveučilište u Zagrebu Agronomski fakultet (HRPLAN-179290); 2025-01-10 OPĆINA SIKIREVCI (HRPLAN-236756).
Tenders with no signal (misses): [eojn:118693](https://eojn.hr/tender-eo/118693) 2026-11-27; [eojn:118762](https://eojn.hr/tender-eo/118762) 2026-11-27; [eojn:119030](https://eojn.hr/tender-eo/119030) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-29 to 2026-11-28; plus lab/corpus_extra/w4pe-hr-eojn-tenders.jsonl (62712 tenders). Thresholds: lab/bench.py, top of file.
