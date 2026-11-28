# DEAD: Denmark: Novo Nordisk Foundation grants to universities, then a lab-equipment tender

**Idea.** When the Novo Nordisk Foundation gives a Danish university a large grant, that university soon tenders laboratory or scientific equipment.
**Rule.** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) within 540 days after the end of that year.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Novo Nordisk Foundation grant listings (public list of every grant, by year)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.97 to 1.03, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 98% of random days are followed by one inside the window, so the best possible lift is 1.02 and the measured one is 1.00

| | |
|---|---|
| Signals | 331 in the file, 126 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 98%: 124 of 126 (95% interval 94% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 98%; n=126) |
| Baseline 2: matched organisations without the signal | 99% (32 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 0.97 to 1.03) |
| Lift over matched organisations | 1.00 (95% interval 0.96 to 1.03) |
| Lead time (signal to tender) | median 9.0 days; middle half 9.0 to 31.0; 38% at least 30 days ahead (n=124) |
| Real tenders in scope | 99; caught 98 (99%); missed 1 |
| Of those in Viran's dataset | 15 in scope, 15 caught |

## What to tune: smallest grant we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 6700000 | 19 | 100% (19) | 85% (84 of 99) | 1.00 |
| balanced | 1340000 | 126 | 98% (124) | 99% (98 of 99) | 1.00 |
| wide | 670000 | 198 | 99% (196) | 100% (99 of 99) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 126 scoreable signals (need 30)
- PASS **hit rate**: 98%, 95% interval 94% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.97 to 1.03) over a baseline of 98%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.96 to 1.03) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 331 of 331 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 9.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-31: before 98% (60 of 61), after 98% (64 of 65)

## Leakage
- Signals with any linked tender: 328. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 331. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-31: before 98% (60 of 61), after 98% (64 of 65). Does not hold.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-31: Aarhus Universitet, Novo Nordisk Foundation grant 2023, DKK 14,999,917: Overcoming Roadblocks in Biological Nitrogen Fixation for Sustainable Agriculture by Disentangling the Microbiome: NSECURE (NNF-2023-0079). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) within 540 days after the end of that year. Window closes 2025-06-23.  
  **Happened** 2024-01-31, 31 days later: Aarhus Universitet, Dentale forbrugsartikler - 2023-0501981. [ted:64058-2024](https://ted.europa.eu/en/notice/-/detail/64058-2024)
- **Saw** 2023-12-31: Københavns Universitet, Novo Nordisk Foundation grant 2023, DKK 18,281,569: “Deep Fetal Development: AI for Fetal Development Analysis and Impact on Future Health of Mother and Child” (NNF-2023-0049). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) within 540 days after the end of that year. Window closes 2025-06-23.  
  **Happened** 2024-10-28, 302 days later: Danmarks Tekniske Universitet - DTU, Udbud af flere varegrupper indenfor laboratorieforbrugsartikler til danske universiteter (KU, AU, AAU, DTU, SDU). [ted:655135-2024](https://ted.europa.eu/en/notice/-/detail/655135-2024)
- **Saw** 2024-12-31: Københavns Universitet, Novo Nordisk Foundation grant 2024, DKK 10,999,214 (Globe Institute): Leveraging genomics and deep learning for biodiversity conservation (NNF-2024-0086). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) within 540 days after the end of that year. Window closes 2026-06-24.  
  **Happened** 2025-01-09, 9 days later: Syddansk Universitet, Udbud af glasvarer. [ted:12966-2025](https://ted.europa.eu/en/notice/-/detail/12966-2025)
- **Saw** 2024-12-31: Københavns Universitet, Novo Nordisk Foundation grant 2024, DKK 14,700,000: BioGLUE: Unified Danish ELIXIR Infrastructure for Seamless Data and Tool Interoperability (NNF-2024-0031). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) within 540 days after the end of that year. Window closes 2026-06-24.  
  **Happened** 2025-01-09, 9 days later: Syddansk Universitet, Udbud af glasvarer. [ted:12966-2025](https://ted.europa.eu/en/notice/-/detail/12966-2025)
- **Saw** 2024-12-31: Københavns Universitet, Novo Nordisk Foundation grant 2024, DKK 150,000,000 (Niels Bohr Institute): Copenhagen Center for Biomedical Quantum Sensing (NNF-2024-0001). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) within 540 days after the end of that year. Window closes 2026-06-24.  
  **Happened** 2025-01-09, 9 days later: Syddansk Universitet, Udbud af glasvarer. [ted:12966-2025](https://ted.europa.eu/en/notice/-/detail/12966-2025)

Signals with no tender (false alarms): 2023-12-31 Roskilde Universitet (NNF-2023-0021); 2024-12-31 IT-Universitetet i København (NNF-2024-0077).

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
