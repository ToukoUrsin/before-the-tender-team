# PARTIAL: Slovakia: a buyer publishes an 'unsatisfactory' reference for a supplier in the ÚVO reference register

**Idea.** A buyer rates a supplier 'Neuspokojivé' when the contract went wrong, typically ended early for the supplier's breach; the need is still there and the buyer must buy the same object again.
**Rule.** If a Slovak buyer publishes an 'unsatisfactory' reference for a supplier in the ÚVO reference register, expect a new competition notice from that buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Úrad pre verejné obstarávanie, Evidencia referencií (reference register under § 12 of Act 343/2015), references with the grade 'Neuspokojivé'

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (12%, 95% interval 5.0% to 28% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 0.86 (95% interval 0.27 to 2.77) over a baseline of 15%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 6.43 (95% interval 0.54 to 76.12) over a baseline of 0.6%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 42 in the file, 32 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 12%: 4 of 32 (95% interval 5.0% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 12%; n=32) |
| Baseline 2: matched organisations without the signal | 0.6% (104 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 0.86 (95% interval 0.27 to 2.77) |
| Lift over matched organisations | 6.43 (95% interval 0.54 to 76.12) |
| Lead time (signal to tender) | median 233.5 days; middle half 157.8 to 276.2; 75% at least 30 days ahead (n=4) |
| Real tenders in scope | 2282; caught 36 (1.6%); missed 2246 |
| Of those in Viran's dataset | 47 in scope, 2 caught |

## What to tune: what the reference says about how the contract ended
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["unsatisfactory, contract ended early for the supplier's material breach"] | 11 | 0% (0) | 1.3% (30 of 2282) | 0.47 |
| balanced | ["unsatisfactory, contract ended early for the supplier's material breach", "unsatisfactory, contract not ended early"] | 32 | 12% (4) | 1.6% (36 of 2282) | 0.86 |
| wide | ["unsatisfactory, contract ended early for the supplier's material breach", "unsatisfactory, contract not ended early", "unsatisfactory, document not read"] | 32 | 12% (4) | 1.6% (36 of 2282) | 0.86 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 32 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 5.0% to 28% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 0.86 (95% interval 0.27 to 2.77) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 6.43 (95% interval 0.54 to 76.12) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 233.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-07: before 14% (3 of 22), after 10% (1 of 10)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-07: before 14% (3 of 22), after 10% (1 of 10). Holds.

## Organisations
- 32 organisations in the signals, 31 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 28 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-25: Národný ústav tuberkulózy, pľúcnych chorôb a hrudníkovej chirurgie Vyšné Hágy, UVO reference register: Národný ústav tuberkulózy, pľúcnych chorôb a hrudníkovej chirurgie Vyšné Hágy rated Medtronic Slovakia s. r. o. (IČO 46410759) 'Neuspokojivé' (unsatisfactory) for "Staplery a zásobníky"; reference published 2023-10-25; value paid 255.836,60 €; early termination for the suppli (UVO-REF-125481-1250818). [source](https://www.uvo.gov.sk/udaje-o-hospodarskych-subjektoch-vedene-uradom/evidencia-referencii/detail-subjekt/125481)  
  **Predicted** If a Slovak buyer publishes an 'unsatisfactory' reference for a supplier in the ÚVO reference register, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2024-10-24.  
  **Happened** 2024-09-17, 328 days later: Národný ústav tuberkulózy, pľúcnych chorôb a hrudníkovej chirurgie Vyšné Hágy, Staplery a zásobníky. [ted:555990-2024](https://ted.europa.eu/en/notice/-/detail/555990-2024)
- **Saw** 2024-01-15: SLOVAKIA TRAVEL, UVO reference register: SLOVAKIA TRAVEL rated UNIMEDIA, s.r.o. (IČO 31380999) 'Neuspokojivé' (unsatisfactory) for "Nákup mediálneho priestoru v SR a zahraničí"; reference published 2024-01-15; value paid 274.326,00 €; early termination for the supplier's material breach: Nie; buyer's reason: Plnenie (UVO-REF-115955-1267775). [source](https://www.uvo.gov.sk/udaje-o-hospodarskych-subjektoch-vedene-uradom/evidencia-referencii/detail-subjekt/115955)  
  **Predicted** If a Slovak buyer publishes an 'unsatisfactory' reference for a supplier in the ÚVO reference register, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-01-14.  
  **Happened** 2024-01-22, 7 days later: SLOVAKIA TRAVEL, Nákup mediálneho priestoru v SR a zahraničí. [ted:42091-2024](https://ted.europa.eu/en/notice/-/detail/42091-2024)
- **Saw** 2024-10-10: Univerzita Komenského v Bratislave, UVO reference register: Univerzita Komenského v Bratislave rated Hermes LabSystems, s.r.o. (IČO 35693487) 'Neuspokojivé' (unsatisfactory) for "Laboratórne prístroje a príslušenstvo"; reference published 2024-10-10; value paid 6.400,00 €; early termination for the supplier's material breach: Nie; buy (UVO-REF-100216-1314627). [source](https://www.uvo.gov.sk/udaje-o-hospodarskych-subjektoch-vedene-uradom/evidencia-referencii/detail-subjekt/100216)  
  **Predicted** If a Slovak buyer publishes an 'unsatisfactory' reference for a supplier in the ÚVO reference register, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-10-10.  
  **Happened** 2025-05-06, 208 days later: Univerzita Komenského v Bratislave, Prístrojové vybavenie laboratória pre Vedecký park. [ted:289072-2025](https://ted.europa.eu/en/notice/-/detail/289072-2025)
- **Saw** 2024-11-20: Univerzita Pavla Jozefa Šafárika v Košiciach, Rektorát, UVO reference register: Univerzita Pavla Jozefa Šafárika v Košiciach, Rektorát rated FISHER Slovakia, spol. s r.o. (IČO 36483095) 'Neuspokojivé' (unsatisfactory) for "Chemikálie na prevádzku laboratória"; reference published 2024-11-20; value paid 237,50 €; early termination for the supplier's mater (UVO-REF-112207-1322176). [source](https://www.uvo.gov.sk/udaje-o-hospodarskych-subjektoch-vedene-uradom/evidencia-referencii/detail-subjekt/112207)  
  **Predicted** If a Slovak buyer publishes an 'unsatisfactory' reference for a supplier in the ÚVO reference register, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-11-20.  
  **Happened** 2025-08-06, 259 days later: Univerzita Pavla Jozefa Šafárika v Košiciach, DNS - Chemikálie a spotrebný laboratórny materiál. [ted:516310-2025](https://ted.europa.eu/en/notice/-/detail/516310-2025)

Signals with no tender (false alarms): 2023-01-18 Ústav na výkon trestu odňatia slobody Dubnica nad Váhom (UVO-REF-137078-226851); 2024-02-16 Mesto Zvolen (UVO-REF-201268-1276496); 2024-11-07 Ministerstvo obrany Slovenskej republiky (UVO-REF-104117-1320270).
Tenders with no signal (misses): [ted:827896-2026](https://ted.europa.eu/en/notice/-/detail/827896-2026) 2026-11-27; [ted:821377-2026](https://ted.europa.eu/en/notice/-/detail/821377-2026) 2026-11-26; [ted:815122-2026](https://ted.europa.eu/en/notice/-/detail/815122-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
