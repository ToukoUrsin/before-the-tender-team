# PARTIAL: Denmark: Complaints Board annuls an award or declares the contract ineffective

**Idea.** When the Danish Complaints Board annuls the award or voids the contract, the buyer has to buy again.
**Rule.** If Klagenævnet for Udbud annuls a Danish buyer's award decision or declares the contract ineffective, expect a new call on TED from the same buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Klagenævnet for Udbud (Danish Complaints Board for Public Procurement), published rulings

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.02 (95% interval 0.44 to 2.37) over a baseline of 21%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.02 to 284.22) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-04: before 23% (6 of 26), after 18% (2 of 11))

| | |
|---|---|
| Signals | 40 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 8 of 37 (95% interval 11% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 22%; n=37) |
| Baseline 2: matched organisations without the signal | 0% (107 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.02 (95% interval 0.44 to 2.37) |
| Lift over matched organisations | 17.00 (95% interval 1.02 to 284.22) |
| Lead time (signal to tender) | median 102.5 days; middle half 49.0 to 144.0; 88% at least 30 days ahead (n=8) |
| Real tenders in scope | 4474; caught 22 (0.5%); missed 4452 |
| Of those in Viran's dataset | 142 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 39 | 21% (8) | 0.2% (11 of 4474) | 2.09 |
| balanced | 365 | 37 | 22% (8) | 0.5% (22 of 4474) | 1.02 |
| wide | 540 | 35 | 26% (9) | 0.6% (25 of 4474) | 0.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 11% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.44 to 2.37) over a baseline of 21%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.02 to 284.22) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 102.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-04: before 23% (6 of 26), after 18% (2 of 11)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-04: before 23% (6 of 26), after 18% (2 of 11). Does not hold.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (17 exact name, 6 by name inside name, 1 by key words, 12 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-09: Region Nordjylland og Region Syddanmark, award annulled, defect in the tender documents or procedure: le- vering af sonderemedier til hjemmepatienter og institutioner (KLFU 19/06361). [source](https://klfu.naevneneshus.dk/afgoerelse/c9f1ddab-f991-4918-8f81-c5f4cec1cdf2)  
  **Predicted** If Klagenævnet for Udbud annuls a Danish buyer's award decision or declares the contract ineffective, expect a new call on TED from the same buyer for the same object within 365 days. Window closes 2022-11-09.  
  **Happened** 2022-02-02, 85 days later: Region Nordjylland, Sonderemedier til hjemmepatienter og institutioner. [ted:56830-2022](https://ted.europa.eu/en/notice/-/detail/56830-2022)
- **Saw** 2021-12-15: Region Midtjylland, Region Hovedstaden, Region Nordjylland og Region Sjælland, award annulled, defect in the evaluation: indkøb af ambulancekøretøjer mv (KLFU 21/01896). [source](https://klfu.naevneneshus.dk/afgoerelse/e549675c-ee82-4024-8d8b-59d881c7029a)  
  **Predicted** If Klagenævnet for Udbud annuls a Danish buyer's award decision or declares the contract ineffective, expect a new call on TED from the same buyer for the same object within 365 days. Window closes 2022-12-15.  
  **Happened** 2022-04-29, 135 days later: Region Sjælland, Ambulancekøretøjer, specialambulancekøretøjer og køretøjer til liggende patienttransport. [ted:223957-2022](https://ted.europa.eu/en/notice/-/detail/223957-2022)
- **Saw** 2022-06-01: Arbejdstilsynet, award annulled, defect in the evaluation: Rammeaftale om udvikling, vedligeholdelse, applikationsdrift og rådgivning ifm. Arbejdstilsynets fagsystemer (KLFU 22/01867). [source](https://klfu.naevneneshus.dk/afgoerelse/3c7071d8-e07c-4537-b621-775d2182f296)  
  **Predicted** If Klagenævnet for Udbud annuls a Danish buyer's award decision or declares the contract ineffective, expect a new call on TED from the same buyer for the same object within 365 days. Window closes 2023-06-01.  
  **Happened** 2022-07-08, 37 days later: Arbejdstilsynet, Rammeaftale om udvikling, vedligeholdelse, applikationsdrift og rådgivning i forbindelse med Arbejdstilsynets fagsystemer. [ted:369530-2022](https://ted.europa.eu/en/notice/-/detail/369530-2022)
- **Saw** 2023-05-15: Staten og Kommunernes Indkøbsservice A/S, award annulled, defect in the tender documents or procedure: 50.40 Computere og it-tilbehør (KLFU 22/14577). [source](https://klfu.naevneneshus.dk/afgoerelse/c0ec0c1e-0017-4dd4-bf3a-b1ff8986800c)  
  **Predicted** If Klagenævnet for Udbud annuls a Danish buyer's award decision or declares the contract ineffective, expect a new call on TED from the same buyer for the same object within 365 days. Window closes 2024-05-14.  
  **Happened** 2023-11-02, 171 days later: Staten og Kommunernes Indkøbsservice A/S, 50.40 Computere og it-tilbehør (2024). [ted:666267-2023](https://ted.europa.eu/en/notice/-/detail/666267-2023)
- **Saw** 2025-02-27: Odsherred Kommune, award annulled, defect in the evaluation: Transport af affald fra genbrugsstationer i Odsherred Kommune (KLFU 24/09713). [source](https://klfu.naevneneshus.dk/afgoerelse/b62f8896-56dd-4efa-9f1d-3b24d88cfd51)  
  **Predicted** If Klagenævnet for Udbud annuls a Danish buyer's award decision or declares the contract ineffective, expect a new call on TED from the same buyer for the same object within 365 days. Window closes 2026-02-27.  
  **Happened** 2025-03-13, 14 days later: ARGO I/S, Neddeling og afsætning af A4 træ fra ARGO og Odsherred Kommunes genbrugspladser. [ted:162925-2025](https://ted.europa.eu/en/notice/-/detail/162925-2025)

Signals with no tender (false alarms): 2023-01-10 Høje-Taastrup Kommune, Brøndby Kommune, Køge Kommune og Odsherred Kommune (Indbragt for domstolene) (KLFU 22/14580); 2023-12-04 Hørsholm Kommune (KLFU 23/03579); 2023-06-21 Alabu Bolig (KLFU 22/06575).
Tenders with no signal (misses): [ted:825400-2026](https://ted.europa.eu/en/notice/-/detail/825400-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27; [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
