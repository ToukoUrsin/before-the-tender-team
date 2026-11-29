# DEAD: Sweden: a public body advertises for a procurement officer

**Idea.** A body that hires a procurement officer is about to run more tenders.
**Rule.** If a Swedish public body advertises a procurement post, expect a call for tenders from the same body within 180 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Arbetsförmedlingen / JobTech open archive of all Platsbanken job adverts (CC0)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.98 to 1.02, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 94% of random days are followed by one inside the window, so the best possible lift is 1.07 and the measured one is 1.00

| | |
|---|---|
| Signals | 1606 in the file, 1500 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 93%: 1400 of 1500 (95% interval 92% to 94%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 93%; n=1500) |
| Baseline 2: matched organisations without the signal | 82% (368 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.00 (95% interval 0.98 to 1.02) |
| Lift over matched organisations | 1.14 (95% interval 1.11 to 1.17) |
| Lead time (signal to tender) | median 10.0 days; middle half 4.0 to 28.0; 24% at least 30 days ahead (n=1400) |
| Real tenders in scope | 40133; caught 24068 (60%); missed 16065 |
| Of those in Viran's dataset | 661 in scope, 418 caught |

## What to tune: how long we wait for a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1571 | 88% (1387) | 41% (16470 of 40133) | 1.01 |
| balanced | 180 | 1500 | 93% (1400) | 60% (24068 of 40133) | 1.00 |
| wide | 365 | 1314 | 97% (1275) | 78% (31217 of 40133) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1500 scoreable signals (need 30)
- PASS **hit rate**: 93%, 95% interval 92% to 94% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.98 to 1.02) over a baseline of 94%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.14 (95% interval 1.11 to 1.17) over a baseline of 82%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 10.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-10: before 94% (983 of 1050), after 93% (417 of 450)

## Leakage
- Signals with any linked tender: 1552. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 553 (40%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-10: before 94% (983 of 1050), after 93% (417 of 450). Does not hold.

## Organisations
- 385 organisations in the signals, 384 found as buyers in the corpus (72 exact name, 1 by name inside name, 4 by key words, 307 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-02: Danderyds kommun, Job advert: Entreprenadupphandlare till Danderyds kommun (1CB15081E411A69A789FAFCD3E65EFA406E529BB). [source](https://historical.api.jobtechdev.se/ad/1cb15081e411a69a789fafcd3e65efa406e529bb)  
  **Predicted** If a Swedish public body advertises a procurement post, expect a call for tenders from the same body within 180 days. Window closes 2023-01-29.  
  **Happened** 2022-10-04, 63 days later: Danderyds kommun, Tekniska konsulter Brandkonsult. [ted:541170-2022](https://ted.europa.eu/en/notice/-/detail/541170-2022)
- **Saw** 2022-09-30: Lunds kommun, Job advert: Entreprenadupphandlare (2FD46385B242E8B1D645D1A0455C64B7751B5C62). [source](https://historical.api.jobtechdev.se/ad/2fd46385b242e8b1d645d1a0455c64b7751b5c62)  
  **Predicted** If a Swedish public body advertises a procurement post, expect a call for tenders from the same body within 180 days. Window closes 2023-03-29.  
  **Happened** 2022-10-04, 4 days later: Lunds kommun, Hyrmaskintjänster. [ted:540921-2022](https://ted.europa.eu/en/notice/-/detail/540921-2022)
- **Saw** 2024-08-13: REGION STOCKHOLM, Job advert: Inköpare till Karolinska Universitetssjukhuset (4F45E70A9FB43AB8EEFC6FEF94829C4E498AA8CC). [source](https://historical.api.jobtechdev.se/ad/4f45e70a9fb43ab8eefc6fef94829c4e498aa8cc)  
  **Predicted** If a Swedish public body advertises a procurement post, expect a call for tenders from the same body within 180 days. Window closes 2025-02-09.  
  **Happened** 2024-08-23, 10 days later: Region Stockholm - Serviceförvaltningen, Husgerådsartiklar 2025, SLL720. [ted:507027-2024](https://ted.europa.eu/en/notice/-/detail/507027-2024)
- **Saw** 2025-01-23: Statens Institutionsstyrelse, Job advert: Upphandlingsjurist till Statens institutionsstyrelse (EA3833B5A9B330F46493D43C27687D8E0181B92C). [source](https://historical.api.jobtechdev.se/ad/ea3833b5a9b330f46493d43c27687d8e0181b92c)  
  **Predicted** If a Swedish public body advertises a procurement post, expect a call for tenders from the same body within 180 days. Window closes 2025-07-22.  
  **Happened** 2025-02-20, 28 days later: Statens institutionsstyrelse, Möbler och inredning till skolverksamhet samt möbler och maskiner till slöjd. [ted:113559-2025](https://ted.europa.eu/en/notice/-/detail/113559-2025)
- **Saw** 2026-01-29: Falkenbergs kommun, Job advert: Upphandlare (7F7BB7819BBA4A2D586B64A3B312F111B052B515). [source](https://historical.api.jobtechdev.se/ad/7f7bb7819bba4a2d586b64a3b312f111b052b515)  
  **Predicted** If a Swedish public body advertises a procurement post, expect a call for tenders from the same body within 180 days. Window closes 2026-07-28.  
  **Happened** 2026-01-30, 1 days later: Hylte kommun, Brandbil. [ted:71142-2026](https://ted.europa.eu/en/notice/-/detail/71142-2026)

Signals with no tender (false alarms): 2022-01-20 Göteborgs Stift (E1D8F7821FF0F37F002A9375C5D4FBF6CE38B2FE); 2023-04-06 Universitets- och Högskolerådet (930ECEC14B360A13FF282CBDF2772757A09A0A6C); 2025-01-10 Stockholms kommun (26D393C5EF24360454F5EA8023E99F5F8ABB0365).
Tenders with no signal (misses): [ted:825650-2026](https://ted.europa.eu/en/notice/-/detail/825650-2026) 2026-11-27; [ted:825701-2026](https://ted.europa.eu/en/notice/-/detail/825701-2026) 2026-11-27; [ted:825801-2026](https://ted.europa.eu/en/notice/-/detail/825801-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
