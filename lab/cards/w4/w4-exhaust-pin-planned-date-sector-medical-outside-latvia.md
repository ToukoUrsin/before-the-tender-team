# PARTIAL: TED prior notices with a planned date: medical, all countries but Latvia

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.32 (95% interval 1.27 to 1.37) over a baseline of 61%; need 1.5 with the lower end above 1.2); fails: lead time (median 29.0 days (need 30))

| | |
|---|---|
| Signals | 2524 in the file, 2104 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 81%: 1699 of 2104 (95% interval 79% to 82%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 81%; n=2104) |
| Baseline 2: matched organisations without the signal | 23% (1173 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.32 (95% interval 1.27 to 1.37) |
| Lift over matched organisations | 3.58 (95% interval 3.29 to 3.88) |
| Lead time (signal to tender) | median 29.0 days; middle half 8.0 to 71.0; 50% at least 30 days ahead (n=1699) |
| Real tenders in scope | 59071; caught 4859 (8.2%); missed 54212 |
| Of those in Viran's dataset | 1519 in scope, 200 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2250 | 72% (1621) | 6.6% (3879 of 59071) | 1.35 |
| balanced | 90 | 2104 | 81% (1699) | 8.2% (4859 of 59071) | 1.32 |
| wide | 270 | 1744 | 88% (1529) | 10% (6047 of 59071) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2104 scoreable signals (need 30)
- PASS **hit rate**: 81%, 95% interval 79% to 82% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.32 (95% interval 1.27 to 1.37) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.58 (95% interval 3.29 to 3.88) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 29.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-27: before 80% (1177 of 1475), after 83% (522 of 629)

## Leakage
- Signals with any linked tender: 2111. Tender on or before the signal (and none after): 30. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 346 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2524.

## Out of time
- cut 2025-08-27: before 80% (1177 of 1475), after 83% (522 of 629). Holds.

## Organisations
- 417 organisations in the signals, 417 found as buyers in the corpus (196 exact name, 1 by name inside name, 0 by key words, 220 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-25: SYKEHUSINNKJØP HF, Norway – Pharmaceutical products – Prior information notice: 2703 Infusion and flushing fluids. | planned date of the contract notice (BT-127): 2025-10-07 | notice type pin-only (266591-2025). [source](https://ted.europa.eu/en/notice/-/detail/266591-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-01-05.  
  **Happened** 2025-08-27, 124 days later: SYKEHUSINNKJØP HF, 2606b TNF BIO non bio-corresponding competition. [ted:558953-2025](https://ted.europa.eu/en/notice/-/detail/558953-2025)
- **Saw** 2025-06-17: SYKEHUSINNKJØP HF, Norway – Medical consumables – Prior information notice - Urological products for the health authorities in Helse Midt-Norway | planned date of the contract notice (BT-127): 2025-09-19 | notice type pin-only (388635-2025). [source](https://ted.europa.eu/en/notice/-/detail/388635-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-18.  
  **Happened** 2025-06-25, 8 days later: SYKEHUSINNKJØP HF, Gypsum, orthosis and crutches for the health authorities in Norway. [ted:410416-2025](https://ted.europa.eu/en/notice/-/detail/410416-2025)
- **Saw** 2025-06-24: Aarhus Kommune, Denmark – Parts and accessories for hearing aids – Høretekniske hjælpemidler til KomUdbud | planned date of the contract notice (BT-127): 2025-08-18 | notice type pin-only (404377-2025). [source](https://ted.europa.eu/en/notice/-/detail/404377-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-11-16.  
  **Happened** 2025-09-03, 71 days later: Aarhus Kommune, Høretekniske hjælpemidler til KomUdbud. [ted:573284-2025](https://ted.europa.eu/en/notice/-/detail/573284-2025)
- **Saw** 2025-09-12: SYKEHUSINNKJØP HF, Norway – Medical consumables – Market information: Nutrition probes for premature and future children. | planned date of the contract notice (BT-127): 2025-11-01 | notice type pin-only (596835-2025). [source](https://ted.europa.eu/en/notice/-/detail/596835-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-01-30.  
  **Happened** 2025-09-15, 3 days later: SYKEHUSINNKJØP HF, Invasive pressure set for the hospitals in Helse Midt-Norway. [ted:601269-2025](https://ted.europa.eu/en/notice/-/detail/601269-2025)
- **Saw** 2026-05-27: Azienda sanitaria universitaria integrata del Trentino, Italy – Miscellaneous medical devices and products – AVVISO ESPLORATIVO PER MANIFESTAZIONE DI INTERESSE - Materiale consumabile per ventilatori polmonari con tecnologia Nava Servo-n | planned date of the contract notice (BT-127): 2026-06-17 | notice type pin-only (360196-2026). [source](https://ted.europa.eu/en/notice/-/detail/360196-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-09-15.  
  **Happened** 2026-06-25, 29 days later: Azienda sanitaria universitaria integrata del Trentino, DM Anestesia, Terapia Intensiva e Rianimazion. [ted:438388-2026](https://ted.europa.eu/en/notice/-/detail/438388-2026)

Signals with no tender (false alarms): 2023-10-11 Erasmus MC (615714-2023); 2024-09-09 Havelland Kliniken GmbH (538075-2024); 2025-05-27 Tirol Kliniken GmbH (340847-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824643-2026](https://ted.europa.eu/en/notice/-/detail/824643-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
