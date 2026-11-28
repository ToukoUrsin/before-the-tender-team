# DEAD: Hungary: supported-projects register (Széchenyi Terv Plusz), joined by call code and beneficiary

**Idea.** When a Hungarian body gets a support decision under an EU-fund call, it tenders the project and the notice quotes the call code.
**Rule.** If a body receives a support decision under a call, expect a TED contract notice from the same body whose text quotes that call code within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** palyazat.gov.hu "Támogatott projektek" (JSON backend ginapp-api.fair.gov.hu, programme Széchenyi terv plusz)

**Verdict: DEAD.** almost never followed by a tender: 1.1% of 1680, interval tops out at 1.7%

| | |
|---|---|
| Signals | 21152 in the file, 1680 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.1%: 18 of 1680 (95% interval 0.7% to 1.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 1.5%; n=610) |
| Baseline 2: matched organisations without the signal | 0% (276 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 3.80 (95% interval 0.95 to 15.24) |
| Lift over matched organisations | 37.00 (95% interval 2.23 to 613.49) |
| Lead time (signal to tender) | median 537.5 days; middle half 319.0 to 640.5; 100% at least 30 days ahead (n=18) |
| Real tenders in scope | 8329; caught 173 (2.1%); missed 8156 |
| Of those in Viran's dataset | 136 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3056 | 4.2% (130) | 1.3% (108 of 8329) | 17.21 |
| balanced | 730 | 1680 | 1.1% (18) | 2.1% (173 of 8329) | 3.80 |
| wide | 1095 | 1121 | 1.8% (20) | 2.3% (195 of 8329) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1680 scoreable signals (need 30)
- FAIL **hit rate**: 1.1%, 95% interval 0.7% to 1.7% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.80 (95% interval 0.95 to 15.24) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.23 to 613.49) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 21152 of 21152 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 537.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-21: before 0.9% (11 of 1178), after 1.4% (7 of 502)

## Leakage
- Signals with any linked tender: 223. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 21152. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-21: before 0.9% (11 of 1178), after 1.4% (7 of 502). Holds.

## Organisations
- 14316 organisations in the signals, 999 found as buyers in the corpus (823 exact name, 21 by name inside name, 155 by key words, 0 by national id); 13317 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-21: ORSZÁGOS KÓRHÁZI FŐIGAZGATÓSÁG, Az evidencia-alapú egészségügyi-kormányzati döntéshozatalt, valamint az ehhez kapcsolódó adatvagyon és információinak kiaknázását szolgáló fejlesztések | call DIMOP_PLUSZ-1.3.12-23. [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3721230201)  
  **Predicted** If a body receives a support decision under a call, expect a TED contract notice from the same body whose text quotes that call code within 730 days. Window closes 2026-01-20.  
  **Happened** 2024-06-24, 155 days later: Országos Kórházi Főigazgatóság, KGSZ fejlesztése és bevezetése. [ted:372747-2024](https://ted.europa.eu/en/notice/-/detail/372747-2024)
- **Saw** 2024-01-21: Digitális Kormányzati Fejlesztés és Projektmenedzsment Kft., Gigabitképes hírközlési hálózat fejlesztést támogató al- és felépítmény-nyilvántartás | call DIMOP_PLUSZ-3.1.1-23. [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3724650201)  
  **Predicted** If a body receives a support decision under a call, expect a TED contract notice from the same body whose text quotes that call code within 730 days. Window closes 2026-01-20.  
  **Happened** 2025-11-14, 663 days later: Digitális Kormányzati Fejlesztés és Projektmenedzsment Korlátolt Felelősségű Társaság, Komplex kommunikációs feladatok DKFP részére (243). [ted:755131-2025](https://ted.europa.eu/en/notice/-/detail/755131-2025)
- **Saw** 2024-03-21: Digitális Kormányzati Fejlesztés és Projektmenedzsment Korlátolt Felelősségű Társaság, Vállalkozások a digitális térben – digitális megoldások és technológiák beépülésének támogatása az üzletmenetbe, és haladó jó-gyakorlatok kidolgozása | call DIMOP_PLUSZ-1.2.1-23. [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3724370201)  
  **Predicted** If a body receives a support decision under a call, expect a TED contract notice from the same body whose text quotes that call code within 730 days. Window closes 2026-03-21.  
  **Happened** 2025-11-14, 603 days later: Digitális Kormányzati Fejlesztés és Projektmenedzsment Korlátolt Felelősségű Társaság, Komplex kommunikációs feladatok DKFP részére (243). [ted:755131-2025](https://ted.europa.eu/en/notice/-/detail/755131-2025)
- **Saw** 2024-06-09: Digitális Kormányzati Fejlesztés és Projektmenedzsment Korlátolt Felelősségű Társaság, Az egyenlő hozzáférés elősegítése érdekében az állampolgárok digitális készségeinek minőségi és fenntartható fejlesztése | call DIMOP_PLUSZ-4.2.7-23. [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3806840201)  
  **Predicted** If a body receives a support decision under a call, expect a TED contract notice from the same body whose text quotes that call code within 730 days. Window closes 2026-06-09.  
  **Happened** 2025-04-24, 319 days later: Digitális Kormányzati Fejlesztés és Projektmenedzsment Korlátolt Felelősségű Társaság, Mentori humánerőforrás beszerzése - DIMOP Plusz. [ted:265706-2025](https://ted.europa.eu/en/notice/-/detail/265706-2025)
- **Saw** 2024-10-12: Monor Város Önkormányzata, Humán fejlesztések Monoron | call TOP_PLUSZ-3.1.3-23-PT1. [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3730220201)  
  **Predicted** If a body receives a support decision under a call, expect a TED contract notice from the same body whose text quotes that call code within 730 days. Window closes 2026-10-12.  
  **Happened** 2026-04-01, 536 days later: Monor Város Önkormányzata, Eszközbeszerzés_TOP Plusz 3.1.3.. [ted:225998-2026](https://ted.europa.eu/en/notice/-/detail/225998-2026)

Signals with no tender (false alarms): 2021-11-20 PROB Korlátolt Felelősségű Társaság; 2022-12-22 MÁTRAVEREBÉLY KÖZSÉG ÖNKORMÁNYZATA; 2023-10-29 MURASZEMENYE KÖZSÉG ÖNKORMÁNYZATA.
Tenders with no signal (misses): [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:825249-2026](https://ted.europa.eu/en/notice/-/detail/825249-2026) 2026-11-27; [ted:825276-2026](https://ted.europa.eu/en/notice/-/detail/825276-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/cee-fund-registers.md section Hungary", "n_signals": 21152, "hit_rate": null, "median_lead_days": 308, "baseline": null, "verdict": "PARTIAL", "text": "backward only: 302 Hungarian *_PLUSZ codes with a TED competition notice, 213 matched to the register by call code + beneficiary name, median 308 days, 92% at least 30 days ahead; 36 unique pairs, median 447 days. No forward hit rate was computed."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
