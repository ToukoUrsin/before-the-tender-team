# PARTIAL: Hungary: recovery-plan project number of a public body in the register of supported projects (complete list)

**Idea.** When a Hungarian public body gets a recovery-plan funding decision, its project number is in the open register, and the tender that spends the grant quotes the same number.
**Rule.** If a Hungarian public body (municipality, hospital, university, ministry, office, centre or institute by name) gets a recovery-plan funding decision in the register of supported projects, expect a TED tender from it quoting the exact project number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Támogatott projektkereső, palyazat.gov.hu

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.0% to 14% (lower end must reach 10%)); fails: holds after the cut date (cut 2024-07-09: before 13% (40 of 309), after 0% (0 of 65))

| | |
|---|---|
| Signals | 793 in the file, 374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 40 of 374 (95% interval 8.0% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 72% (organisation level; after the signal: 68%; n=158) |
| Baseline 2: matched organisations without the signal | 72% (199 control organisations) |
| Same organisations, same length of time just before the signal | 65% |
| Lift over random days | 0.95 (95% interval 0.82 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.97 (95% interval 0.85 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 68 codes ever seen in a notice |
| Lead time (signal to tender) | median 336.0 days; middle half 228.8 to 477.0; 100% at least 30 days ahead (n=40) |
| Real tenders in scope | 4482; caught 228 (5.1%); missed 4254 |
| Of those in Viran's dataset | 97 in scope, 12 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 624 | 6.1% (38) | 1.8% (81 of 4482) | 0.96 |
| balanced | 730 | 374 | 11% (40) | 5.1% (228 of 4482) | 0.95 |
| wide | 1095 | 146 | 33% (48) | 8.2% (369 of 4482) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 374 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.0% to 14% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 66 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.95 (95% interval 0.82 to 1.10) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 793 of 793 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 336.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-09: before 13% (40 of 309), after 0% (0 of 65)

## Leakage
- Signals with any linked tender: 66. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 793. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 68; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2024-07-09: before 13% (40 of 309), after 0% (0 of 65). Does not hold.

## Organisations
- 706 organisations in the signals, 195 found as buyers in the corpus (181 exact name, 2 by name inside name, 12 by key words, 0 by national id); 511 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-27: Nyíregyházi Egyetem, Digitális oktatás és gyakorlatorientált képzés fejlesztése a Nyíregyházi Egyetemen (RRF-2.1.2-21-2022-00004). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3515510201)  
  **Predicted** If a Hungarian public body (municipality, hospital, university, ministry, office, centre or institute by name) gets a recovery-plan funding decision in the register of supported projects, expect a TED tender from it quoting the exact project number within 730 days. Window closes 2024-04-26.  
  **Happened** 2022-07-01, 65 days later: Nyíregyházi Egyetem, NyE - Mezőgazdasági erő- és munkagépek beszerzése. [ted:352906-2022](https://ted.europa.eu/en/notice/-/detail/352906-2022)
- **Saw** 2022-04-28: Szegedi Tudományegyetem, Egészségbiztonság Nemzeti Laboratórium (RRF-2.3.1-21-2022-00006). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3163360201)  
  **Predicted** If a Hungarian public body (municipality, hospital, university, ministry, office, centre or institute by name) gets a recovery-plan funding decision in the register of supported projects, expect a TED tender from it quoting the exact project number within 730 days. Window closes 2024-04-27.  
  **Happened** 2022-12-06, 222 days later: Szegedi Tudományegyetem, SZTE nyomdai szolgáltatások. [ted:678376-2022](https://ted.europa.eu/en/notice/-/detail/678376-2022)
- **Saw** 2022-05-23: MISKOLC MEGYEI JOGÚ VÁROS ÖNKORMÁNYZATA, Diósgyőri bölcsőde fejlesztése (RRF-1.1.2-21-2022-00060). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3136170201)  
  **Predicted** If a Hungarian public body (municipality, hospital, university, ministry, office, centre or institute by name) gets a recovery-plan funding decision in the register of supported projects, expect a TED tender from it quoting the exact project number within 730 days. Window closes 2024-05-22.  
  **Happened** 2023-09-08, 473 days later: Miskolc Megyei Jogú Város Önkormányzata, Diósgyőri bölcsőde kivitelezése. [ted:542589-2023](https://ted.europa.eu/en/notice/-/detail/542589-2023)
- **Saw** 2022-06-02: Szegedi Tudományegyetem, Komplex Digitális Modellváltás – intelligens fokozatváltás (RRF-2.1.2-21-2022-00012). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3487340201)  
  **Predicted** If a Hungarian public body (municipality, hospital, university, ministry, office, centre or institute by name) gets a recovery-plan funding decision in the register of supported projects, expect a TED tender from it quoting the exact project number within 730 days. Window closes 2024-06-01.  
  **Happened** 2023-04-28, 330 days later: Szegedi Tudományegyetem, SZTE Digitális Oktatóközpont felújítása. [ted:254875-2023](https://ted.europa.eu/en/notice/-/detail/254875-2023)
- **Saw** 2022-10-17: SLACHTA MARGIT NEMZETI SZOCIÁLPOLITIKAI INTÉZET, Az önellátásra korlátozottan képes emberek biztonságát és életvédelmét szolgáló digitalizációs program RRF-8.4.1-21 (RRF-8.4.1-21-2022-00001). [source](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3497700201)  
  **Predicted** If a Hungarian public body (municipality, hospital, university, ministry, office, centre or institute by name) gets a recovery-plan funding decision in the register of supported projects, expect a TED tender from it quoting the exact project number within 730 days. Window closes 2024-10-16.  
  **Happened** 2024-06-06, 598 days later: Kormányzati Szolgáltató Központ Nonprofit Korlátolt Felelősségű Társaság, Gondosóra komplex komm. feladatok (659). [ted:334800-2024](https://ted.europa.eu/en/notice/-/detail/334800-2024)

Signals with no tender (false alarms): 2021-10-08 Lechner Tudásközpont Nonprofit Kft. (RRF-1.0.0-2021-00001); 2024-01-03 MINISZTERELNÖKSÉG (RRF-0.0.0-2023-00021); 2024-07-09 "KOMORÓCZY" Egészségügyi és Kereskedelmi KorlátoltFelelősségű Társaság (RRF-REP-10.10.1-24-2024-02914).
Tenders with no signal (misses): [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27; [ted:825147-2026](https://ted.europa.eu/en/notice/-/detail/825147-2026) 2026-11-27; [ted:825249-2026](https://ted.europa.eu/en/notice/-/detail/825249-2026) 2026-11-27.

## Earlier claim
- {"where": "w3-codes-wide sections/38-hu.md", "n_signals": 512, "hit_rate": 0.0918, "median_lead_days": null, "baseline": null, "verdict": "WORKS", "text": "recovery plan, public bodies: 47 of 512"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
