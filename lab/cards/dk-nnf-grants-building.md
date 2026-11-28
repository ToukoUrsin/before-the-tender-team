# DEAD: Denmark: Novo Nordisk Foundation grants to universities, then a building or design tender

**Idea.** When the Novo Nordisk Foundation gives a Danish university a large grant, something gets built or renovated: the university tenders construction works or design services.
**Rule.** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) within 540 days after the end of that year.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Novo Nordisk Foundation grant listings (public list of every grant, by year)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.03, interval 0.98 to 1.08, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 95% of random days are followed by one inside the window, so the best possible lift is 1.05 and the measured one is 1.03

| | |
|---|---|
| Signals | 331 in the file, 126 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 98%: 124 of 126 (95% interval 94% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 98%; n=126) |
| Baseline 2: matched organisations without the signal | 80% (30 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.03 (95% interval 0.98 to 1.08) |
| Lift over matched organisations | 1.22 (95% interval 1.12 to 1.34) |
| Lead time (signal to tender) | median 182.0 days; middle half 98.0 to 190.0; 94% at least 30 days ahead (n=124) |
| Real tenders in scope | 55; caught 55 (100%); missed 0 |
| Of those in Viran's dataset | 1 in scope, 1 caught |

## What to tune: smallest grant we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 6700000 | 19 | 100% (19) | 62% (34 of 55) | 1.02 |
| balanced | 1340000 | 126 | 98% (124) | 100% (55 of 55) | 1.03 |
| wide | 670000 | 198 | 99% (196) | 100% (55 of 55) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 126 scoreable signals (need 30)
- PASS **hit rate**: 98%, 95% interval 94% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.03 (95% interval 0.98 to 1.08) over a baseline of 95%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.22 (95% interval 1.12 to 1.34) over a baseline of 80%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 331 of 331 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 182.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-31: before 98% (60 of 61), after 98% (64 of 65)

## Leakage
- Signals with any linked tender: 328. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 331. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-31: before 98% (60 of 61), after 98% (64 of 65). Holds.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-31: Københavns Universitet, Novo Nordisk Foundation grant 2023, DKK 9,999,082 (Department of Biology): How multispecies biofilms cope with phage infections (COPE) (NNF-2023-0054). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) within 540 days after the end of that year. Window closes 2025-06-23.  
  **Happened** 2024-07-08, 190 days later: The University of Copenhagen, Natural History Museum of Denmark, Specialist Showcases for the new Museum Galleries at Natural History Museum of Denmark. [ted:404613-2024](https://ted.europa.eu/en/notice/-/detail/404613-2024)
- **Saw** 2023-12-31: Aarhus Universitet, Novo Nordisk Foundation grant 2023, DKK 20,000,000: Videnscenter for digital teknologiforståelse (NNF-2023-0006). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) within 540 days after the end of that year. Window closes 2025-06-23.  
  **Happened** 2025-02-14, 411 days later: Aarhus Universitet, Udbud af totalrådgivning - Rammeaftale. [ted:102153-2025](https://ted.europa.eu/en/notice/-/detail/102153-2025)
- **Saw** 2024-12-31: Københavns Universitet, Novo Nordisk Foundation grant 2024, DKK 10,000,000: [recruitment or personal grant; title withheld because it names a person] (NNF-2024-0052). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) within 540 days after the end of that year. Window closes 2026-06-24.  
  **Happened** 2025-07-01, 182 days later: Københavns Universitet - Statens Naturhistoriske Museum, Udbud af produktion og installation af specialdesignede møbler til publikumsarealer til Statens Naturhistoriske Museum. [ted:425220-2025](https://ted.europa.eu/en/notice/-/detail/425220-2025)
- **Saw** 2024-12-31: Danmarks Tekniske Universitet - DTU, Novo Nordisk Foundation grant 2024, DKK 10,992,480 (National Food Institute): [recruitment or personal grant; title withheld because it names a person] (NNF-2024-0087). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) within 540 days after the end of that year. Window closes 2026-06-24.  
  **Happened** 2025-04-08, 98 days later: Danmarks Tekniske Universitet - DTU, Udbud af rammeaftale om totalrådgivning. [ted:226838-2025](https://ted.europa.eu/en/notice/-/detail/226838-2025)
- **Saw** 2024-12-31: Aarhus Universitet, Novo Nordisk Foundation grant 2024, DKK 20,000,000 (Institute for Molecular Bioscience): Deciphering the role of circadian rhythms disruption on the pathophysiology of metabolic diseases (NNF-2024-0023). [source](https://novonordiskfonden.dk/en/grant-recipient/)  
  **Predicted** If a Danish university received a Novo Nordisk Foundation grant of DKK 10 million (EUR 1.34m) or more in a calendar year, expect that university to publish a competition for construction works or architectural and engineering services (CPV 45 or 71) within 540 days after the end of that year. Window closes 2026-06-24.  
  **Happened** 2025-02-14, 45 days later: Aarhus Universitet, Udbud af totalrådgivning - Rammeaftale. [ted:102153-2025](https://ted.europa.eu/en/notice/-/detail/102153-2025)

Signals with no tender (false alarms): 2023-12-31 Roskilde Universitet (NNF-2023-0021); 2024-12-31 IT-Universitetet i København (NNF-2024-0077).

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
