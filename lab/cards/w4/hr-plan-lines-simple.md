# PARTIAL: Croatia: plan lines for simple procurement (below the thresholds)

**Idea.** Small purchases are in the plan too; few are ever put out as a public call.
**Rule.** If a Croatian buyer's plan gains a simple-procurement line (below EUR 26,540 goods and services, EUR 66,360 works), expect a public call on EOJN RH linked to that line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** EOJN RH procurement plans (plan nabave), every published version

**Verdict: PARTIAL.** fails: hit rate (0.6%, 95% interval 0.5% to 0.7% (lower end must reach 10%))

| | |
|---|---|
| Signals | 20424 in the file, 16428 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.6%: 100 of 16428 (95% interval 0.5% to 0.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 22%; n=7906) |
| Baseline 2: matched organisations without the signal | 11% (300 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.06 (95% interval 1.00 to 1.13) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.96 (95% interval 1.86 to 2.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 391 codes ever seen in a notice |
| Lead time (signal to tender) | median 98.0 days; middle half 27.0 to 182.2; 74% at least 30 days ahead (n=100) |
| Real tenders in scope | 8397; caught 306 (3.6%); missed 8091 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 19871 | 0.9% (187) | 2.8% (237 of 8397) | 1.11 |
| balanced | 365 | 16428 | 0.6% (100) | 3.6% (306 of 8397) | 1.06 |
| wide | 540 | 14877 | 0.6% (93) | 3.6% (306 of 8397) | 0.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 16428 scoreable signals (need 30)
- FAIL **hit rate**: 0.6%, 95% interval 0.5% to 0.7% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 284 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.06 (95% interval 1.00 to 1.13) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-22: before 0.7% (76 of 11586), after 0.5% (24 of 4842)

## Leakage
- Signals with any linked tender: 284. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 9 (9.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 391; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 107.

## Out of time
- cut 2025-01-22: before 0.7% (76 of 11586), after 0.5% (24 of 4842). Holds.

## Organisations
- 565 organisations in the signals, 460 found as buyers in the corpus (290 exact name, 16 by name inside name, 25 by key words, 129 by national id); 105 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-31: GRAD VRLIKA, Radovi na utvrdi Prozor (evid. broj 15/24-JN; Jednostavna nabava; planned 3. kvartal 2024) (HRPLAN-97487). [source](https://eojn.hr/plan-eo/1809)  
  **Predicted** If a Croatian buyer's plan gains a simple-procurement line (below EUR 26,540 goods and services, EUR 66,360 works), expect a public call on EOJN RH linked to that line within 365 days. Window closes 2025-01-30.  
  **Happened** 2024-05-08, 98 days later: GRAD VRLIKA, Radovi na utvrdi Prozor. [eojn:8663](https://eojn.hr/tender-eo/8663)
- **Saw** 2024-07-22: GRAD VRLIKA, Nabava i ugradnja reflektora na velikom nogometnom igralištu ŠRC Česma (evid. broj 23/24-JN; ; planned 3. kvartal 2024) (HRPLAN-143700). [source](https://eojn.hr/plan-eo/1809)  
  **Predicted** If a Croatian buyer's plan gains a simple-procurement line (below EUR 26,540 goods and services, EUR 66,360 works), expect a public call on EOJN RH linked to that line within 365 days. Window closes 2025-07-22.  
  **Happened** 2024-07-29, 7 days later: GRAD VRLIKA, Nabava i ugradnja reflektora na velikom nogometnom igralištu ŠRC Česma. [eojn:16604](https://eojn.hr/tender-eo/16604)
- **Saw** 2024-12-03: GRAD HRVATSKA KOSTAJNICA, Transformacija Prostornog plana uređenja grada Hrvatske Kostajnice (evid. broj N54; Jednostavna nabava; planned 4. kvartal 2024) (HRPLAN-169146). [source](https://eojn.hr/plan-eo/1953)  
  **Predicted** If a Croatian buyer's plan gains a simple-procurement line (below EUR 26,540 goods and services, EUR 66,360 works), expect a public call on EOJN RH linked to that line within 365 days. Window closes 2025-12-03.  
  **Happened** 2024-12-30, 27 days later: GRAD HRVATSKA KOSTAJNICA, Transformacija Prostornog plana uređenja grada Hrvatske Kostajnice i Urbanističkog plana uređenja grada Hrvatske Kostajnice. [eojn:32988](https://eojn.hr/tender-eo/32988)
- **Saw** 2024-12-20: KOPRIVNIČKO-KRIŽEVAČKA ŽUPANIJA, Računalne licence (evid. broj JN 42/2025; Jednostavna nabava; planned ? 2025) (HRPLAN-187140). [source](https://eojn.hr/plan-eo/5812)  
  **Predicted** If a Croatian buyer's plan gains a simple-procurement line (below EUR 26,540 goods and services, EUR 66,360 works), expect a public call on EOJN RH linked to that line within 365 days. Window closes 2025-12-20.  
  **Happened** 2025-10-13, 297 days later: KOPRIVNIČKO-KRIŽEVAČKA ŽUPANIJA, Računalne licence. [eojn:60629](https://eojn.hr/tender-eo/60629)
- **Saw** 2025-01-09: OPĆINA GORNJA RIJEKA, Stručni nadzor nad rekonstrukcijom nerazvrstane ceste NC-10 Dropkovec-Bogačevo Riječko (evid. broj JN 12/2025; Jednostavna nabava; planned ? 2025) (HRPLAN-231619). [source](https://eojn.hr/plan-eo/6962)  
  **Predicted** If a Croatian buyer's plan gains a simple-procurement line (below EUR 26,540 goods and services, EUR 66,360 works), expect a public call on EOJN RH linked to that line within 365 days. Window closes 2026-01-09.  
  **Happened** 2025-07-09, 181 days later: OPĆINA GORNJA RIJEKA, Stručni nadzor nad rekonstrukcijom nerazvrstane ceste NC-10 Dropkovec-Bogačevo Riječko. [eojn:51393](https://eojn.hr/tender-eo/51393)

Signals with no tender (false alarms): 2024-01-04 TEHNOSTAN d.o.o. (HRPLAN-29929); 2025-02-03 Javna ustanova "Nacionalni park Mljet" (HRPLAN-288066); 2025-01-10 Osnovna škola Stjepana Basaričeka (HRPLAN-234916).
Tenders with no signal (misses): [eojn:115971](https://eojn.hr/tender-eo/115971) 2026-11-27; [eojn:116094](https://eojn.hr/tender-eo/116094) 2026-11-27; [eojn:116137](https://eojn.hr/tender-eo/116137) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-29 to 2026-11-28; plus lab/corpus_extra/w4pe-hr-eojn-tenders.jsonl (62712 tenders). Thresholds: lab/bench.py, top of file.
