# PARTIAL: Croatia: recovery-plan (NPOO) project number in funding decisions on fondovieu.gov.hr

**Idea.** When a Croatian body is listed in a recovery-plan funding decision, its project number is public, and the tender that spends the grant quotes the same number.
**Rule.** If a Croatian recovery-plan (NPOO) project is listed with its reference number in a funding decision or list of signed contracts on fondovieu.gov.hr, expect a TED tender from the beneficiary quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** fondovieu.gov.hr call pages (funding decisions, lists of signed contracts)

**Verdict: PARTIAL.** fails: hit rate (6.2%, 95% interval 5.3% to 7.4% (lower end must reach 10%)); fails: the code is not in tenders before the signal (23 of 210 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.10 (95% interval 1.02 to 1.19) over a baseline of 72%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2519 in the file, 1984 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.2%: 124 of 1984 (95% interval 5.3% to 7.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 72% (organisation level; after the signal: 80%; n=440) |
| Baseline 2: matched organisations without the signal | 72% (264 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.10 (95% interval 1.02 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.10 (95% interval 1.02 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 25 of 212 codes ever seen in a notice |
| Lead time (signal to tender) | median 135.0 days; middle half 75.2 to 280.8; 86% at least 30 days ahead (n=124) |
| Real tenders in scope | 6080; caught 860 (14%); missed 5220 |
| Of those in Viran's dataset | 42 in scope, 5 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2099 | 5.9% (123) | 12% (740 of 6080) | 1.11 |
| balanced | 540 | 1984 | 6.2% (124) | 14% (860 of 6080) | 1.10 |
| wide | 730 | 1362 | 6.2% (85) | 15% (921 of 6080) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1984 scoreable signals (need 30)
- FAIL **hit rate**: 6.2%, 95% interval 5.3% to 7.4% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 23 of 210 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.10 (95% interval 1.02 to 1.19) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 135.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-29: before 5.9% (85 of 1435), after 7.1% (39 of 549)

## Leakage
- Signals with any linked tender: 210. Tender on or before the signal (and none after): 13. Same procedure as the signal: 0. Share not ahead: 6.2%.
- Hits inside 7 days: 5 (4.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 212; already in a notice on or before the signal date: 25; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2024-11-29: before 5.9% (85 of 1435), after 7.1% (39 of 549). Holds.

## Organisations
- 1166 organisations in the signals, 247 found as buyers in the corpus (229 exact name, 16 by name inside name, 2 by key words, 0 by national id); 919 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-06: GRAD SLAVONSKI BROD, Dogradnja i opremanje dječjeg vrtića "Kosjenka" (NPOO.C3.1.R1-I1.02.0090). [source](https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/1A2C47FA-F803-4171-87FF-F8F79BB28335?redirect=true)  
  **Predicted** If a Croatian recovery-plan (NPOO) project is listed with its reference number in a funding decision or list of signed contracts on fondovieu.gov.hr, expect a TED tender from the beneficiary quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-08-28.  
  **Happened** 2025-05-19, 439 days later: GRAD SLAVONSKI BROD, Izvođenje radova dogradnje Dječjeg vrtića Kosjenka. [ted:320023-2025](https://ted.europa.eu/en/notice/-/detail/320023-2025)
- **Saw** 2024-12-09: GRAD ZAGREB, Izgradnja i opremanje Dječjeg vrtića Remetinec (NPOO.C3.1.R1-I1.01.0125). [source](https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/7747AC55-F2DE-4341-BE8B-17726865AA10?redirect=true)  
  **Predicted** If a Croatian recovery-plan (NPOO) project is listed with its reference number in a funding decision or list of signed contracts on fondovieu.gov.hr, expect a TED tender from the beneficiary quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-06-02.  
  **Happened** 2025-02-20, 73 days later: GRAD ZAGREB, IZGRADNJA I OPREMANJE DJEČJEG VRTIĆA REMETINEC. [ted:114245-2025](https://ted.europa.eu/en/notice/-/detail/114245-2025)
- **Saw** 2024-12-09: GRAD RIJEKA, DV KRNJEVO, Rijeka - izgradnja i opremanje predškolske ustanove (NPOO.C3.1.R1-I1.01.0105). [source](https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/7747AC55-F2DE-4341-BE8B-17726865AA10?redirect=true)  
  **Predicted** If a Croatian recovery-plan (NPOO) project is listed with its reference number in a funding decision or list of signed contracts on fondovieu.gov.hr, expect a TED tender from the beneficiary quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-06-02.  
  **Happened** 2025-09-11, 276 days later: GRAD RIJEKA, Nabava cjelokupne opreme za novi dječji vrtić Fiume. [ted:592899-2025](https://ted.europa.eu/en/notice/-/detail/592899-2025)
- **Saw** 2025-04-23: beneficiary named in the list (name not extracted), signal (NPOO.C6.1.R1-I1.04.0311). [source](https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/B3FA88F5-5FE6-4823-9E91-D0F7D67BAB46?redirect=true)  
  **Predicted** If a Croatian recovery-plan (NPOO) project is listed with its reference number in a funding decision or list of signed contracts on fondovieu.gov.hr, expect a TED tender from the beneficiary quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-10-15.  
  **Happened** 2025-05-07, 14 days later: MINISTARSTVO UNUTARNJIH POSLOVA, PU osječko-baranjska, sjedište, radovi energetske obnove zgrade. [ted:292787-2025](https://ted.europa.eu/en/notice/-/detail/292787-2025)
- **Saw** 2025-04-29: SPLITSKO-DALMATINSKA ŽUPANIJA, Izgradnja građevine Područne škole Košute - Osnovne škole Trilj (NPOO.C3.1.R1-I2.01-V1.0068). [source](https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/2E7E1CDB-143D-4860-BDAD-D9A8D1DCE456?redirect=true)  
  **Predicted** If a Croatian recovery-plan (NPOO) project is listed with its reference number in a funding decision or list of signed contracts on fondovieu.gov.hr, expect a TED tender from the beneficiary quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-10-21.  
  **Happened** 2025-09-10, 134 days later: SPLITSKO-DALMATINSKA ŽUPANIJA, IZGRADNJA GRAĐEVINE PŠ KOŠUTE - OŠ TRILJ. [ted:589600-2025](https://ted.europa.eu/en/notice/-/detail/589600-2025)

Signals with no tender (false alarms): 2022-12-06 OPĆINA MIKLEUŠ (NPOO.C3.1.R1-I1.01.0218); 2024-06-25 Izrada II. izmjene i dopune Urbanističkog plana uređenja zone gospodarske- proizvodne i/ili poslovne namjene Klinča Sela (NPOO.C2.3.R3-I7.01.0233); 2024-11-04 Izrada Urbanističkog plana uređenja "Podolice" putem elektroničkog sustava ePlanovi (NPOO.C2.3.R3-I7.01.0447).
Tenders with no signal (misses): [ted:824974-2026](https://ted.europa.eu/en/notice/-/detail/824974-2026) 2026-11-27; [ted:825380-2026](https://ted.europa.eu/en/notice/-/detail/825380-2026) 2026-11-27; [ted:825758-2026](https://ted.europa.eu/en/notice/-/detail/825758-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, East and Baltics part 1 Croatia", "n_signals": 2099, "hit_rate": 0.0815, "median_lead_days": 179, "baseline": null, "verdict": "PROVEN", "text": "171 of 2,099 codes dated on or before 2025-11-28 followed by a TED competition notice quoting the code"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
