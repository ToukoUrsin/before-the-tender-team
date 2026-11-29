# DEAD: Control for the Class I recall rule: owners of a same-class model that was NOT recalled, same dates

**Idea.** Placebo: hospitals that own a competing model of the same device class, on the day of the recall.
**Rule.** Placebo: if a hospital named a competing, non-recalled model of the same class, expect its call for tenders in that device class within 365 days of the competitor recall date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** openFDA device enforcement reports (Class I), joined to model names in TED notices

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.86 to 1.09, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2054 in the file, 1898 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 413 of 1898 (95% interval 20% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 22%; n=1898) |
| Baseline 2: matched organisations without the signal | 14% (1005 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 0.96 (95% interval 0.86 to 1.09) |
| Lift over matched organisations | 1.55 (95% interval 1.35 to 1.79) |
| Lead time (signal to tender) | median 127.0 days; middle half 51.0 to 219.0; 84% at least 30 days ahead (n=413) |
| Real tenders in scope | 33502; caught 891 (2.7%); missed 32611 |
| Of those in Viran's dataset | 323 in scope, 13 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1987 | 14% (281) | 1.7% (584 of 33502) | 0.97 |
| balanced | 365 | 1898 | 22% (413) | 2.7% (891 of 33502) | 0.96 |
| wide | 540 | 1578 | 28% (442) | 2.9% (982 of 33502) | 0.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1898 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 20% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.86 to 1.09) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.55 (95% interval 1.35 to 1.79) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 127.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-03-19: before 22% (336 of 1509), after 20% (77 of 389)

## Leakage
- Signals with any linked tender: 623. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (4.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-19: before 22% (336 of 1509), after 20% (77 of 389). Does not hold.

## Organisations
- 564 organisations in the signals, 563 found as buyers in the corpus (553 exact name, 7 by name inside name, 3 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-29: Centre hospitalier Saint-Brieuc, Control: buyer named the non-recalled model family 'primus_fabius' (TED notice 554179-2019 of 2019-11-22); same date as the Class I recall wave of 'flow_i' (Z-1278-2022).. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-1278-2022%22)  
  **Predicted** Placebo: if a hospital named a competing, non-recalled model of the same class, expect its call for tenders in that device class within 365 days of the competitor recall date. Window closes 2023-06-29.  
  **Happened** 2023-04-18, 293 days later: centre hospitalier saint brieuc, ao Relance Dispositifs Médicaux D'Anesthésie / Réanimation 2023/2025. [ted:230389-2023](https://ted.europa.eu/en/notice/-/detail/230389-2023)
- **Saw** 2024-04-24: Uniwersytecki Szpital Kliniczny w Białymstoku, Control: buyer named the non-recalled model family 'primus_fabius' (TED notice 276132-2021 of 2021-06-02); same date as the Class I recall wave of 'perseus' (Z-1512-2024).. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-1512-2024%22)  
  **Predicted** Placebo: if a hospital named a competing, non-recalled model of the same class, expect its call for tenders in that device class within 365 days of the competitor recall date. Window closes 2025-04-24.  
  **Happened** 2024-06-14, 51 days later: Uniwersytecki Szpital Kliniczny w Białymstoku, Dzierżawa napędów wraz z dostawą materiałów zużywalnych. [ted:351429-2024](https://ted.europa.eu/en/notice/-/detail/351429-2024)
- **Saw** 2024-10-30: Uniwersytecki Szpital Kliniczny w Białymstoku, Control: buyer named the non-recalled model family 'primus_fabius' (TED notice 276132-2021 of 2021-06-02); same date as the Class I recall wave of 'aisys' (Z-0083-2025).. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-0083-2025%22)  
  **Predicted** Placebo: if a hospital named a competing, non-recalled model of the same class, expect its call for tenders in that device class within 365 days of the competitor recall date. Window closes 2025-10-30.  
  **Happened** 2024-11-20, 21 days later: Uniwersytecki Szpital Kliniczny w Białymstoku, Dostawa aparatów do znieczulania. [ted:707590-2024](https://ted.europa.eu/en/notice/-/detail/707590-2024)
- **Saw** 2025-03-19: SPLOŠNA BOLNIŠNICA DR. FRANCA DERGANCA Nova Gorica, Control: buyer named the non-recalled model family 'agilia' (TED notice 121029-2023 of 2023-02-27); same date as the Class I recall wave of 'alaris' (Z-1304-2025).. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-1304-2025%22)  
  **Predicted** Placebo: if a hospital named a competing, non-recalled model of the same class, expect its call for tenders in that device class within 365 days of the competitor recall date. Window closes 2026-03-19.  
  **Happened** 2025-07-24, 127 days later: SPLOŠNA BOLNIŠNICA DR. FRANCA DERGANCA Nova Gorica, Kanila intravenozna, sistemi infuzijski in transfuzijski. [ted:486044-2025](https://ted.europa.eu/en/notice/-/detail/486044-2025)
- **Saw** 2025-11-26: SPITALUL JUDETEAN DE URGENTA BACAU, Control: buyer named the non-recalled model family 'agilia' (TED notice 771611-2025 of 2025-11-20); same date as the Class I recall wave of 'alaris' (Z-0430-2026).. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-0430-2026%22)  
  **Predicted** Placebo: if a hospital named a competing, non-recalled model of the same class, expect its call for tenders in that device class within 365 days of the competitor recall date. Window closes 2026-11-26.  
  **Happened** 2026-07-03, 219 days later: SPITALUL JUDETEAN DE URGENTA BACAU, Echipamente medicale 2026. [ted:459456-2026](https://ted.europa.eu/en/notice/-/detail/459456-2026)

Signals with no tender (false alarms): 2021-02-10 Hospital Clínico San Carlos de Madrid; 2023-10-25 Institutul Regional de Gastroenterologie-Hepatologie "Prof. Dr. Octavian Fodor" Cluj; 2025-03-19 SPITAL CLINIC JUDETEAN DE URGENTA ORADEA.
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824907-2026](https://ted.europa.eu/en/notice/-/detail/824907-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
