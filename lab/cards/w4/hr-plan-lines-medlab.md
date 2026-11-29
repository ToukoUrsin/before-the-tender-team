# PROVEN: Croatia: plan lines for medical and laboratory supplies (CPV 33, 38)

**Idea.** A medical or lab line in the plan announces the tender.
**Rule.** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 33/38, expect that buyer's tender on EOJN RH linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** EOJN RH procurement plans (plan nabave), every published version

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 366 in the file, 244 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 129 of 244 (95% interval 47% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 73% (organisation level; after the signal: 90%; n=215) |
| Baseline 2: matched organisations without the signal | 73% (87 control organisations) |
| Same organisations, same length of time just before the signal | 79% |
| Lift over random days | 1.23 (95% interval 1.12 to 1.35) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.24 (95% interval 1.14 to 1.35) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 173 codes ever seen in a notice |
| Lead time (signal to tender) | median 70.0 days; middle half 18.0 to 170.0; 69% at least 30 days ahead (n=129) |
| Real tenders in scope | 1065; caught 186 (17%); missed 879 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 356 | 36% (129) | 13% (138 of 1065) | 1.20 |
| balanced | 365 | 244 | 53% (129) | 17% (186 of 1065) | 1.23 |
| wide | 540 | 208 | 53% (110) | 18% (187 of 1065) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 244 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 47% to 59% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 172 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.23 (95% interval 1.12 to 1.35) over a baseline of 73%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-24: before 51% (88 of 172), after 57% (41 of 72)

## Leakage
- Signals with any linked tender: 172. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 173; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2025-01-24: before 51% (88 of 172), after 57% (41 of 72). Holds.

## Organisations
- 38 organisations in the signals, 37 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 28 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-28: OPĆA BOLNICA VIROVITICA, Respirator transportni za potrebe Odjela za kardiologiju i intenzivnu koronarnu skrb - 1 komad, Odjela anestezije, reanimatologije i intenzivne medicine - 1 komad (evid. broj 41/24.; Otvoreni postupak; planned 2. kvartal 2024) (HRPLAN-20337). [source](https://eojn.hr/plan-eo/65)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 33/38, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2024-12-27.  
  **Happened** 2024-09-23, 270 days later: OPĆA BOLNICA VIROVITICA, Respirator transportni za potrebe Odjela za kardiologiju i intenzivnu koronarnu skrb - 1 komad, Odjela anestezije, reanimatologije i intenzivne medicine - 1 komad. [eojn:20625](https://eojn.hr/tender-eo/20625)
- **Saw** 2024-05-24: OPĆA BOLNICA VIROVITICA, Ugradbeni i potrošni materijal za oftalmologiju (evid. broj 69/24.; Otvoreni postupak; planned 2. kvartal 2024) (HRPLAN-133603). [source](https://eojn.hr/plan-eo/65)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 33/38, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-05-24.  
  **Happened** 2024-06-11, 18 days later: OPĆA BOLNICA VIROVITICA, Ugradbeni i potrošni materijal za oftalmologiju. [eojn:12457](https://eojn.hr/tender-eo/12457)
- **Saw** 2024-06-20: OPĆA BOLNICA VIROVITICA, Autoklav za potrebe Centralnog operacijskog bloka s centralnom sterilizacijom - 1 komad (evid. broj 76/24.; Otvoreni postupak; planned 2. kvartal 2024) (HRPLAN-137972). [source](https://eojn.hr/plan-eo/65)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 33/38, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-06-20.  
  **Happened** 2024-06-25, 5 days later: OPĆA BOLNICA VIROVITICA, Autoklav za potrebe Centralnog operacijskog bloka s centralnom sterilizacijom - 1 komad. [eojn:13689](https://eojn.hr/tender-eo/13689)
- **Saw** 2024-12-23: Institut za vode "Josip Juraj Strossmayer", Nabava uređaja za analizu AOX-a (evid. broj JN 25/9; Otvoreni postupak; planned 1. kvartal 2025) (HRPLAN-189462). [source](https://eojn.hr/plan-eo/5183)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 33/38, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-12-23.  
  **Happened** 2025-06-11, 170 days later: Institut za vode "Josip Juraj Strossmayer", Nabava uređaja za analizu AOX-a. [eojn:49216](https://eojn.hr/tender-eo/49216)
- **Saw** 2025-05-09: DOM ZDRAVLJA METKOVIĆ, ULTRAZVUK GINEKOLOŠKI (evid. broj NMV-9/2025; Otvoreni postupak; planned 3. kvartal 2025) (HRPLAN-323363). [source](https://eojn.hr/plan-eo/8008)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 33/38, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-05-09.  
  **Happened** 2025-07-18, 70 days later: DOM ZDRAVLJA METKOVIĆ, ULTRAZVUK GINEKOLOŠKI. [eojn:52169](https://eojn.hr/tender-eo/52169)

Signals with no tender (false alarms): 2024-04-29 OPĆINA NIJEMCI (HRPLAN-129648); 2025-01-09 Klinički bolnički centar Sestre milosrdnice (HRPLAN-228870); 2025-01-03 OPĆA BOLNICA DUBROVNIK (HRPLAN-215708).
Tenders with no signal (misses): [eojn:118400](https://eojn.hr/tender-eo/118400) 2026-11-26; [eojn:118096](https://eojn.hr/tender-eo/118096) 2026-11-25; [eojn:118146](https://eojn.hr/tender-eo/118146) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-29 to 2026-11-28; plus lab/corpus_extra/w4pe-hr-eojn-tenders.jsonl (62712 tenders). Thresholds: lab/bench.py, top of file.
