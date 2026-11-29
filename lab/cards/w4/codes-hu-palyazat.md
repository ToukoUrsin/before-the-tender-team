# PARTIAL: Hungary: project number in the register of supported projects (palyazat.gov.hu)

**Idea.** When a Hungarian public body gets an EU funding decision, its project number is in the open register, and the tender that spends the grant quotes the same number.
**Rule.** If a Hungarian EU-funded project gets a funding decision in the register of supported projects, expect a TED tender from the beneficiary quoting the exact project number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Támogatott projektkereső, palyazat.gov.hu

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (16%, 95% interval 14% to 17% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched)

| | |
|---|---|
| Signals | 4251 in the file, 1904 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 16%: 298 of 1904 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 84%; n=927) |
| Baseline 2: matched organisations without the signal | 74% (266 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 1.22 (95% interval 1.16 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.08 (95% interval 1.04 to 1.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 28 of 1286 codes ever seen in a notice |
| Lead time (signal to tender) | median 349.0 days; middle half 231.0 to 499.5; 99% at least 30 days ahead (n=298) |
| Real tenders in scope | 12895; caught 1094 (8.5%); missed 11801 |
| Of those in Viran's dataset | 183 in scope, 15 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2499 | 11% (286) | 3.4% (442 of 12895) | 1.10 |
| balanced | 730 | 1904 | 16% (298) | 8.5% (1094 of 12895) | 1.22 |
| wide | 1095 | 1494 | 17% (254) | 11% (1452 of 12895) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1904 scoreable signals (need 30)
- FAIL **hit rate**: 16%, 95% interval 14% to 17% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- PASS **the code is not in tenders before the signal**: 24 of 933 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.22 (95% interval 1.16 to 1.28) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 4251 of 4251 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 1.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 349.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-05: before 16% (211 of 1334), after 15% (87 of 570)

## Leakage
- Signals with any linked tender: 933. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 1.9%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 4251. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1286; already in a notice on or before the signal date: 28; only ever in awards, direct awards or prior notices (no call): 353.

## Out of time
- cut 2023-04-05: before 16% (211 of 1334), after 15% (87 of 570). Holds.

## Organisations
- 1701 organisations in the signals, 857 found as buyers in the corpus (774 exact name, 31 by name inside name, 52 by key words, 0 by national id); 844 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-30: KARCAG VÁROSI ÖNKORMÁNYZAT, KARCAG VÁROS 2. SZÁMÚ ÖBLÖZETÉNEK CSAPADÉKVÍZ ELVEZETÉSE (TOP-2.1.3-16-JN1-2021-00014). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/2628630201)  
  **Predicted** If a Hungarian EU-funded project gets a funding decision in the register of supported projects, expect a TED tender from the beneficiary quoting the exact project number within 730 days. Window closes 2023-07-30.  
  **Happened** 2023-03-29, 607 days later: Karcag Városi Önkormányzat, „Karcag 2. sz. öblözetének csapadékvíz elvezetése”. [ted:187006-2023](https://ted.europa.eu/en/notice/-/detail/187006-2023)
- **Saw** 2021-12-23: HÉVÍZGYÓGYFÜRDŐ ÉS SZENT ANDRÁS REUMAKÓRHÁZ, Járóbeteg szakellátó szolgáltatások fejlesztése Hévízen (EFOP-2.2.19-17-2017-00078). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/1562370201)  
  **Predicted** If a Hungarian EU-funded project gets a funding decision in the register of supported projects, expect a TED tender from the beneficiary quoting the exact project number within 730 days. Window closes 2023-12-23.  
  **Happened** 2023-05-02, 495 days later: Hévízgyógyfürdő  és Szent András Reumakórház, Orvostechnológiai berendezések beszerzése. [ted:262642-2023](https://ted.europa.eu/en/notice/-/detail/262642-2023)
- **Saw** 2022-01-18: Magyar Agrár- és Élettudományi Egyetem, A körforgásos gazdaságra történő átállás előkészítési feladatai a mezőgazdasági és zöldhulladékok esetében (KEHOP-3.2.1-15-2021-00037). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/2911400201)  
  **Predicted** If a Hungarian EU-funded project gets a funding decision in the register of supported projects, expect a TED tender from the beneficiary quoting the exact project number within 730 days. Window closes 2024-01-18.  
  **Happened** 2022-09-06, 231 days later: Magyar Agrár- és Élettudományi Egyetem, Eszközbeszerzés a KEHOP-3.2.1 projekt keretében. [ted:483757-2022](https://ted.europa.eu/en/notice/-/detail/483757-2022)
- **Saw** 2022-10-20: KAPOSVÁRI TANKERÜLETI KÖZPONT, „Együtt a jövő pedagógusaiért” – gyakorló iskoláink infrastrukturális megújítása, fejlesztése (EFOP-4.2.3-22-2022-00011). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3659600201)  
  **Predicted** If a Hungarian EU-funded project gets a funding decision in the register of supported projects, expect a TED tender from the beneficiary quoting the exact project number within 730 days. Window closes 2024-10-19.  
  **Happened** 2023-03-10, 141 days later: Kaposvári Tankerületi Központ, Kaposvári Gyakorló iskola felújítása. [ted:147527-2023](https://ted.europa.eu/en/notice/-/detail/147527-2023)
- **Saw** 2024-11-05: Egri Tankerületi Központ, Infrastrukturális fejlesztés az Erdőteleki Mikszáth Kálmán Általános Iskolában (TOP_PLUSZ-3.3.3-23-HE1-2024-00016). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3727440201)  
  **Predicted** If a Hungarian EU-funded project gets a funding decision in the register of supported projects, expect a TED tender from the beneficiary quoting the exact project number within 730 days. Window closes 2026-11-05.  
  **Happened** 2025-10-20, 349 days later: Egri Tankerületi Központ, Oktatási intézm. felújítása Hevesen és Erdőtelken. [ted:688173-2025](https://ted.europa.eu/en/notice/-/detail/688173-2025)

Signals with no tender (false alarms): 2021-01-27 BARANYA MEGYEI ÖNKORMÁNYZAT (TOP-1.5.1-20-2020-00014); 2022-04-12 KÓSPALLAG KÖZSÉG ÖNKORMÁNYZATA (TOP_PLUSZ-1.2.1-21-PT1-2022-00090); 2023-01-04 Sajóvámosi Ipari Park Korlátolt Felelősségű Társaság (TOP_PLUSZ-6.1.1-21-BO1-2022-00003).
Tenders with no signal (misses): [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27; [ted:825095-2026](https://ted.europa.eu/en/notice/-/detail/825095-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, section Hungary: project numbers in the register of supported projects", "n_signals": 7055, "hit_rate": 0.011, "median_lead_days": 476, "baseline": null, "verdict": "WORKS", "text": "recovery plan 80 of 7,055; public bodies 47 of 512; median lead 476 days over 572 numbers"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
