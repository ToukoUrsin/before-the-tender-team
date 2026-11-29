# DEAD: Thüringen (Germany): ERDF research-equipment project number in the list of operations

**Idea.** A research institute in Thüringen that gets an ERDF equipment grant quotes the project number in the tender for the instrument.
**Rule.** If a Thüringen ERDF research-equipment project (funding line FGI) appears with its project number in the open list of operations, expect a TED tender from the beneficiary quoting the number within 365 days. (Cautious setting 180 days, wide setting 540 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EFRE Thüringen, Liste der Vorhaben

**Verdict: DEAD.** not ahead of the tender: 64% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 96 in the file, 70 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 10 of 70 (95% interval 8.0% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 96%; n=69) |
| Baseline 2: matched organisations without the signal | 95% (79 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 0.96 (95% interval 0.91 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.93 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 31 of 46 codes ever seen in a notice |
| Lead time (signal to tender) | median 78.0 days; middle half 60.2 to 97.0; 90% at least 30 days ahead (n=10) |
| Real tenders in scope | 1129; caught 26 (2.3%); missed 1103 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 70 | 13% (9) | 2.3% (26 of 1129) | 1.02 |
| balanced | 365 | 70 | 14% (10) | 2.3% (26 of 1129) | 0.96 |
| wide | 540 | 70 | 17% (12) | 2.5% (28 of 1129) | 0.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 70 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 8.0% to 24% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 24 of 36 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.96 (95% interval 0.91 to 1.03) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 64% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-21: before 14% (10 of 70), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 23. Same procedure as the signal: 0. Share not ahead: 64%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 46; already in a notice on or before the signal date: 31; only ever in awards, direct awards or prior notices (no call): 10.

## Out of time
- cut 2025-01-21: before 14% (10 of 70), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 28 organisations in the signals, 26 found as buyers in the corpus (19 exact name, 5 by name inside name, 2 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-21: Ernst-Abbe-Hochschule Jena, NARELA (2024 FGI 0027). [source](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx)  
  **Predicted** If a Thüringen ERDF research-equipment project (funding line FGI) appears with its project number in the open list of operations, expect a TED tender from the beneficiary quoting the number within 365 days. (Cautious setting 180 days, wide setting 540 days.). Window closes 2026-01-21.  
  **Happened** 2025-04-08, 77 days later: Ernst-Abbe-Hochschule Jena, Lieferung und Installation der analytischen Komponenten EDS (Energy Dispersive X-ray Spectroscopy), EBSD (Electron BackScatter Diffraction und TKD (Transmission Kikuchi Diffrac-tion)/transmission EBSD nebst Software an einem in einem Feldemitter-Elektronenmikroskop (FESEM) gemäß den Anforderungen der Leistungbeschreibung (Anlage 1).. [ted:226905-2025](https://ted.europa.eu/en/notice/-/detail/226905-2025)
- **Saw** 2025-01-21: GSI Helmholtzzentrum für Schwerionenforschung GmbH, fs-Lasersystem für innovative Beschichtungstechnologie und Ultrakurzzeit-Spektroskopie (2024 FGI 0015). [source](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx)  
  **Predicted** If a Thüringen ERDF research-equipment project (funding line FGI) appears with its project number in the open list of operations, expect a TED tender from the beneficiary quoting the number within 365 days. (Cautious setting 180 days, wide setting 540 days.). Window closes 2026-01-21.  
  **Happened** 2025-03-17, 55 days later: GSI Helmholtzzentrum für Schwerionenforschung GmbH, Femtosekunden-Lasersystem für innovative Beschichtungstechnologie und Ultrakurzzeit-Spektroskopie. [ted:170472-2025](https://ted.europa.eu/en/notice/-/detail/170472-2025)
- **Saw** 2025-01-21: Fraunhofer Gesellschaft zur Förderung der angewandten Forschung e.V., Chemische Rohstoff- und Bauteilanalyse zur Entwicklung hochkomplex dotierter Keramik (2023 FGI 0003). [source](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx)  
  **Predicted** If a Thüringen ERDF research-equipment project (funding line FGI) appears with its project number in the open list of operations, expect a TED tender from the beneficiary quoting the number within 365 days. (Cautious setting 180 days, wide setting 540 days.). Window closes 2026-01-21.  
  **Happened** 2025-04-22, 91 days later: Fraunhofer-Gesellschaft zur Förderung der angewandten Forschung e.V., IKTS, PR923312 ICP-MS mit Wartung (OV). [ted:260059-2025](https://ted.europa.eu/en/notice/-/detail/260059-2025)
- **Saw** 2025-01-21: Leibniz-Institut für Naturstoff-Forschung und Infektionsbiologie e.V. - Hans-Knöll-Institut, Integriertes Substanzmanagementsystem zur beschleunigten Entdeckung von Antiinfektiva (2024 FGI 0022). [source](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx)  
  **Predicted** If a Thüringen ERDF research-equipment project (funding line FGI) appears with its project number in the open list of operations, expect a TED tender from the beneficiary quoting the number within 365 days. (Cautious setting 180 days, wide setting 540 days.). Window closes 2026-01-21.  
  **Happened** 2025-02-04, 14 days later: Leibniz-Institut für Naturstoff-Forschung und Infektionsbiologie e. V. HKI, Lieferung Automatisierte Probenlagerung. [ted:76416-2025](https://ted.europa.eu/en/notice/-/detail/76416-2025)
- **Saw** 2025-01-21: Technische Universität Ilmenau, CAVE @ I3TC (2022 FGI 0001). [source](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx)  
  **Predicted** If a Thüringen ERDF research-equipment project (funding line FGI) appears with its project number in the open list of operations, expect a TED tender from the beneficiary quoting the number within 365 days. (Cautious setting 180 days, wide setting 540 days.). Window closes 2026-01-21.  
  **Happened** 2025-05-15, 114 days later: Technische Universität Ilmenau, Dezernat Finanzen, Zentrale Vergabestelle, Erweiterung Visualisierungscluster der CAVE @ I3TC. [ted:313402-2025](https://ted.europa.eu/en/notice/-/detail/313402-2025)

Signals with no tender (false alarms): 2025-01-21 Bauhaus-Universität Weimar (2022 FGI 0020); 2025-01-21 Friedrich-Schiller-Universität (2024 FGI 0004); 2025-01-21 Institut für Bioprozess- und Analysenmesstechnik e.V. (2023 FGI 0013).
Tenders with no signal (misses): [ted:828059-2026](https://ted.europa.eu/en/notice/-/detail/828059-2026) 2026-11-27; [ted:820568-2026](https://ted.europa.eu/en/notice/-/detail/820568-2026) 2026-11-26; [ted:822042-2026](https://ted.europa.eu/en/notice/-/detail/822042-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Thüringen ERDF project numbers", "n_signals": 77, "hit_rate": 0.4156, "median_lead_days": -59, "baseline": null, "verdict": "PARTIAL", "text": "32 of 77 FGI projects have a TED competition notice quoting the number, but 34 of 55 tenders came before the list showed the number"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-de-thueringen-efre.jsonl (238 tenders). Thresholds: lab/bench.py, top of file.
