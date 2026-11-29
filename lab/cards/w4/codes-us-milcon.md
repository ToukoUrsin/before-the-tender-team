# PROVEN: United States: military construction project number (DD Form 1391), then the SAM.gov notice quoting it

**Idea.** Every military construction project is printed with a project number in the budget book sent to Congress; the later SAM.gov presolicitation or solicitation often quotes the same number.
**Rule.** If a project number is printed on a DD Form 1391 in a Navy or Army military construction budget book and the project is not marked as an increment, expect a SAM.gov presolicitation or solicitation quoting that number for the same installation within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Department of the Navy (FY2024-FY2026) and Department of the Army (FY2025) military construction budget justification books, DD Form 1391

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 97 in the file, 78 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 14 of 78 (95% interval 11% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 60% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.66 (95% interval 1.38 to 1.99) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 20 codes ever seen in a notice |
| Lead time (signal to tender) | median 329.5 days; middle half 257.8 to 504.5; 100% at least 30 days ahead (n=14) |
| Real tenders in scope | 436; caught 150 (34%); missed 286 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 78 | 10% (8) | 15% (65 of 436) | 1.00 |
| balanced | 730 | 78 | 18% (14) | 34% (150 of 436) | n/a |
| wide | 1095 | 25 | 44% (11) | 50% (218 of 436) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 78 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 11% to 28% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 20 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 329.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-29: before 20% (8 of 40), after 16% (6 of 38)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 97. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 20; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-03-29: before 20% (8 of 40), after 16% (6 of 38). Holds.

## Organisations
- 2 organisations in the signals, 2 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-15: US Navy, Naval Facilities Engineering Systems Command, P691 Aircraft Development and Maintenance Facilities, NAVAL AIR STATION PAX RIVER PATUXENT RIVER, MARYLAND (MILCON-NAVY-P691-NAVALAIRSTATIONPAXRIVERPATUXENTRIVERMARYLAND). [source](https://web.archive.org/web/20230515170938/https://www.secnav.navy.mil/fmc/fmb/Documents/24pres/MCON_Book.pdf#page=98)  
  **Predicted** If a project number is printed on a DD Form 1391 in a Navy or Army military construction budget book and the project is not marked as an increment, expect a SAM.gov presolicitation or solicitation quoting that number for the same installation within 730 days. Window closes 2025-05-14.  
  **Happened** 2024-07-01, 413 days later: US Navy, Naval Facilities Engineering Systems Command, P691 Phase 1, Aircraft Development and Maintenance Facility, NAS PAX RIVER. [sam:eaf2de72772346b1be3029b9944e84db](https://sam.gov/opp/eaf2de72772346b1be3029b9944e84db/view)
- **Saw** 2023-05-15: US Navy, Naval Facilities Engineering Systems Command, P158 Bachelor Enlisted Quarters & Support Facility, MARINE BARRACKS 8th & I MARINE BARRACKS, DISTRICT OF COLUMBIA (MILCON-NAVY-P158-MARINEBARRACKS8THIMARINEBARRACKSDISTRICTOFCOLUMBIA). [source](https://web.archive.org/web/20230515170938/https://www.secnav.navy.mil/fmc/fmb/Documents/24pres/MCON_Book.pdf#page=66)  
  **Predicted** If a project number is printed on a DD Form 1391 in a Navy or Army military construction budget book and the project is not marked as an increment, expect a SAM.gov presolicitation or solicitation quoting that number for the same installation within 730 days. Window closes 2025-05-14.  
  **Happened** 2025-01-22, 618 days later: US Navy, Naval Facilities Engineering Systems Command, P158 BACHELOR ENLISTED QUARTERS AND SUPPORT FACILITY, MARINE BARRACKS WASHINGTON, DC. [sam:5188c1b252ae4e039dddfe3f2c113149](https://sam.gov/opp/5188c1b252ae4e039dddfe3f2c113149/view)
- **Saw** 2024-03-29: US Navy, Naval Facilities Engineering Systems Command, P103 Engineering Test Facility, NAVAL SUPPORT ACTIVITY ORLANDO CAPE CANAVERAL, FLORIDA (MILCON-NAVY-P103-NAVALSUPPORTACTIVITYORLANDOCAPECANAVERALFLORIDA). [source](https://web.archive.org/web/20240329012805/https://www.secnav.navy.mil/fmc/fmb/Documents/25pres/MCON_Book.pdf#page=32)  
  **Predicted** If a project number is printed on a DD Form 1391 in a Navy or Army military construction budget book and the project is not marked as an increment, expect a SAM.gov presolicitation or solicitation quoting that number for the same installation within 730 days. Window closes 2026-03-29.  
  **Happened** 2024-08-01, 125 days later: US Navy, Naval Facilities Engineering Systems Command, P103 NOTU Engineering Test Facility at Cape Canaveral, FL. [sam:13bd9ea3e75d481bbcb3db8f05d3a230](https://sam.gov/opp/13bd9ea3e75d481bbcb3db8f05d3a230/view)
- **Saw** 2024-04-01: US Army Corps of Engineers, PN 101565 Family Housing Improvements Construction, Sagamihara Japan (MILCON-ARMY-PN101565). [source](https://web.archive.org/web/20240401113443/https://www.asafm.army.mil/Portals/72/Documents/BudgetMaterial/2025/Base%20Budget/Military%20Construction/Regular%20Army%20Military%20Construction%20Army,%20Army%20Family%20Housing%20and%20Homeowners%20Assistance.pdf#page=289)  
  **Predicted** If a project number is printed on a DD Form 1391 in a Navy or Army military construction budget book and the project is not marked as an increment, expect a SAM.gov presolicitation or solicitation quoting that number for the same installation within 730 days. Window closes 2026-04-01.  
  **Happened** 2025-02-11, 316 days later: US Army Corps of Engineers, FY25 AFHC PN101565 Family Housing Improvements Construction Camp Zama and SFHA (DBB). [sam:b10738e231464057b4a65fc2752ab1d2](https://sam.gov/opp/b10738e231464057b4a65fc2752ab1d2/view)
- **Saw** 2024-04-01: US Army Corps of Engineers, PN 93304 Family Housing Replacement Construction, Baumholder Fam Hsg Germany (Germany Various) (MILCON-ARMY-PN93304). [source](https://web.archive.org/web/20240401113443/https://www.asafm.army.mil/Portals/72/Documents/BudgetMaterial/2025/Base%20Budget/Military%20Construction/Regular%20Army%20Military%20Construction%20Army,%20Army%20Family%20Housing%20and%20Homeowners%20Assistance.pdf#page=279)  
  **Predicted** If a project number is printed on a DD Form 1391 in a Navy or Army military construction budget book and the project is not marked as an increment, expect a SAM.gov presolicitation or solicitation quoting that number for the same installation within 730 days. Window closes 2026-04-01.  
  **Happened** 2024-12-09, 252 days later: US Army Corps of Engineers, FY25 PN093304 Family Housing Replacement in Baumholder. [sam:aa4c69fc4dd8431499d1092251c75b08](https://sam.gov/opp/aa4c69fc4dd8431499d1092251c75b08/view)

Signals with no tender (false alarms): 2023-05-15 US Navy, Naval Facilities Engineering Systems Command (MILCON-NAVY-P1069-NASOCEANAVADAMNECKDAMNECKVIRGINIA); 2024-03-29 US Navy, Naval Facilities Engineering Systems Command (MILCON-NAVY-P1419-NAVALWEAPONSSTATIONYORKTOWNYORKTOWNVIRGINIA); 2024-04-01 US Army Corps of Engineers (MILCON-ARMY-PN106084).
Tenders with no signal (misses): [sam:8fb006d652584abeaa00f8a735ebebb3](https://sam.gov/opp/8fb006d652584abeaa00f8a735ebebb3/view) 2026-09-30; [sam:b69c6d0c0a17409cb6c74506abaccd71](https://sam.gov/opp/b69c6d0c0a17409cb6c74506abaccd71/view) 2026-09-30; [sam:2b243503fe4e4745a7dc2bec6e54ebe1](https://sam.gov/opp/2b243503fe4e4745a7dc2bec6e54ebe1/view) 2026-09-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-04-14 to 2026-09-30; plus lab/corpus_extra/w4ca-us-milcon.jsonl (444 tenders). Thresholds: lab/bench.py, top of file.
