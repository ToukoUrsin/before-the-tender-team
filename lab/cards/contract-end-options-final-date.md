# DEAD: Contract end date, contracts with option periods, counted from the last option

**Idea.** The end date predicts the re-tender; option periods move it. This card isolates one case.
**Rule.** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.09, interval 0.91 to 1.29, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 5000 in the file, 169 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 107 of 169 (95% interval 56% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 58% (organisation level; after the signal: 63%; n=169) |
| Baseline 2: matched organisations without the signal | 15% (5998 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 1.09 (95% interval 0.91 to 1.29) |
| Lift over matched organisations | 4.15 (95% interval 2.86 to 6.02) |
| Lead time (signal to tender) | median 402.0 days; middle half 253.5 to 534.0; 96% at least 30 days ahead (n=107) |
| Real tenders in scope | 251001; caught 2029 (0.8%); missed 248972 |
| Of those in Viran's dataset | 2741 in scope, 32 caught |

## What to tune: how far around the end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-180, 60] | 188 | 52% (98) | 0.4% (1015 of 251001) | 1.14 |
| balanced | 90 | 169 | 63% (107) | 0.8% (2029 of 251001) | 1.09 |
| wide | [-540, 180] | 99 | 72% (71) | 1.4% (3566 of 251001) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 169 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 56% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.91 to 1.29) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.15 (95% interval 2.86 to 6.02) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 402.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-06: before 66% (79 of 119), after 56% (28 of 50)

## Leakage
- Signals with any linked tender: 661. Tender on or before the signal (and none after): 24. Same procedure as the signal: 2. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 5000.

## Out of time
- cut 2024-09-06: before 66% (79 of 119), after 56% (28 of 50). Holds.

## Organisations
- 2895 organisations in the signals, 2895 found as buyers in the corpus (2895 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-31: CALAFELL EMPRESA MUNICIPAL DE SERVEIS, S.A., Award notice: 8/2024-ORH - Servicio de catering de las guarderías municipales de Calafell. Term 11 months, ends 2025-06-23; renewals allowed (up to 1).. [source](https://ted.europa.eu/en/notice/-/detail/460151-2024)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months). Window closes 2026-08-22.  
  **Happened** 2026-04-08, 616 days later: CALAFELL EMPRESA MUNICIPAL DE SERVEIS, S.A., 16/2026-ORH - Servicio de catering de las guarderías municipales de Calafell. [ted:239608-2026](https://ted.europa.eu/en/notice/-/detail/239608-2026)
- **Saw** 2024-08-02: DUNAÚJVÁROSI SZENT PANTALEON KÓRHÁZ - RENDELŐINTÉZET, Award notice: Szemészeti anyagok beszerzése. Term 12 months, ends 2025-07-17; renewals allowed (up to 1).. [source](https://ted.europa.eu/en/notice/-/detail/466605-2024)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months). Window closes 2026-10-15.  
  **Happened** 2026-01-14, 530 days later: DUNAÚJVÁROSI SZENT PANTALEON KÓRHÁZ - RENDELŐINTÉZET, Szemészeti anyagok beszerzése. [ted:22846-2026](https://ted.europa.eu/en/notice/-/detail/22846-2026)
- **Saw** 2024-08-05: ÖBB-Technische Services-GmbH, Award notice: (ProVia ID-120115) Lötfitting + Ventilator + Heizstab + Klimaersatzteil + Kleinteile für Bahnanwendung. Term 5 months, ends 2024-12-31; renewals allowed (up to 3).. [source](https://ted.europa.eu/en/notice/-/detail/468815-2024)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months). Window closes 2026-06-30.  
  **Happened** 2025-04-02, 240 days later: ÖBB-Technische Services-GmbH, (ProVia ID-133544) Stromabnehmer und Sekundärmaterial für die ÖBB-Flotte DML. [ted:212568-2025](https://ted.europa.eu/en/notice/-/detail/212568-2025)
- **Saw** 2025-03-28: Deutsches Elektronen-Synchrotron DESY, Award notice: Workflowgesteuertes Informations- und Bestellsystem für das DESY in Hamburg und Zeuthen. Term 6 months, ends 2025-09-25; renewals allowed (up to 1).. [source](https://ted.europa.eu/en/notice/-/detail/201400-2025)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months). Window closes 2026-06-25.  
  **Happened** 2026-05-04, 402 days later: Deutsches Elektronen-Synchrotron DESY, Erwerb von Kauflizenzen für eine Unified Endpoint Management (UEM) Lösung für Microsoft-Windows-basierte Rechner zum On-Premises-Betrieb. [ted:300245-2026](https://ted.europa.eu/en/notice/-/detail/300245-2026)
- **Saw** 2025-08-01: KIVING Ingatlangazdálkodó és Beruházásszervező Korlátolt Felelősségű Társaság, Award notice: Országos kaszálás és egyéb szolgáltatások - 2024. Term 8 months, ends 2025-11-30; renewals allowed (up to 1).. [source](https://ted.europa.eu/en/notice/-/detail/506646-2025)  
  **Predicted** If an award notice states the end date and allows renewals, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after the end of the last renewal (each renewal taken as the base term, at most 12 months). Window closes 2026-10-27.  
  **Happened** 2025-11-20, 111 days later: KIVING Ingatlangazdálkodó és Beruházásszervező Korlátolt Felelősségű Társaság, Országos fűkaszálás és bozótirtás-DBR. [ted:772294-2025](https://ted.europa.eu/en/notice/-/detail/772294-2025)

Signals with no tender (false alarms): 2024-02-20 DB Netz AG (Bukr 16); 2024-07-03 Tuomi Logistiikka Oy; 2025-08-01 Kaposvár Megyei Jogú Város Önkormányzata.
Tenders with no signal (misses): [ted:824577-2026](https://ted.europa.eu/en/notice/-/detail/824577-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824589-2026](https://ted.europa.eu/en/notice/-/detail/824589-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
