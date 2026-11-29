# PARTIAL: Denmark: Complaints Board (Klagenævnet for Udbud) annuls a procurement award

**Idea.** Sister of market-court-annulments: when the Danish Complaints Board annuls an award or voids the contract, the buyer has to run the purchase again.
**Rule.** If the Danish Complaints Board annuls a Danish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Klagenævnet for Udbud (Danish Complaints Board for Public Procurement), published rulings

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.14 (95% interval 0.69 to 1.86) over a baseline of 43%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-01-15: before 46% (12 of 26), after 55% (6 of 11))

| | |
|---|---|
| Signals | 39 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 18 of 37 (95% interval 33% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 49%; n=37) |
| Baseline 2: matched organisations without the signal | 15% (108 control organisations) |
| Same organisations, same length of time just before the signal | 51% |
| Lift over random days | 1.14 (95% interval 0.69 to 1.86) |
| Lift over matched organisations | 3.14 (95% interval 1.39 to 7.05) |
| Lead time (signal to tender) | median 60.0 days; middle half 28.8 to 125.8; 72% at least 30 days ahead (n=18) |
| Real tenders in scope | 4323; caught 140 (3.2%); missed 4183 |
| Of those in Viran's dataset | 141 in scope, 5 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 38 | 37% (14) | 1.6% (67 of 4323) | 1.07 |
| balanced | 240 | 37 | 49% (18) | 3.2% (140 of 4323) | 1.14 |
| wide | 365 | 36 | 53% (19) | 4.8% (206 of 4323) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 33% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.69 to 1.86) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.14 (95% interval 1.39 to 7.05) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-15: before 46% (12 of 26), after 55% (6 of 11)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-15: before 46% (12 of 26), after 55% (6 of 11). Does not hold.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (16 exact name, 6 by name inside name, 1 by key words, 12 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-24: Fyns Almennyttige Boligselskab (Indbragt for domstolene), Annulled: flytteydelser i forbindelse med helhedsplaner for en række af boligselskabets afdelinger (KLFU 20/13321). [source](https://klfu.naevneneshus.dk/afgoerelse/2af5b734-a85e-4c3b-8d51-1e5df1a4e482)  
  **Predicted** If the Danish Complaints Board annuls a Danish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-10-22.  
  **Happened** 2022-03-22, 26 days later: Fyns Almennyttige Boligselskab, Fyns Almennyttige Boligselskab - Forsikringsudbud. [ted:149603-2022](https://ted.europa.eu/en/notice/-/detail/149603-2022)
- **Saw** 2022-05-09: Øresundsbro Konsortiet I/S, Annulled: Beläggningsarbete (KLFU 21/13160). [source](https://klfu.naevneneshus.dk/afgoerelse/dcd350cb-6842-483d-865a-50a1b60e2689)  
  **Predicted** If the Danish Complaints Board annuls a Danish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-01-04.  
  **Happened** 2022-11-09, 184 days later: Øresundsbro Konsortiet, Beläggningsarbete 2022. [ted:620299-2022](https://ted.europa.eu/en/notice/-/detail/620299-2022)
- **Saw** 2023-03-23: Aalborg Universitet, Annulled: inventar (inkl. kontorinventar), boligudstyr, husholdningsapparater (ekskl. belysning) og rengøringsmidler (KLFU 22/14588). [source](https://klfu.naevneneshus.dk/afgoerelse/00f76886-e327-4a73-bf58-36da266714ec)  
  **Predicted** If the Danish Complaints Board annuls a Danish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2023-11-18.  
  **Happened** 2023-05-19, 57 days later: Aalborg Universitet, Indkøb af forbrugsartikler. [ted:300368-2023](https://ted.europa.eu/en/notice/-/detail/300368-2023)
- **Saw** 2025-02-27: Odsherred Kommune, Annulled: Transport af affald fra genbrugsstationer i Odsherred Kommune (KLFU 24/09713). [source](https://klfu.naevneneshus.dk/afgoerelse/b62f8896-56dd-4efa-9f1d-3b24d88cfd51)  
  **Predicted** If the Danish Complaints Board annuls a Danish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2025-10-25.  
  **Happened** 2025-03-06, 7 days later: Ringsted Kommune, Produktion og udbringning af mad til visiterede borgere i privat bolig. [ted:146117-2025](https://ted.europa.eu/en/notice/-/detail/146117-2025)
- **Saw** 2025-03-27: Gribskov Genbrug og Ressourcer A/S, Annulled: Udbud af indsamling af dagrenovation i Gribskov Kommune (KLFU 24/08376). [source](https://klfu.naevneneshus.dk/afgoerelse/62528c17-446a-4286-b93f-56c9cbc05377)  
  **Predicted** If the Danish Complaints Board annuls a Danish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2025-11-22.  
  **Happened** 2025-07-03, 98 days later: Gribskov Genbrug og Ressourcer A/S, Indkøb og levering af specialhejselads containere til Gribskov Genbrug og Ressourcer A/S. [ted:431398-2025](https://ted.europa.eu/en/notice/-/detail/431398-2025)

Signals with no tender (false alarms): 2021-09-09 Herning Kommune (KLFU 21/05348); 2022-09-26 Region Hovedstaden (KLFU 22/04951); 2023-09-28 Esbjerg Kommune (KLFU 22/14549).
Tenders with no signal (misses): [ted:825400-2026](https://ted.europa.eu/en/notice/-/detail/825400-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27; [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
