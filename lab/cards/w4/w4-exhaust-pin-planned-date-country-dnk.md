# PROVEN: TED prior notices with a planned date: DNK

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1129 in the file, 914 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 72%: 658 of 914 (95% interval 69% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 72%; n=914) |
| Baseline 2: matched organisations without the signal | 6.8% (195 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 2.16 (95% interval 1.95 to 2.39) |
| Lift over matched organisations | 10.50 (95% interval 8.24 to 13.38) |
| Lead time (signal to tender) | median 55.0 days; middle half 28.0 to 95.8; 73% at least 30 days ahead (n=658) |
| Real tenders in scope | 8097; caught 1763 (22%); missed 6334 |
| Of those in Viran's dataset | 276 in scope, 80 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 996 | 61% (611) | 17% (1349 of 8097) | 2.28 |
| balanced | 90 | 914 | 72% (658) | 22% (1763 of 8097) | 2.16 |
| wide | 270 | 775 | 79% (615) | 26% (2102 of 8097) | 1.75 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 914 scoreable signals (need 30)
- PASS **hit rate**: 72%, 95% interval 69% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.16 (95% interval 1.95 to 2.39) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.50 (95% interval 8.24 to 13.38) over a baseline of 6.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-09: before 69% (446 of 643), after 78% (212 of 271)

## Leakage
- Signals with any linked tender: 851. Tender on or before the signal (and none after): 8. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 37 (5.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1129.

## Out of time
- cut 2025-07-09: before 69% (446 of 643), after 78% (212 of 271). Holds.

## Organisations
- 285 organisations in the signals, 285 found as buyers in the corpus (172 exact name, 0 by name inside name, 0 by key words, 113 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-21: BIOFOS A/S, Denmark – Repair and maintenance services of tanks – Markedsdialog vedr. udbud af tankeftersyn og reservedele | planned date of the contract notice (BT-127): 2024-01-15 | notice type pin-only (707062-2023). [source](https://ted.europa.eu/en/notice/-/detail/707062-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-04-14.  
  **Happened** 2024-01-15, 55 days later: BIOFOS A/S, Udbud af tankeftersyn og reservedele. [ted:26996-2024](https://ted.europa.eu/en/notice/-/detail/26996-2024)
- **Saw** 2024-02-21: Danish Ministry of Defence Acquisition and Logistics Organisation, Denmark – Laboratory, optical and precision equipments (excl. glasses) – Civil GPS til Forsvaret | planned date of the contract notice (BT-127): 2024-05-01 | notice type pin-only (108115-2024). [source](https://ted.europa.eu/en/notice/-/detail/108115-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-07-30.  
  **Happened** 2024-03-05, 13 days later: Danish Ministry of Defence Acquisition and Logistics Organisation (DALO), Portable fuel test equipment. [ted:133652-2024](https://ted.europa.eu/en/notice/-/detail/133652-2024)
- **Saw** 2024-10-25: Region Syddanmark, Denmark – IT services: consulting, software development, Internet and support – Markedsdialog vedrørende anskaffelse, implementering og vedligeholdelse af billeddiagnostisk løsning til Region Syddanmark | planned date of the contract notice (BT-127): 2025-07-01 | notice type pin-only (648808-2024). [source](https://ted.europa.eu/en/notice/-/detail/648808-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-29.  
  **Happened** 2025-04-09, 166 days later: Region Syddanmark, Indkøb af AI Mammografiløsning til Region Syddanmark og Region Midtjylland. [ted:230140-2025](https://ted.europa.eu/en/notice/-/detail/230140-2025)
- **Saw** 2025-06-05: Viborg Kommune, Denmark – Sewage, refuse, cleaning and environmental services – Rengøringsservice - Viborg Kommune | planned date of the contract notice (BT-127): 2025-08-22 | notice type pin-only (362986-2025). [source](https://ted.europa.eu/en/notice/-/detail/362986-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-11-20.  
  **Happened** 2025-09-08, 95 days later: Viborg Kommune, Rengøringsservice - Viborg Kommune. [ted:585237-2025](https://ted.europa.eu/en/notice/-/detail/585237-2025)
- **Saw** 2026-02-18: DSB, Denmark – Repair and maintenance services – Markedsdialog vedr. udbud af Byg&Tek | planned date of the contract notice (BT-127): 2026-03-13 | notice type pin-only (115058-2026). [source](https://ted.europa.eu/en/notice/-/detail/115058-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-11.  
  **Happened** 2026-03-18, 28 days later: DSB, EU-udbud Rengøringsmaskiner med serviceaftaler (1). [ted:188804-2026](https://ted.europa.eu/en/notice/-/detail/188804-2026)

Signals with no tender (false alarms): 2023-10-25 Faaborg-Midtfyn Kommune (650057-2023); 2024-06-17 Envafors A/S (356272-2024); 2025-04-11 Københavns Kommune - Økonomiforvaltningen (237199-2025).
Tenders with no signal (misses): [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:825005-2026](https://ted.europa.eu/en/notice/-/detail/825005-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
