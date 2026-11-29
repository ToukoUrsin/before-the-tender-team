# PARTIAL: A construction works tender ends with no winner, and the same works come back

**Idea.** A works tender that ends without a winner leaves the building need in place, so the buyer calls again.
**Rule.** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), construction works (CPV 45), no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 23.0 days (need 30))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 1993 of 6000 (95% interval 32% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.5% (organisation level; after the signal: 33%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.1% (7069 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 5.09 (95% interval 4.60 to 5.64) |
| Lift over matched organisations | 337.88 (95% interval 150.71 to 757.49) |
| Lead time (signal to tender) | median 23.0 days; middle half 8.0 to 62.0; 43% at least 30 days ahead (n=1993) |
| Real tenders in scope | 313133; caught 4449 (1.4%); missed 308684 |
| Of those in Viran's dataset | 2537 in scope, 20 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 28% (1659) | 1.0% (3155 of 313133) | 6.02 |
| balanced | 180 | 6000 | 33% (1993) | 1.4% (4449 of 313133) | 5.09 |
| wide | 365 | 4873 | 37% (1796) | 1.9% (5821 of 313133) | 3.66 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 32% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.09 (95% interval 4.60 to 5.64) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 337.88 (95% interval 150.71 to 757.49) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 23.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-22: before 33% (1408 of 4204), after 33% (585 of 1796)

## Leakage
- Signals with any linked tender: 2255. Tender on or before the signal (and none after): 0. Same procedure as the signal: 26. Share not ahead: 0.7%.
- Hits inside 7 days: 428 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-08-22: before 33% (1408 of 4204), after 33% (585 of 1796). Holds.

## Organisations
- 3138 organisations in the signals, 3138 found as buyers in the corpus (3138 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-28: Landkreis Dingolfing-Landau, Result notice, no winner in any lot (only one admissible tender): Dachabdichtungsarbeiten DIN 18336. [source](https://ted.europa.eu/en/notice/-/detail/185625-2024)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-09-24.  
  **Happened** 2024-04-05, 8 days later: Landkreis Dingolfing-Landau, Dachabdichtungsarbeiten nach DIN 18336. [ted:200432-2024](https://ted.europa.eu/en/notice/-/detail/200432-2024)
- **Saw** 2024-08-08: Communauté de Communes du Grand Langres, Result notice, no winner in any lot (several reasons): Aménagement de deux écoles au bâtiment 22 de la Citadelle de Langres comprenant 16 lots (du numéro 2 au numéro 17). [source](https://ted.europa.eu/en/notice/-/detail/477609-2024)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-02-04.  
  **Happened** 2024-10-09, 62 days later: COMMUNAUTE DE COMMUNES DU GRAND LANGRES, Aménagement de deux écoles au bâtiment 22 de la Citadelle de Langres. [ted:606739-2024](https://ted.europa.eu/en/notice/-/detail/606739-2024)
- **Saw** 2024-08-26: Bau- und Liegenschaftsbetrieb NRW Zentrale, Result notice, no winner in any lot (all tenders rejected): BLB NRW Z/NL Köln/Technisches Gebäudemanagement TGM 100-23-00262/ Los 2: Heizung Sanitär, hier: Regionallos 2.6. [source](https://ted.europa.eu/en/notice/-/detail/509066-2024)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-02-22.  
  **Happened** 2024-12-23, 119 days later: Bau- und Liegenschaftsbetrieb NRW Zentrale, BLB NRW Z/NL Köln/Technisches Gebäudemanagement TGM 100-24-00103/ Los 4: Elektro, hier: Regionallos 4.5. [ted:787270-2024](https://ted.europa.eu/en/notice/-/detail/787270-2024)
- **Saw** 2025-01-13: Stadt Bamberg / Zentrale Beschaffungs- und Vergabestelle, Result notice, no winner in any lot (no tenders received): Barockflügel Schloss Geyerswörth - Elektroarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/20498-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-07-12.  
  **Happened** 2025-01-16, 3 days later: Stadt Bamberg / Zentrale Beschaffungs- und Vergabestelle im Auftrag des Immobilienmanagement Abt. Hochbau, Barockflügel Schloss Geyerswörth - Elektroarbeiten II. [ted:31323-2025](https://ted.europa.eu/en/notice/-/detail/31323-2025)
- **Saw** 2025-08-18: AQUABIS SA BISTRITA-NASAUD, Result notice, no winner in any lot (all tenders rejected): CL 9: Construire/ reabilitare/ modernizare surse de apa (captare, tratare) Beclean, Sangeorz-Bai, Anies, Rebra, Tarlisua, Zagra, Sieu, Runcu Salvei. [source](https://ted.europa.eu/en/notice/-/detail/535782-2025)  
  **Predicted** If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-14.  
  **Happened** 2025-09-10, 23 days later: AQUABIS SA BISTRITA-NASAUD, CL 9: Construire/ reabilitare/ modernizare surse de apa (captare, tratare) Beclean, Sangeorz-Bai, Anies, Rebra, Tarlisua, Zagra, Sieu, Runcu Salvei. [ted:589639-2025](https://ted.europa.eu/en/notice/-/detail/589639-2025)

Signals with no tender (false alarms): 2024-01-02 Gulbenes novada pašvaldība; 2024-10-17 Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság; 2025-07-28 Regionalverband Saarbrücken.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
