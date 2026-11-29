# PARTIAL: Slovakia: UVO orders only the unlawful step redone (control group)

**Idea.** Control group: when the review body orders the buyer to remove the unlawful state (take back an exclusion, evaluate again), the same procedure continues and no new call is needed.
**Rule.** Control: if UVO orders a buyer to remove the unlawful state (section 175(1)(a)), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** UVO list of decisions on objections, general agenda, outcome 'upheld' (uvo.gov.sk)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.91 (95% interval 0.55 to 1.50) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (24% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-04-30: before 18% (19 of 105), after 11% (5 of 45))

| | |
|---|---|
| Signals | 182 in the file, 150 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 24 of 150 (95% interval 11% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 16%; n=150) |
| Baseline 2: matched organisations without the signal | 1.3% (167 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 0.91 (95% interval 0.55 to 1.50) |
| Lift over matched organisations | 9.80 (95% interval 2.72 to 35.30) |
| Lead time (signal to tender) | median 79.0 days; middle half 47.5 to 143.5; 88% at least 30 days ahead (n=24) |
| Real tenders in scope | 8163; caught 70 (0.9%); missed 8093 |
| Of those in Viran's dataset | 95 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 166 | 11% (18) | 0.4% (36 of 8163) | 1.17 |
| balanced | 240 | 150 | 16% (24) | 0.9% (70 of 8163) | 0.91 |
| wide | 365 | 134 | 20% (27) | 1.1% (91 of 8163) | 0.83 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 150 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 11% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.91 (95% interval 0.55 to 1.50) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.80 (95% interval 2.72 to 35.30) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 182 of 182 dates are estimates; scored 5 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 24% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-30: before 18% (19 of 105), after 11% (5 of 45)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 0. Same procedure as the signal: 14. Share not ahead: 24%.
- Hits inside 7 days: 2 (8.3%). Signals dated by an archive copy or an estimate: 182. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-30: before 18% (19 of 105), after 11% (5 of 45). Does not hold.

## Organisations
- 110 organisations in the signals, 110 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 90 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-29: Slovenská správa ciest, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 360270-2022: Cesta I/75 Šaľa – obchvat (8189-6000/2023-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/13141?cHash=2d0f7f167b0b6f03687b407b39c99d10)  
  **Predicted** Control: if UVO orders a buyer to remove the unlawful state (section 175(1)(a)), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final. Window closes 2024-01-24.  
  **Happened** 2023-07-14, 46 days later: Slovenská správa ciest, ČINNOSŤ STAVEBNÉHO DOZORU PRE STAVBU CESTA I/75 ŠAĽA – OBCHVAT. [ted:423213-2023](https://ted.europa.eu/en/notice/-/detail/423213-2023)
- **Saw** 2023-08-05: Železnice Slovenskej republiky, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 70893-2023: Zabezpečenie strážnej služby v areáli ŽST Lužianky Terminál intermodálnej prepravy - Expedičné koľajisko (10494-6000/2023-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/13315?cHash=30415be1f5d8ab7865c8908d3d41e5a9)  
  **Predicted** Control: if UVO orders a buyer to remove the unlawful state (section 175(1)(a)), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final. Window closes 2024-04-01.  
  **Happened** 2023-10-19, 75 days later: Železnice Slovenskej republiky, Poistenie zodpovednosti za škodu voči tretím osobám. [ted:633198-2023](https://ted.europa.eu/en/notice/-/detail/633198-2023)
- **Saw** 2024-03-17: Trenčiansky samosprávny kraj, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 413101-2023: „Vybudovanie novej centrálnej sterilizácie“ (Nemocnica s poliklinikou Prievidza so sídlom v Bojniciach) (6432-6000/2024-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/13906?cHash=3cfb97eb6b96c8551b4da8c76e786aab)  
  **Predicted** Control: if UVO orders a buyer to remove the unlawful state (section 175(1)(a)), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final. Window closes 2024-11-12.  
  **Happened** 2024-08-19, 155 days later: Trenčiansky samosprávny kraj, Vybudovanie novej centrálnej sterilizácie. [ted:496354-2024](https://ted.europa.eu/en/notice/-/detail/496354-2024)
- **Saw** 2025-02-10: Správa ciest Trenčianskeho samosprávneho kraja, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 583644-2024: Nákup techniky - STAVEBNÁ A KOSIACA TECHNIKA (18553-6000/2024-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/14797?cHash=a0d7d5e4e5ef7eb06df3b62a4bcfe816)  
  **Predicted** Control: if UVO orders a buyer to remove the unlawful state (section 175(1)(a)), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final. Window closes 2025-10-08.  
  **Happened** 2025-07-03, 143 days later: Správa ciest Trenčianskeho samosprávneho kraja, Nákup techniky. [ted:432958-2025](https://ted.europa.eu/en/notice/-/detail/432958-2025)
- **Saw** 2025-08-04: Banskobystrický samosprávny kraj, UVO orders the buyer to remove the unlawful state; the procedure continues | challenged notice 266195-2025: Migrácia registratúrneho systému do cloudu a SLA (9628-6000/2025-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/15235?cHash=bcdae659440010423a14456ff6e8cdd3)  
  **Predicted** Control: if UVO orders a buyer to remove the unlawful state (section 175(1)(a)), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision becoming final. Window closes 2026-04-01.  
  **Happened** 2025-08-22, 18 days later: Banskobystrický samosprávny kraj, Migrácia registratúrneho systému do cloudu a SLA. [ted:549280-2025](https://ted.europa.eu/en/notice/-/detail/549280-2025)

Signals with no tender (false alarms): 2022-12-11 KFC Komárno (11724-6000/2022-OD); 2024-03-13 Univerzita Komenského v Bratislave (5633-6000/2024-OD); 2025-04-28 Slovenská pošta, a.s. (5431-6000/2025-OD).
Tenders with no signal (misses): [ted:825603-2026](https://ted.europa.eu/en/notice/-/detail/825603-2026) 2026-11-27; [ted:826099-2026](https://ted.europa.eu/en/notice/-/detail/826099-2026) 2026-11-27; [ted:826323-2026](https://ted.europa.eu/en/notice/-/detail/826323-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
