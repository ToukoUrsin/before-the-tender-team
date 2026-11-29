# PARTIAL: Latvia: EU-fund project number in the CFLA open-data lists

**Idea.** When CFLA signs a grant agreement, the project number is in the open-data list and the beneficiary quotes it in the tender that spends the grant.
**Rule.** If a Latvian EU-fund project has a signed grant agreement in the CFLA open-data list, expect a TED tender from the beneficiary quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** CFLA project lists on data.gov.lv (2021-27, Recovery Fund, 2014-20)

**Verdict: PARTIAL.** fails: hit rate (1.4%, 95% interval 0.9% to 2.1% (lower end must reach 10%)); fails: the code is not in tenders before the signal (16 of 89 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.14 to 1.26) over a baseline of 75%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3107 in the file, 1485 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.4%: 20 of 1485 (95% interval 0.9% to 2.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 75% (organisation level; after the signal: 90%; n=766) |
| Baseline 2: matched organisations without the signal | 84% (180 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 1.20 (95% interval 1.14 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.03 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 18 of 123 codes ever seen in a notice |
| Lead time (signal to tender) | median 258.0 days; middle half 135.0 to 417.8; 95% at least 30 days ahead (n=20) |
| Real tenders in scope | 14705; caught 129 (0.9%); missed 14576 |
| Of those in Viran's dataset | 173 in scope, 23 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1871 | 1.3% (25) | 0.7% (103 of 14705) | 1.17 |
| balanced | 540 | 1485 | 1.4% (20) | 0.9% (129 of 14705) | 1.20 |
| wide | 730 | 932 | 2.0% (19) | 1.0% (151 of 14705) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1485 scoreable signals (need 30)
- FAIL **hit rate**: 1.4%, 95% interval 0.9% to 2.1% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 16 of 89 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.14 to 1.26) over a baseline of 75%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3107 of 3107 dates are estimates; scored 14 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 258.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-02: before 1.1% (11 of 1042), after 2.0% (9 of 443)

## Leakage
- Signals with any linked tender: 89. Tender on or before the signal (and none after): 14. Same procedure as the signal: 0. Share not ahead: 16%.
- Hits inside 7 days: 1 (5.0%). Signals dated by an archive copy or an estimate: 3107. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 123; already in a notice on or before the signal date: 18; only ever in awards, direct awards or prior notices (no call): 34.

## Out of time
- cut 2025-01-02: before 1.1% (11 of 1042), after 2.0% (9 of 443). Holds.

## Organisations
- 636 organisations in the signals, 268 found as buyers in the corpus (248 exact name, 4 by name inside name, 16 by key words, 0 by national id); 368 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-07: Jaunatnes starptautisko programmu aģentūra, “Digitālā darba ar jaunatni sistēmas attīstība pašvaldībās” (2.3.2.1.I.0/1/23/I/CFLA/002). [source](https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%222.3.2.1.i.0/1/23/I/CFLA/002%22%7D)  
  **Predicted** If a Latvian EU-fund project has a signed grant agreement in the CFLA open-data list, expect a TED tender from the beneficiary quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-01-29.  
  **Happened** 2025-04-16, 252 days later: Jelgavas valstspilsētas pašvaldība, Neformālas izglītības programmas "Jauniešu projekti" izstrāde. [ted:247105-2025](https://ted.europa.eu/en/notice/-/detail/247105-2025)
- **Saw** 2024-08-07: Latvijas Biozinātņu un tehnoloģiju universitāte, LBTU institucionālās kapacitātes stiprināšana izcilībai studijās un pētniecībā (5.2.1.1.I.0/2/24/I/CFLA/002). [source](https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%225.2.1.1.i.0/2/24/I/CFLA/002%22%7D)  
  **Predicted** If a Latvian EU-fund project has a signed grant agreement in the CFLA open-data list, expect a TED tender from the beneficiary quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-01-29.  
  **Happened** 2024-12-17, 132 days later: Latvijas Biozinātņu un tehnoloģiju universitāte, Pārnēsājama ūdens multiparametru testēšanas iekārtas ar ūdens aizsardzību iegāde LBTU LPTF vajadzībām projekta Nr. 5.2.1.1.i.0/2/24/I/CFLA/002 ietvaros. [ted:770504-2024](https://ted.europa.eu/en/notice/-/detail/770504-2024)
- **Saw** 2024-08-07: Rīgas Stradiņa universitāte, RSU iekšējā un RSU ar LSPA ārējā konsolidācija (5.2.1.1.I.0/2/24/I/CFLA/005). [source](https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%225.2.1.1.i.0/2/24/I/CFLA/005%22%7D)  
  **Predicted** If a Latvian EU-fund project has a signed grant agreement in the CFLA open-data list, expect a TED tender from the beneficiary quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-01-29.  
  **Happened** 2025-10-29, 448 days later: Rīgas Stradiņa universitāte, Trenažieru zāles aprīkojuma iegāde un uzstādīšana Cigoriņu ielā 3, Rīgā. [ted:715672-2025](https://ted.europa.eu/en/notice/-/detail/715672-2025)
- **Saw** 2025-01-17: Bauskas novada pašvaldība, Sabiedrībā balstītu sociālo pakalpojumu pieejamības palielināšana Bauskas novadā (4.3.5.1/1/24/A/010). [source](https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b&filters=%7B%22ProjektaNumurs%22%3A%20%224.3.5.1/1/24/A/010%22%7D)  
  **Predicted** If a Latvian EU-fund project has a signed grant agreement in the CFLA open-data list, expect a TED tender from the beneficiary quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-07-11.  
  **Happened** 2026-03-10, 417 days later: Bauskas novada pašvaldība, Būvdarbi ēkas telpu pārbūve un pielāgošana daudzfunkcionālu sociālo pakalpojumu centra Bauskas ielā 4, Vecumniekos vajadzībām. [ted:164783-2026](https://ted.europa.eu/en/notice/-/detail/164783-2026)
- **Saw** 2025-05-29: Atvasināta publiska persona "Latvijas Valsts koksnes ķīmijas institūts", Ar multifunkcionālām bērza tāss ekstraktvielu daļiņām stabilizētu, inovatīvu ķermeņa skaistumkopšanas produktu un unikālas kosmētikas izejvielas izstrāde (1.1.1.3/1/24/A/094). [source](https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b&filters=%7B%22ProjektaNumurs%22%3A%20%221.1.1.3/1/24/A/094%22%7D)  
  **Predicted** If a Latvian EU-fund project has a signed grant agreement in the CFLA open-data list, expect a TED tender from the beneficiary quoting the project number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-11-20.  
  **Happened** 2025-07-25, 57 days later: Latvijas Valsts koksnes ķīmijas institūts, Materiālu, reaģentu, ķimikāliju un mazvērtīgā inventāra iegāde ERAF projekta Nr. 1.1.1.3/1/24/A/094 izpildei. [ted:489107-2025](https://ted.europa.eu/en/notice/-/detail/489107-2025)

Signals with no tender (false alarms): 2023-01-16 Sabiedrība ar ierobežotu atbildību "Jēkabpils siltums" (4.3.1.0/22/A/037); 2024-08-07 Valsts digitālās attīstības aģentūra (2.1.2.1.I.0/1/23/I/VARAM/005); 2024-12-18 Tukuma novada pašvaldība (2.2.3.3/2/24/A/004).
Tenders with no signal (misses): [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27; [ted:824896-2026](https://ted.europa.eu/en/notice/-/detail/824896-2026) 2026-11-27; [ted:824942-2026](https://ted.europa.eu/en/notice/-/detail/824942-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, East and Baltics part 2 Latvia", "n_signals": 1977, "hit_rate": 0.032, "median_lead_days": 208, "baseline": null, "verdict": "PROVEN", "text": "64 of 1,977 projects signed 2023-01-01 to 2025-11-28; municipalities 30 of 450"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
