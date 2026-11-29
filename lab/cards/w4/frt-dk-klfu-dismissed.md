# DEAD: Denmark: Complaints Board dismisses the complaint or finds a violation without annulment (control class)

**Idea.** Control: the award stands.
**Rule.** If Klagenævnet for Udbud does not annul the award (complaint dismissed, or a violation found without annulment), a new call from the same buyer for the same object within 365 days is not expected (control class).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Klagenævnet for Udbud (Danish Complaints Board for Public Procurement), published rulings

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.47, interval 0.25 to 0.87, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 134 in the file, 102 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 12 of 102 (95% interval 6.9% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 12%; n=102) |
| Baseline 2: matched organisations without the signal | 2.0% (174 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 0.47 (95% interval 0.25 to 0.87) |
| Lift over matched organisations | 5.00 (95% interval 1.32 to 18.91) |
| Lead time (signal to tender) | median 158.0 days; middle half 64.2 to 276.8; 92% at least 30 days ahead (n=12) |
| Real tenders in scope | 8610; caught 28 (0.3%); missed 8582 |
| Of those in Viran's dataset | 184 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 121 | 5.8% (7) | 0.2% (17 of 8610) | 0.44 |
| balanced | 365 | 102 | 12% (12) | 0.3% (28 of 8610) | 0.47 |
| wide | 540 | 90 | 14% (13) | 0.4% (32 of 8610) | 0.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 102 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 6.9% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.47 (95% interval 0.25 to 0.87) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.00 (95% interval 1.32 to 18.91) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 158.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-05-14: before 14% (10 of 71), after 6.5% (2 of 31)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-14: before 14% (10 of 71), after 6.5% (2 of 31). Does not hold.

## Organisations
- 99 organisations in the signals, 98 found as buyers in the corpus (41 exact name, 20 by name inside name, 2 by key words, 35 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-19: Region Hovedstaden og Region Midtjylland, violation found, no annulment: arbejdsbeklædning til akutbe- redskabet (KLFU 20/14198). [source](https://klfu.naevneneshus.dk/afgoerelse/9af3032d-b556-473d-abf6-5e9b2d7fd6f2)  
  **Predicted** If Klagenævnet for Udbud does not annul the award (complaint dismissed, or a violation found without annulment), a new call from the same buyer for the same object within 365 days is not expected (control class). Window closes 2022-04-19.  
  **Happened** 2021-06-02, 44 days later: Region Midtjylland, Udbud af uniformer til præhospitalet. [ted:275753-2021](https://ted.europa.eu/en/notice/-/detail/275753-2021)
- **Saw** 2021-12-02: Jammerbugt Kommune, complaint dismissed: Kommunal rottebekæmpelse - Jammerbugt Kommune (KLFU 21/04501). [source](https://klfu.naevneneshus.dk/afgoerelse/0fff5522-c34c-4499-b234-38ea698790b3)  
  **Predicted** If Klagenævnet for Udbud does not annul the award (complaint dismissed, or a violation found without annulment), a new call from the same buyer for the same object within 365 days is not expected (control class). Window closes 2022-12-02.  
  **Happened** 2022-09-28, 300 days later: Norddjurs Kommune, Levering af Rottebekæmpelse  til Rebild, Mariagerfjord, Norddjurs og Viborg Kommuner,  under Jysk Fællesindkøb. [ted:529683-2022](https://ted.europa.eu/en/notice/-/detail/529683-2022)
- **Saw** 2022-09-28: DR, complaint dismissed: ”Service, Operation and Maintenance of DR FM/AM/DAB Broadcasting Networks including related Site Infrastructure Support” (KLFU 22/02442). [source](https://klfu.naevneneshus.dk/afgoerelse/4c6b7c4c-e91a-4b51-95de-d0756613875f)  
  **Predicted** If Klagenævnet for Udbud does not annul the award (complaint dismissed, or a violation found without annulment), a new call from the same buyer for the same object within 365 days is not expected (control class). Window closes 2023-09-28.  
  **Happened** 2022-11-04, 37 days later: DR, Quality of Experience (QoE) Solution including related services. [ted:611349-2022](https://ted.europa.eu/en/notice/-/detail/611349-2022)
- **Saw** 2023-02-07: Nexel A/S, complaint dismissed: indkøb af kabelskabe (type 1 kabelskabe og type 2 kabelskabe) (KLFU 22/14551). [source](https://klfu.naevneneshus.dk/afgoerelse/d299fec4-0190-44c6-bf46-626a41b6ce2f)  
  **Predicted** If Klagenævnet for Udbud does not annul the award (complaint dismissed, or a violation found without annulment), a new call from the same buyer for the same object within 365 days is not expected (control class). Window closes 2024-02-07.  
  **Happened** 2023-11-03, 269 days later: Nexel A/S, Dynamisk indkøbssystem - Anskaffelse af elektrikerydelser inden for 0,4 kV og 10 kV elforsyningsarbejde. [ted:670730-2023](https://ted.europa.eu/en/notice/-/detail/670730-2023)
- **Saw** 2023-05-03: Vejle Kommune, complaint dismissed: Rengøringsservice - Vejle Kommune (KLFU 22/14557). [source](https://klfu.naevneneshus.dk/afgoerelse/abda5f16-03d6-4df1-8e89-c2cc1c1f9c88)  
  **Predicted** If Klagenævnet for Udbud does not annul the award (complaint dismissed, or a violation found without annulment), a new call from the same buyer for the same object within 365 days is not expected (control class). Window closes 2024-05-02.  
  **Happened** 2023-08-16, 105 days later: Vejle Kommune, Levering af fødevarer til Vejle Kommune. [ted:499152-2023](https://ted.europa.eu/en/notice/-/detail/499152-2023)

Signals with no tender (false alarms): 2025-07-16 Skatteforvaltningen (KLFU 25/05371); 2024-03-08 Staten- og Kommunernes Indkøbsservice (SKI) (KLFU 24/01634); 2022-06-23 Udenrigsministeriet (KLFU 22/03178).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825400-2026](https://ted.europa.eu/en/notice/-/detail/825400-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
