# PARTIAL: Poland, September 2024 flood: local government named in the state-of-disaster regulation, competitive tender naming the flood in TED

**Idea.** The government regulation names the counties and towns under the state of natural disaster; their reconstruction tenders should follow.
**Rule.** If a county or town is named in the state-of-disaster regulation, expect a competitive notice from it in TED that names the flood within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Rozporządzenie Rady Ministrów of 16 September 2024 introducing the state of natural disaster, with its amendments of 17, 20, 21 and 25 September 2024 (Dziennik Ustaw 2024 poz. 1365, 1380, 1392, 1394, 1412)

**Verdict: PARTIAL.** fails: hit rate (5.1%, 95% interval 1.4% to 17% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 5.00 (95% interval 0.25 to 100.89) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.13 (95% interval 0.04 to 0.45) over a baseline of 48%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 39 in the file, 39 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.1%: 2 of 39 (95% interval 1.4% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 5.1%; n=39) |
| Baseline 2: matched organisations without the signal | 48% (20 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 5.00 (95% interval 0.25 to 100.89) |
| Lift over matched organisations | 0.13 (95% interval 0.04 to 0.45) |
| Lead time (signal to tender) | median 497.5 days; middle half 389.2 to 605.8; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 5; caught 3 (60%); missed 2 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 39 | 2.6% (1) | 40% (2 of 5) | 3.00 |
| balanced | 730 | 39 | 5.1% (2) | 60% (3 of 5) | 5.00 |
| wide | 800 | 24 | 4.2% (1) | 100% (5 of 5) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 39 scoreable signals (need 30)
- FAIL **hit rate**: 5.1%, 95% interval 1.4% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.00 (95% interval 0.25 to 100.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.13 (95% interval 0.04 to 0.45) over a baseline of 48%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 497.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-20: before 3.6% (1 of 28), after 9.1% (1 of 11)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-20: before 3.6% (1 of 28), after 9.1% (1 of 11). Holds.

## Organisations
- 39 organisations in the signals, 39 found as buyers in the corpus (37 exact name, 2 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-16: Miasto Jelenia Góra, State of natural disaster (flood of September 2024): Jelenia Góra (Dz.U. 2024 poz. 1365). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001365)  
  **Predicted** If a county or town is named in the state-of-disaster regulation, expect a competitive notice from it in TED that names the flood within 730 days. Window closes 2026-09-16.  
  **Happened** 2025-06-24, 281 days later: Miasto Jelenia Góra, USUWANIE SKUTKÓW POWODZI W MIEŚCIE JELENIA GÓRA POPRZEZ UDROŻNIENIE I ODMULENIE KANALIZACJI DESZCZOWEJ WRAZ Z SEPARATORAMI SUBSTANCJI ROPOPOCHODNYCH I OSADNIKAMI. [ted:402420-2025](https://ted.europa.eu/en/notice/-/detail/402420-2025)
- **Saw** 2024-09-25: Urząd Miasta Legnica, State of natural disaster (flood of September 2024): Legnica (Dz.U. 2024 poz. 1412). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001412)  
  **Predicted** If a county or town is named in the state-of-disaster regulation, expect a competitive notice from it in TED that names the flood within 730 days. Window closes 2026-09-25.  
  **Happened** 2026-09-09, 714 days later: Urząd Miasta Legnica, Poprawa efektywności energetycznej wybranych budynków użyteczności publicznej w Legnicy uszkodzonych w wyniku powodzi. [ted:620877-2026](https://ted.europa.eu/en/notice/-/detail/620877-2026)

Signals with no tender (false alarms): 2024-09-16 Powiat Kamiennogórski; 2024-09-16 Powiat Raciborski; 2024-09-21 Powiat Zgorzelecki.
Tenders with no signal (misses): [ted:823685-2026](https://ted.europa.eu/en/notice/-/detail/823685-2026) 2026-11-26; [ted:784755-2026](https://ted.europa.eu/en/notice/-/detail/784755-2026) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
