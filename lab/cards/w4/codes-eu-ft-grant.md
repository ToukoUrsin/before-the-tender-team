# PARTIAL: EU directly managed programmes (non-Horizon): grant agreement number on the Funding & Tenders Portal

**Idea.** A beneficiary of an EU grant (customs equipment, anti-fraud, rescEU, CEF, Digital Europe, LIFE ...) quotes the 9-digit grant number in the tender that spends it.
**Rule.** If an EU grant of a directly managed non-Horizon programme (CEF, LIFE, Digital Europe, EU4Health, Single Market, rescEU, customs equipment, anti-fraud, AGRIP) is signed and listed on the Funding & Tenders Portal, expect a TED tender from a beneficiary quoting the 9-digit grant number within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EU Funding & Tenders Portal, Projects & Results

**Verdict: PARTIAL.** fails: hit rate (4.1%, 95% interval 3.6% to 4.8% (lower end must reach 10%)); fails: the code is not in tenders before the signal (67 of 298 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 0.99 to 1.05) over a baseline of 78%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 6457 in the file, 4312 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.1%: 178 of 4312 (95% interval 3.6% to 4.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 78% (organisation level; after the signal: 79%; n=2129) |
| Baseline 2: matched organisations without the signal | 78% (3859 control organisations) |
| Same organisations, same length of time just before the signal | 79% |
| Lift over random days | 1.02 (95% interval 0.99 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.99 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 75 of 349 codes ever seen in a notice |
| Lead time (signal to tender) | median 176.0 days; middle half 75.0 to 307.5; 89% at least 30 days ahead (n=178) |
| Real tenders in scope | 126220; caught 354 (0.3%); missed 125866 |
| Of those in Viran's dataset | 1244 in scope, 7 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 4879 | 3.1% (152) | 0.2% (253 of 126220) | 1.01 |
| balanced | 540 | 4312 | 4.1% (178) | 0.3% (354 of 126220) | 1.02 |
| wide | 730 | 3564 | 4.3% (155) | 0.3% (434 of 126220) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4312 scoreable signals (need 30)
- FAIL **hit rate**: 4.1%, 95% interval 3.6% to 4.8% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 67 of 298 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 0.99 to 1.05) over a baseline of 78%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 6457 of 6457 dates are estimates; scored 90 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 176.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-02: before 4.0% (121 of 3018), after 4.4% (57 of 1294)

## Leakage
- Signals with any linked tender: 298. Tender on or before the signal (and none after): 46. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 6 (3.4%). Signals dated by an archive copy or an estimate: 6457. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 349; already in a notice on or before the signal date: 75; only ever in awards, direct awards or prior notices (no call): 51.

## Out of time
- cut 2024-05-02: before 4.0% (121 of 3018), after 4.4% (57 of 1294). Holds.

## Organisations
- 2764 organisations in the signals, 1158 found as buyers in the corpus (839 exact name, 158 by name inside name, 161 by key words, 0 by national id); 1606 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-16: INTEMAC SOLUTIONS, SRO, EDIH-DIGIMAT: EDIH-DIGIMAT: Flexible Manufacturing Systems Using Artificial Intelligence (101083672). [source](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43152860/101083672/DIGITAL)  
  **Predicted** If an EU grant of a directly managed non-Horizon programme (CEF, LIFE, Digital Europe, EU4Health, Single Market, rescEU, customs equipment, anti-fraud, AGRIP) is signed and listed on the Funding & Tenders Portal, expect a TED tender from a beneficiary quoting the 9-digit grant number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2024-08-09.  
  **Happened** 2023-12-19, 306 days later: Vysoké učení technické v Brně, Středoevropský technologický institut, Výpočetní uzly. [ted:767848-2023](https://ted.europa.eu/en/notice/-/detail/767848-2023)
- **Saw** 2023-03-05: UNIVERZITNA NEMOCNICA - NEMOCNICA SVATEHO MICHALA AS, DSSM: Data security strengthening measures (101100648). [source](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43152860/101100648/DIGITAL)  
  **Predicted** If an EU grant of a directly managed non-Horizon programme (CEF, LIFE, Digital Europe, EU4Health, Single Market, rescEU, customs equipment, anti-fraud, AGRIP) is signed and listed on the Funding & Tenders Portal, expect a TED tender from a beneficiary quoting the 9-digit grant number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2024-08-26.  
  **Happened** 2023-05-19, 75 days later: Univerzitná nemocnica - Nemocnica svätého Michala, a.s., Zvýšenie kybernetickej bezpečnosti NsM Centrálne úložisko. [ted:298788-2023](https://ted.europa.eu/en/notice/-/detail/298788-2023)
- **Saw** 2023-11-16: LATVIJAS INVESTICIJU UN ATTISTIBASAGENTURA, 2022-05-EU-S-M-22-ELWIND: Estonian Latvian joint hybrid offshore wind project - ELWIND (101128479). [source](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43251567/101128479/CEF2027)  
  **Predicted** If an EU grant of a directly managed non-Horizon programme (CEF, LIFE, Digital Europe, EU4Health, Single Market, rescEU, customs equipment, anti-fraud, AGRIP) is signed and listed on the Funding & Tenders Portal, expect a TED tender from a beneficiary quoting the 9-digit grant number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-05-09.  
  **Happened** 2024-05-07, 173 days later: Sihtasutus Keskkonnainvesteeringute Keskus, Eesti-Läti meretuulepargi projekti (ELWIND) kalastiku ja kalanduse keskkonnamõju uuring. [ted:269381-2024](https://ted.europa.eu/en/notice/-/detail/269381-2024)
- **Saw** 2023-12-26: SAARTE LIINID, 22-EE-TG-ViKuReSta: Virtsu - Kuivastu Recharging Stations (101122845). [source](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43251567/101122845/CEF2027)  
  **Predicted** If an EU grant of a directly managed non-Horizon programme (CEF, LIFE, Digital Europe, EU4Health, Single Market, rescEU, customs equipment, anti-fraud, AGRIP) is signed and listed on the Funding & Tenders Portal, expect a TED tender from a beneficiary quoting the 9-digit grant number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-06-18.  
  **Happened** 2025-02-21, 423 days later: aktsiaselts Saarte Liinid, Virtsu ja Kuivastu sadama-alade elektrisüsteemide rekonstrueerimine. [ted:119509-2025](https://ted.europa.eu/en/notice/-/detail/119509-2025)
- **Saw** 2025-01-05: KEMIN SATAMA OY, 23-FI-TG-Arctic SSE: Construction of shore-side electricity in Port of Kemi (101174983). [source](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43251567/101174983/CEF2027)  
  **Predicted** If an EU grant of a directly managed non-Horizon programme (CEF, LIFE, Digital Europe, EU4Health, Single Market, rescEU, customs equipment, anti-fraud, AGRIP) is signed and listed on the Funding & Tenders Portal, expect a TED tender from a beneficiary quoting the 9-digit grant number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-06-29.  
  **Happened** 2025-02-03, 29 days later: Kemin Satama Oy, Arctic SSE Ajoksen sataman laituri 7:n maasähkö. [ted:73614-2025](https://ted.europa.eu/en/notice/-/detail/73614-2025)

Signals with no tender (false alarms): 2021-10-18 MINISTARSTVO UNUTARNJIH POSLOVA (101040225); 2023-02-23 ASOCIACION DIH DATALIFE -HUB DE INNOVACION DIXITAL DATALIFE (101083755); 2024-03-14 BITDEFENDER SRL (101128070).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824689-2026](https://ted.europa.eu/en/notice/-/detail/824689-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, EU grant agreement numbers", "n_signals": 4774, "hit_rate": 0.0578, "median_lead_days": 272.5, "baseline": null, "verdict": "WORKS", "text": "276 of 4,774 grants signed up to 2025-06-30 followed by a TED competition notice quoting the number"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
