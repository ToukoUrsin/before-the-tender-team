# PARTIAL: Romania: PAAP lines for medical and laboratory supplies (CPV 33, 38)

**Idea.** The buyer must publish its annual procurement plan (PAAP) in SEAP; each plan line with a published procedure is a tender announced in advance.
**Rule.** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SEAP public list of annual procurement plans (PAAP), every published version

**Verdict: PARTIAL.** fails: hit rate (15%, 95% interval 6.5% to 30% (lower end must reach 10%)); fails: lead time (median 12.0 days (need 30))

| | |
|---|---|
| Signals | 35 in the file, 34 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 5 of 34 (95% interval 6.5% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 2.4% (20 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 10.38 (95% interval 1.83 to 59.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 5 codes ever seen in a notice |
| Lead time (signal to tender) | median 12.0 days; middle half 8.0 to 39.0; 40% at least 30 days ahead (n=5) |
| Real tenders in scope | 179; caught 5 (2.8%); missed 174 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 35 | 14% (5) | 2.8% (5 of 179) | 0.80 |
| balanced | 365 | 34 | 15% (5) | 2.8% (5 of 179) | n/a |
| wide | 540 | 31 | 13% (4) | 2.8% (5 of 179) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34 scoreable signals (need 30)
- FAIL **hit rate**: 15%, 95% interval 6.5% to 30% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 5 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 12.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-09: before 8.3% (2 of 24), after 30% (3 of 10)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-04-09: before 8.3% (2 of 24), after 30% (3 of 10). Holds.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 6 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-10: JUDETUL GIURGIU, Furnizare echipamente destinate reducerii riscului de infectii nosocomiale intraspitalicesti si pentru igiena spatiilor (PAAPD1530963; Licitatie deschisa; planned start 2025-01-10) (ROPAAP-4938042-2025-PAAPD1530963). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100186131)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-01-10.  
  **Happened** 2025-02-18, 39 days later: JUDETUL GIURGIU, Echipamente destinate reducerii riscului de infecții nosocomiale intraspitalicești și pentru igiena spațiilor
 în cadrul proiectului “Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul Județean de Urgență Giurgiu”
LOT 1, 2,3. [seap:CN1077881](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191133)
- **Saw** 2025-04-09: JUDETUL GIURGIU, Furnizare: „Echipamente de laborator”  în cadrul proiectului „Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul de Pneumoftiziologie Izvoru” (PAAPD1551947; Procedura simplificata; planned start 2025-04-09) (ROPAAP-4938042-2025-PAAPD1551947). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100191070)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-04-09.  
  **Happened** 2025-05-19, 40 days later: JUDETUL GIURGIU, Furnizare „Echipamente de laborator”  în cadrul proiectului „Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul de Pneumoftiziologie Izvoru” finanțat prin Planul National de Redresare și Reziliență. [seap:SCN1162804](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100225568)
- **Saw** 2025-05-07: JUDETUL GIURGIU, ”Diverse echipamente pentru laborator”, în cadrul proiectului  “Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul Județean  de Urgență Giurgiu” finanțat prin Planul Nați (PAAPD1558717; Procedura simplificata; planned start 2025-05-07) (ROPAAP-4938042-2025-PAAPD1558717). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192625)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-05-19, 12 days later: JUDETUL GIURGIU, ”Diverse echipamente pentru laborator”, în cadrul proiectului  “Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul Județean  de Urgență Giurgiu” finanțat prin Planul Național de Redresare și Reziliență. [seap:SCN1162812](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100225576)
- **Saw** 2025-05-13: JUDETUL GIURGIU, Furnizare „Sistem digital de monitorizare a protocolului de igienă a mâinilor pentru a preveni infectiile nosocomiale” (PAAPD1559242; Licitatie deschisa; planned start 2025-05-14) (ROPAAP-4938042-2025-PAAPD1559242). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192877)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-05-13.  
  **Happened** 2025-05-21, 8 days later: JUDETUL GIURGIU, Furnizare „Sistem digital de monitorizare a protocolului de igienă a mâinilor” în cadrul proiectului „Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul de Pneumoftiziologie Izvoru” finanțat prin Planul National de Redresare și Reziliență. [seap:CN1081359](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100195821)
- **Saw** 2025-11-12: JUDETUL GIURGIU, „Sistem digital de monitorizare a protocolului de igienă a mâinilor pentru a preveni infecțiile nosocomiale” (PAAPD1575970; Licitatie deschisa; planned start 2025-11-12) (ROPAAP-4938042-2025-PAAPD1575970). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100199778)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect that buyer's contract notice in SEAP that names this plan line within 365 days. Window closes 2026-11-12.  
  **Happened** 2025-11-17, 5 days later: JUDETUL GIURGIU, „Sistem digital de monitorizare a protocolului de igienă a mâinilor pentru a preveni infecțiile nosocomiale”  în cadrul proiectului „Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul de Pneumoftiziologie Izvoru” finanțat prin Planul National de Redresare și Reziliență. [seap:CN1087489](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100202418)

Signals with no tender (false alarms): 2025-05-08 Compania APA Brasov (ROPAAP-R1096128-2025-PAAPD1525039); 2024-12-19 Spital Orasenesc Gura Humorului (ROPAAP-5347770-2025-PAAPD1522327); 2024-12-19 Spital Orasenesc Gura Humorului (ROPAAP-5347770-2025-PAAPD1522513).
Tenders with no signal (misses): [seap:SCN1182686](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247980) 2026-11-27; [seap:CN1098674](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100214624) 2026-11-25; [seap:CN1098449](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100214361) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-12-02 to 2026-11-27; plus lab/corpus_extra/w4pe-ro-seap-notices.jsonl (485 tenders). Thresholds: lab/bench.py, top of file.
