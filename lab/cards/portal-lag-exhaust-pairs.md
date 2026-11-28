# PARTIAL: Portal lag and buyers' own procurement calendars (matched pairs)

**Idea.** A buyer's published procurement plan lists the coming tenders by quarter; national portals publish a day or two before TED.
**Rule.** If a buyer's published procurement plan lists a purchase, expect its competition notice within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Procurement calendars of Universiteit Utrecht, Västra Götalandsregionen and Uppsala universitet (web archive snapshots); national portals

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (7 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 65% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.15 (95% interval 0.79 to 1.68) over a baseline of 86%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.09 (95% interval 0.78 to 1.51) over a baseline of 91%; need 1.5 with the lower end above 1.2); fails: lead time (median 3.0 days (need 30)); fails: holds after the cut date (cut 2025-10-14: before 100% (5 of 5), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 57 in the file, 7 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 7 of 7 (95% interval 65% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 100%; n=7) |
| Baseline 2: matched organisations without the signal | 91% (242 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 1.15 (95% interval 0.79 to 1.68) |
| Lift over matched organisations | 1.09 (95% interval 0.78 to 1.51) |
| Lead time (signal to tender) | median 3.0 days; middle half 1.5 to 5.5; 14% at least 30 days ahead (n=7) |
| Real tenders in scope | 4947; caught 1619 (33%); missed 3328 |
| Of those in Viran's dataset | 328 in scope, 202 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 32 | 100% (32) | 24% (1200 of 4947) | 1.12 |
| balanced | 365 | 7 | 100% (7) | 33% (1619 of 4947) | 1.15 |
| wide | 730 | 0 | n/a (0) | 34% (1683 of 4947) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 7 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 65% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.79 to 1.68) over a baseline of 86%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.78 to 1.51) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 3.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-10-14: before 100% (5 of 5), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 54. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (71%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-14: before 100% (5 of 5), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 52 organisations in the signals, 52 found as buyers in the corpus (52 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-22: Istekki Oy, national portal notice (hilma) hilma:FI:18508_20241222 | object: Moderni tietotyö, Microsoft Power Platform, Microsoft Dynamics 365 ja Microsoft Windows laitehallinta: asiantuntijapalvelu, konsultointi ja valmisratkaisut 2025 -2029 (DPS). [source](https://www.hankintailmoitukset.fi/fi/public/procedure/12859/enotice/18508/)  
  **Predicted** If a buyer's published procurement plan lists a purchase, expect its competition notice within 365 days. Window closes 2025-12-22.  
  **Happened** 2024-12-23, 1 days later: Istekki Oy, Moderni tietotyö, Microsoft Power Platform, Microsoft Dynamics 365 ja Microsoft Windows laitehallinta: asiantuntijapalvelu, konsultointi ja valmisratkaisut 2025 -2029 (DPS). [ted:788422-2024](https://ted.europa.eu/en/notice/-/detail/788422-2024)
- **Saw** 2025-05-16: Universiteit Utrecht, Heupimplantaten (Q2 2025 / Hoog) | object: Implants for total hip prothesis. [source](https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a buyer's published procurement plan lists a purchase, expect its competition notice within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-05-19, 3 days later: Universiteit Utrecht, Uitvoering ERD WGA en ZW. [ted:321520-2025](https://ted.europa.eu/en/notice/-/detail/321520-2025)
- **Saw** 2025-07-08: Universiteit Utrecht, Hematology analyzer (Q3 2025 / Laag) | object: Levering, installatie en onderhoud van een geautomatiseerde hemocytometrie analyzer voor het Universitair Veterinair Diagnostisch Laboratorium van de Universiteit Utrecht. [source](https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a buyer's published procurement plan lists a purchase, expect its competition notice within 365 days. Window closes 2026-07-08.  
  **Happened** 2025-07-15, 7 days later: Universiteit Utrecht, Dagelijks onderhoud PV-installaties. [ted:459296-2025](https://ted.europa.eu/en/notice/-/detail/459296-2025)
- **Saw** 2025-10-14: Uppsala universitet, U1 | Gaser (Våren 2025) | object: Gas på flaska och i bulk. [source](https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling)  
  **Predicted** If a buyer's published procurement plan lists a purchase, expect its competition notice within 365 days. Window closes 2026-10-14.  
  **Happened** 2025-10-15, 1 days later: Uppsala universitet, Confocal microscope. [ted:678323-2025](https://ted.europa.eu/en/notice/-/detail/678323-2025)
- **Saw** 2025-10-31: Politiets fellestjenester, national portal notice (doffin) doffin:NO:2025-115836 | object: Printed matter. [source](https://doffin.no/en/Notice/Details/2025-115836)  
  **Predicted** If a buyer's published procurement plan lists a purchase, expect its competition notice within 365 days. Window closes 2026-10-31.  
  **Happened** 2025-11-04, 4 days later: Politiets fellestjenester, Framework agreements for consultancy services for management and development of the police, 25/242651. [ted:730231-2025](https://ted.europa.eu/en/notice/-/detail/730231-2025)
Tenders with no signal (misses): [ted:825522-2026](https://ted.europa.eu/en/notice/-/detail/825522-2026) 2026-11-27; [ted:812773-2026](https://ted.europa.eu/en/notice/-/detail/812773-2026) 2026-11-23; [ted:802927-2026](https://ted.europa.eu/en/notice/-/detail/802927-2026) 2026-11-18.

## Earlier claim
- {"where": "signals/proof/portal-lag-exhaust.md", "n_signals": null, "hit_rate": null, "median_lead_days": 122, "baseline": null, "verdict": "PARTIAL", "text": "portal lag 1 to 2 days (dead as a new signal); calendars PROVEN with 69 dated pairs: Utrecht 34 (median 122 days), VGR 29 (median 217 days, 22 medtech), Uppsala 6"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
