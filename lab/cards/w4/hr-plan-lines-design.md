# PROVEN: Croatia: plan lines for design and engineering services (CPV 71)

**Idea.** A design or supervision line in the plan announces that tender.
**Rule.** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 71, expect that buyer's tender on EOJN RH linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** EOJN RH procurement plans (plan nabave), every published version

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 218 in the file, 170 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 68 of 170 (95% interval 33% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 64%; n=155) |
| Baseline 2: matched organisations without the signal | 36% (78 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.50 (95% interval 1.21 to 1.87) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.79 (95% interval 1.43 to 2.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 93 codes ever seen in a notice |
| Lead time (signal to tender) | median 59.5 days; middle half 21.8 to 100.5; 71% at least 30 days ahead (n=68) |
| Real tenders in scope | 326; caught 84 (26%); missed 242 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 208 | 37% (77) | 24% (77 of 326) | 1.97 |
| balanced | 365 | 170 | 40% (68) | 26% (84 of 326) | 1.50 |
| wide | 540 | 153 | 38% (58) | 26% (84 of 326) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 170 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 33% to 48% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 87 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.50 (95% interval 1.21 to 1.87) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-16: before 37% (46 of 126), after 50% (22 of 44)

## Leakage
- Signals with any linked tender: 87. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 93; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2025-01-16: before 37% (46 of 126), after 50% (22 of 44). Holds.

## Organisations
- 75 organisations in the signals, 73 found as buyers in the corpus (28 exact name, 0 by name inside name, 0 by key words, 45 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-05: BRODSKO-POSAVSKA ŽUPANIJA, Izrada županijskih socijalnih planova (evid. broj E-MV-10/24; Otvoreni postupak; planned 3. kvartal 2024) (HRPLAN-141030). [source](https://eojn.hr/plan-eo/1081)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 71, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-07-05.  
  **Happened** 2024-12-20, 168 days later: BRODSKO-POSAVSKA ŽUPANIJA, Izrada županijskog  socijalnog plana. [eojn:32159](https://eojn.hr/tender-eo/32159)
- **Saw** 2025-01-09: GOSPODARSKA ŠKOLA VARAŽDIN, Usluga izrade projektno-tehničke dokumentacije (evid. broj 16/2025; Otvoreni postupak; planned 1. kvartal 2025) (HRPLAN-233515). [source](https://eojn.hr/plan-eo/7031)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 71, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-01-09.  
  **Happened** 2025-04-18, 99 days later: GOSPODARSKA ŠKOLA VARAŽDIN, Usluga izrade projektno-tehničke dokumentacije. [eojn:44478](https://eojn.hr/tender-eo/44478)
- **Saw** 2025-01-13: ŠIBENSKO-KNINSKA ŽUPANIJA, Usluge tržišne procjene vrijednosti nekretnina (evid. broj 45; Otvoreni postupak; planned 1. kvartal 2025) (HRPLAN-244017). [source](https://eojn.hr/plan-eo/6871)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 71, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-01-13.  
  **Happened** 2025-02-03, 21 days later: ŠIBENSKO-KNINSKA ŽUPANIJA, Usluge tržišne procjene vrijednosti nekretnina. [eojn:35166](https://eojn.hr/tender-eo/35166)
- **Saw** 2025-07-25: Klinički bolnički centar Sestre milosrdnice, Usluga stručnog nadzora građenja i obavljanje poslova zaštite na radu nad izgradnjom zgrade br. 30 pri Klinici za psihijatriju KBC Sestre milosrdnice (evid. broj 24-7/2025; Otvoreni postupak; planned 3. kvartal 2025) (HRPLAN-335366). [source](https://eojn.hr/plan-eo/5280)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 71, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-07-25.  
  **Happened** 2025-07-28, 3 days later: Klinički bolnički centar Sestre milosrdnice, Usluga stručnog nadzora građenja i obavljanje poslova zaštite na radu nad izgradnjom zgrade br. 30 pri Klinici za psihijatriju KBC Sestre milosrdnice. [eojn:53403](https://eojn.hr/tender-eo/53403)
- **Saw** 2025-09-02: OPĆINA PIROVAC, Izrada projektno tehničke dokumentacije - dom za starije i nemoćne osobe (evid. broj MN-08-25; Otvoreni postupak; planned 4. kvartal 2025) (HRPLAN-340781). [source](https://eojn.hr/plan-eo/5762)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type and CPV 71, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-09-02.  
  **Happened** 2025-10-31, 59 days later: OPĆINA PIROVAC, Izrada projektno tehničke dokumentacije - dom za starije i nemoćne osobe. [eojn:62389](https://eojn.hr/tender-eo/62389)

Signals with no tender (false alarms): 2024-01-10 BRODSKO-POSAVSKA ŽUPANIJA (HRPLAN-45176); 2024-01-19 DRŽAVNI ARHIV U ŠIBENIKU (HRPLAN-73904); 2025-01-16 OPĆINA FAŽANA (HRPLAN-255171).
Tenders with no signal (misses): [eojn:115116](https://eojn.hr/tender-eo/115116) 2026-11-13; [eojn:114198](https://eojn.hr/tender-eo/114198) 2026-11-12; [eojn:112152](https://eojn.hr/tender-eo/112152) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-29 to 2026-11-28; plus lab/corpus_extra/w4pe-hr-eojn-tenders.jsonl (62712 tenders). Thresholds: lab/bench.py, top of file.
