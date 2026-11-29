# DEAD: Sweden: a public body advertises for a construction project manager

**Idea.** A body that hires a building project manager has works to tender.
**Rule.** If a Swedish public body advertises for a project manager in building, property or water works, expect a works or engineering call (CPV 45 or 71) from the same body within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Arbetsförmedlingen / JobTech open archive of all Platsbanken job adverts (CC0)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.02, interval 0.98 to 1.06, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 87% of random days are followed by one inside the window, so the best possible lift is 1.16 and the measured one is 1.02

| | |
|---|---|
| Signals | 1090 in the file, 884 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 88%: 780 of 884 (95% interval 86% to 90%) |
| Baseline 1: same organisations, random days away from the signal's own window | 87% (organisation level; after the signal: 88%; n=884) |
| Baseline 2: matched organisations without the signal | 83% (225 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 1.02 (95% interval 0.98 to 1.06) |
| Lift over matched organisations | 1.07 (95% interval 1.03 to 1.11) |
| Lead time (signal to tender) | median 34.0 days; middle half 12.0 to 84.0; 54% at least 30 days ahead (n=780) |
| Real tenders in scope | 9896; caught 7504 (76%); missed 2392 |
| Of those in Viran's dataset | 87 in scope, 63 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1013 | 79% (804) | 63% (6258 of 9896) | 1.02 |
| balanced | 365 | 884 | 88% (780) | 76% (7504 of 9896) | 1.02 |
| wide | 540 | 785 | 91% (712) | 81% (8052 of 9896) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 884 scoreable signals (need 30)
- PASS **hit rate**: 88%, 95% interval 86% to 90% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.98 to 1.06) over a baseline of 87%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.07 (95% interval 1.03 to 1.11) over a baseline of 83%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 34.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-12: before 88% (546 of 619), after 88% (234 of 265)

## Leakage
- Signals with any linked tender: 992. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 127 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-12: before 88% (546 of 619), after 88% (234 of 265). Does not hold.

## Organisations
- 295 organisations in the signals, 289 found as buyers in the corpus (70 exact name, 0 by name inside name, 4 by key words, 215 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-21: Kungälvs kommun, Job advert: Projektledare med inriktning infrastruktur (26694917). [source](https://historical.api.jobtechdev.se/ad/26694917)  
  **Predicted** If a Swedish public body advertises for a project manager in building, property or water works, expect a works or engineering call (CPV 45 or 71) from the same body within 365 days. Window closes 2023-10-21.  
  **Happened** 2022-11-02, 12 days later: Kungälvs kommun, Ramavtal Mark-, rör- samt kabelarbeten. [ted:605913-2022](https://ted.europa.eu/en/notice/-/detail/605913-2022)
- **Saw** 2023-03-24: Statens Fastighetsverk, Job advert: Projektledare bygg (CB3381C06FE6D9EC0433889F318D456748591A67). [source](https://historical.api.jobtechdev.se/ad/cb3381c06fe6d9ec0433889f318d456748591a67)  
  **Predicted** If a Swedish public body advertises for a project manager in building, property or water works, expect a works or engineering call (CPV 45 or 71) from the same body within 365 days. Window closes 2024-03-23.  
  **Happened** 2023-03-28, 4 days later: Statens fastighetsverk, Upphandling avseende Östra och Västra gymnasiehusen, Ombyggnad 2023. [ted:183952-2023](https://ted.europa.eu/en/notice/-/detail/183952-2023)
- **Saw** 2024-04-11: Kriminalvården, Job advert: Lokalprojektledare, specialist bygg (80E8F49156CDE626F15529E859F7F47C9C534B45). [source](https://historical.api.jobtechdev.se/ad/80e8f49156cde626f15529e859f7f47c9c534b45)  
  **Predicted** If a Swedish public body advertises for a project manager in building, property or water works, expect a works or engineering call (CPV 45 or 71) from the same body within 365 days. Window closes 2025-04-11.  
  **Happened** 2024-07-04, 84 days later: Kriminalvården, Ny- och ombyggnation av häktet i Umeå. [ted:398561-2024](https://ted.europa.eu/en/notice/-/detail/398561-2024)
- **Saw** 2024-10-29: Upplands-Bro kommun, Job advert: Senior projektledare inom mark och exploatering (1F033CE54F28B90BDF598B5A252E176A7C26DDE7). [source](https://historical.api.jobtechdev.se/ad/1f033ce54f28b90bdf598b5a252e176a7c26dde7)  
  **Predicted** If a Swedish public body advertises for a project manager in building, property or water works, expect a works or engineering call (CPV 45 or 71) from the same body within 365 days. Window closes 2025-10-29.  
  **Happened** 2024-12-02, 34 days later: Upplands-Bro kommun, GROVMARKENTREPRENAD E1 NORRBODA, BRUNNA. [ted:732257-2024](https://ted.europa.eu/en/notice/-/detail/732257-2024)
- **Saw** 2025-03-14: Statens Historiska Museer, Job advert: Projektledare/Arkeolog med bebyggelsehistorisk inriktning (12E59F70138FF3B50EDF1CFB557924D404BE3164). [source](https://historical.api.jobtechdev.se/ad/12e59f70138ff3b50edf1cfb557924d404be3164)  
  **Predicted** If a Swedish public body advertises for a project manager in building, property or water works, expect a works or engineering call (CPV 45 or 71) from the same body within 365 days. Window closes 2026-03-14.  
  **Happened** 2025-09-10, 180 days later: STATENS HISTORISKA MUSEER, Konsultorganisation för Sprinkleranläggning Hallwylska palatset. [ted:589069-2025](https://ted.europa.eu/en/notice/-/detail/589069-2025)

Signals with no tender (false alarms): 2021-12-23 Göteborgs kommun (5F28D16DFEB9B729898B23970393AD2FBFFB350D); 2023-02-24 GÖTEBORGS KOMMUN (B87CF0FB6C1F205C2BDCB063C766A0B52103A4C1); 2024-05-06 Södertörns Högskola (617D7782034CFE5929C20D6EB6CFEE09DFC7C31C).
Tenders with no signal (misses): [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27; [ted:827006-2026](https://ted.europa.eu/en/notice/-/detail/827006-2026) 2026-11-27; [ted:821084-2026](https://ted.europa.eu/en/notice/-/detail/821084-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
