# PARTIAL: Hospital building works, then imaging equipment

**Idea.** A buyer that tenders construction of a health building will equip it, so an imaging tender (CT, MRI, X-ray, ultrasound) follows.
**Rule.** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices with CPV 45215 (construction work for buildings relating to health and social services)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.11 (95% interval 1.05 to 1.19) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.67 (95% interval 0.64 to 0.70) over a baseline of 47%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-02-26: before 32% (1360 of 4310), after 31% (576 of 1845))

| | |
|---|---|
| Signals | 8823 in the file, 6155 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 1936 of 6155 (95% interval 30% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 31%; n=4866) |
| Baseline 2: matched organisations without the signal | 47% (919 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.11 (95% interval 1.05 to 1.19) |
| Lift over matched organisations | 0.67 (95% interval 0.64 to 0.70) |
| Lead time (signal to tender) | median 148.0 days; middle half 49.0 to 315.0; 82% at least 30 days ahead (n=1936) |
| Real tenders in scope | 7413; caught 4604 (62%); missed 2809 |
| Of those in Viran's dataset | 112 in scope, 66 caught |

## What to tune: how long we wait for the equipment call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 8823 | 28% (2435) | 47% (3484 of 7413) | 1.11 |
| balanced | 730 | 6155 | 31% (1936) | 62% (4604 of 7413) | 1.11 |
| wide | 1095 | 3788 | 34% (1293) | 70% (5199 of 7413) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6155 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 30% to 33% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 1.05 to 1.19) over a baseline of 28%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.67 (95% interval 0.64 to 0.70) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 148.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-26: before 32% (1360 of 4310), after 31% (576 of 1845)

## Leakage
- Signals with any linked tender: 3239. Tender on or before the signal (and none after): 0. Same procedure as the signal: 146. Share not ahead: 0.8%.
- Hits inside 7 days: 88 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8823.

## Out of time
- cut 2024-02-26: before 32% (1360 of 4310), after 31% (576 of 1845). Does not hold.

## Organisations
- 2463 organisations in the signals, 2463 found as buyers in the corpus (2463 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-12: Secretaria General del Servicio de Salud de Castilla-La Mancha, Health building works: Obras de construcción del nuevo Hospital de Puertollano. [source](https://ted.europa.eu/en/notice/-/detail/515352-2021)  
  **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2023-10-12.  
  **Happened** 2022-03-09, 148 days later: Secretaria General del Servicio de Salud de Castilla-La Mancha, Adquisición, instalación, mantenimiento y puesta en marcha de 37 arcos quirúrgicos con destino a los distintos hospitales del SESCAM. [ted:123894-2022](https://ted.europa.eu/en/notice/-/detail/123894-2022)
- **Saw** 2022-10-28: Kliniken HochFranken, Health building works: Sterilisatoren, Reinigungs- und Desinfektionsgeräte, Zentrale Dosiermittelanlage. [source](https://ted.europa.eu/en/notice/-/detail/593230-2022)  
  **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2024-10-27.  
  **Happened** 2023-09-08, 315 days later: Kliniken HochFranken, Radiologische Großgeräte. [ted:539747-2023](https://ted.europa.eu/en/notice/-/detail/539747-2023)
- **Saw** 2022-12-16: Gesundheitszentrum Wetterau gGmbH, Health building works: Hochwaldkrankenhaus Bad Nauheim 4. Bauabschnitt Umbau Labor u. Radiologie: Dachabdichtungsarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/701104-2022)  
  **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2024-12-15.  
  **Happened** 2023-02-03, 49 days later: Gesundheitszentrum Wetterau gGmbH, Hochwaldkrankenhaus Bad Nauheim 4. Bauabschnitt Umbau Labor u. Radiologie: Angiographieanlage. [ted:70350-2023](https://ted.europa.eu/en/notice/-/detail/70350-2023)
- **Saw** 2023-05-17: St-Josefs-Hospital Cloppenburg gGmbH, Health building works: CLP-2.TA-A-016/05/23 WDVS-Wärmedämmverbundsystem. [source](https://ted.europa.eu/en/notice/-/detail/294800-2023)  
  **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2025-05-16.  
  **Happened** 2024-09-09, 481 days later: St. Josefs-Hospital Cloppenburg gGmbH, St. Josefs-Hospital Cloppenburg - 1. BA, 2. TA neu. [ted:538959-2024](https://ted.europa.eu/en/notice/-/detail/538959-2024)
- **Saw** 2024-09-10: Universitätsklinikum Düsseldorf, Health building works: Bodenbelagsarbeiten ME08 Süd - Sanierung MNR-Klinik. [source](https://ted.europa.eu/en/notice/-/detail/541653-2024)  
  **Predicted** If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days. Window closes 2026-09-10.  
  **Happened** 2024-09-23, 13 days later: EK-UNICO GmbH, C-Bögen. [ted:569805-2024](https://ted.europa.eu/en/notice/-/detail/569805-2024)

Signals with no tender (false alarms): 2021-01-04 Gmina Miasta Gdańska – Urząd Miejski w Gdańsku; 2022-08-22 Kreiskrankenhaus Demmin GmbH; 2024-01-29 Psychiatrická nemocnica Veľké Zálužie.
Tenders with no signal (misses): [ted:825564-2026](https://ted.europa.eu/en/notice/-/detail/825564-2026) 2026-11-27; [ted:821276-2026](https://ted.europa.eu/en/notice/-/detail/821276-2026) 2026-11-26; [ted:822514-2026](https://ted.europa.eu/en/notice/-/detail/822514-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
