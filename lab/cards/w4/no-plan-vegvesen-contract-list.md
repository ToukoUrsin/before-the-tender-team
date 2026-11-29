# PROVEN: Norway: Statens vegvesen list of contracts to be advertised in the year (January press release)

**Idea.** Every January the Norwegian Public Roads Administration presents the construction contracts it will advertise that year: project, description, value band.
**Rule.** If a contract is on the January list of Statens vegvesen, expect a TED contract notice from Statens vegvesen naming the same place or project within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Statens vegvesen yearly list of contracts to be advertised: press release of 14 Jan 2025 (NTB Kommunikasjon) and the trade-press report of the market day of 16 Jan 2024 (TU.no)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 37 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 16 of 37 (95% interval 29% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.0% (organisation level; after the signal: 43%; n=37) |
| Baseline 2: matched organisations without the signal | 1.1% (5 control organisations) |
| Same organisations, same length of time just before the signal | 8.1% |
| Lift over random days | 4.76 (95% interval 1.64 to 13.84) |
| Lift over matched organisations | 18.33 (95% interval 2.31 to 145.79) |
| Lead time (signal to tender) | median 148.0 days; middle half 103.2 to 261.2; 94% at least 30 days ahead (n=16) |
| Real tenders in scope | 424; caught 27 (6.4%); missed 397 |
| Of those in Viran's dataset | 36 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 37 | 27% (10) | 3.1% (13 of 424) | 4.11 |
| balanced | 365 | 37 | 43% (16) | 6.4% (27 of 424) | 4.76 |
| wide | 540 | 37 | 46% (17) | 6.4% (27 of 424) | 3.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 29% to 59% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.76 (95% interval 1.64 to 13.84) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.33 (95% interval 2.31 to 145.79) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 148.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-16: before 50% (6 of 12), after 40% (10 of 25)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-16: before 50% (6 of 12), after 40% (10 of 25). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-16: Statens vegvesen, E134 Seljestad-Røldal | about 3.2 bn NOK | planned in 2024 (SVV-2024-03). [source](https://www.tu.no/samferdsel/vegvesenet-lyser-ut-disse-nye-veikontraktene-i-ar-relativt-labert-na/2175070)  
  **Predicted** If a contract is on the January list of Statens vegvesen, expect a TED contract notice from Statens vegvesen naming the same place or project within 365 days. Window closes 2025-01-15.  
  **Happened** 2024-06-06, 142 days later: Statens vegvesen, Project: E134 Vågslid-Seljestad - Lot: E134 Røldal-Seljestad. [ted:335544-2024](https://ted.europa.eu/en/notice/-/detail/335544-2024)
- **Saw** 2024-01-16: Statens vegvesen, Riksvei 22 Hafslund-Dondern | 300-500 mill NOK | planned in 2024 (SVV-2024-05). [source](https://www.tu.no/samferdsel/vegvesenet-lyser-ut-disse-nye-veikontraktene-i-ar-relativt-labert-na/2175070)  
  **Predicted** If a contract is on the January list of Statens vegvesen, expect a TED contract notice from Statens vegvesen naming the same place or project within 365 days. Window closes 2025-01-15.  
  **Happened** 2024-04-26, 101 days later: Statens vegvesen, National road 22 Hafslund - Dondern. [ted:249650-2024](https://ted.europa.eu/en/notice/-/detail/249650-2024)
- **Saw** 2025-01-14: Statens vegvesen, Rogfast Elektro | Elektro- og automasjonsentreprise for E39 Rogfast. | 700 - 1 000 mill (SVV-2025-21). [source](https://kommunikasjon.ntb.no/pressemelding/18385158/her-er-kontraktene-vegvesenet-lyser-ut-i-2025?publisherId=17847490&lang=no)  
  **Predicted** If a contract is on the January list of Statens vegvesen, expect a TED contract notice from Statens vegvesen naming the same place or project within 365 days. Window closes 2026-01-14.  
  **Happened** 2025-10-01, 260 days later: Statens vegvesen, E39 Rogfast - E07 Electro and automation system. [ted:641917-2025](https://ted.europa.eu/en/notice/-/detail/641917-2025)
- **Saw** 2025-01-14: Statens vegvesen, Gangbru Naustøyna-Storehagen |  | 1-100 mill (SVV-2025-25). [source](https://kommunikasjon.ntb.no/pressemelding/18385158/her-er-kontraktene-vegvesenet-lyser-ut-i-2025?publisherId=17847490&lang=no)  
  **Predicted** If a contract is on the January list of Statens vegvesen, expect a TED contract notice from Statens vegvesen naming the same place or project within 365 days. Window closes 2026-01-14.  
  **Happened** 2025-03-06, 51 days later: Statens vegvesen, Kv. Bridge for walking - and cycling Naustøyna - Storehagen, project no. 8. [ted:146976-2025](https://ted.europa.eu/en/notice/-/detail/146976-2025)
- **Saw** 2025-01-14: Statens vegvesen, TOG - Lærdal | Lærdalstunnelen skal oppgraderast iht tunnelsikkerheitsforskrifta. | > 1 MRD (SVV-2025-22). [source](https://kommunikasjon.ntb.no/pressemelding/18385158/her-er-kontraktene-vegvesenet-lyser-ut-i-2025?publisherId=17847490&lang=no)  
  **Predicted** If a contract is on the January list of Statens vegvesen, expect a TED contract notice from Statens vegvesen naming the same place or project within 365 days. Window closes 2026-01-14.  
  **Happened** 2025-10-13, 272 days later: Statens vegvesen, E16 Lærdals tunnel – upgrading of tunnels. [ted:670450-2025](https://ted.europa.eu/en/notice/-/detail/670450-2025)

Signals with no tender (false alarms): 2025-01-14 Statens vegvesen (SVV-2025-01); 2025-01-14 Statens vegvesen (SVV-2025-11); 2025-01-14 Statens vegvesen (SVV-2025-23).
Tenders with no signal (misses): [ted:825348-2026](https://ted.europa.eu/en/notice/-/detail/825348-2026) 2026-11-27; [ted:825598-2026](https://ted.europa.eu/en/notice/-/detail/825598-2026) 2026-11-27; [ted:825750-2026](https://ted.europa.eu/en/notice/-/detail/825750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
