# PARTIAL: Italy: Consip tender plan (Piano Gare), health rows

**Idea.** The national purchasing body publishes a yearly plan naming each framework tender and its planned quarter; the contract notice follows.
**Rule.** If the Consip plan lists a health tender as planned, expect a TED contract notice from Consip naming that object within 365 days of the plan.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Consip Piano Gare 2025 (first version) and Piano Gare 2026 (first version), health pages

**Verdict: PARTIAL.** fails: enough signals (9 scoreable signals (need 30)); fails: holds after the cut date (cut 2025-01-27: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 19 in the file, 9 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 9 of 9 (95% interval 70% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 100%; n=9) |
| Baseline 2: matched organisations without the signal | 18% (5 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.41 (95% interval 1.25 to 9.35) |
| Lift over matched organisations | 4.52 (95% interval 1.35 to 15.18) |
| Lead time (signal to tender) | median 240.0 days; middle half 149.0 to 277.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 237; caught 27 (11%); missed 210 |
| Of those in Viran's dataset | 7 in scope, 2 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 9 | 67% (6) | 9.3% (22 of 237) | 2.45 |
| balanced | 365 | 9 | 100% (9) | 11% (27 of 237) | 3.41 |
| wide | 540 | 9 | 100% (9) | 13% (30 of 237) | 2.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 9 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 70% to 100% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.41 (95% interval 1.25 to 9.35) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.52 (95% interval 1.35 to 15.18) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 10 of 19 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 240.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-27: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 19. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-27: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-27: Consip S.p.A., AQ PET/TC (Tomografi Computerizzati) | Piano Gare 2025, health pages, planned publication quarter IV 2025. [source](https://web.archive.org/web/20250127220215/https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf)  
  **Predicted** If the Consip plan lists a health tender as planned, expect a TED contract notice from Consip naming that object within 365 days of the plan. Window closes 2026-01-27.  
  **Happened** 2025-09-24, 240 days later: Consip S.p.A., ID 2898 Inail AQ Strumentale edizione 2. Accordo Quadro per l’acquisizione di servizi di sviluppo, manutenzione, parametrizzazione e personalizzazione di software, supporto tecnologico e supporto specialistico sui sistemi dell’Area Strumentale a favore di INAIL. [ted:625683-2025](https://ted.europa.eu/en/notice/-/detail/625683-2025)
- **Saw** 2025-01-27: Consip S.p.A., AQ Sanità digitale - data governance ed AI | Piano Gare 2025, health pages, planned publication quarter II 2025. [source](https://web.archive.org/web/20250127220215/https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf)  
  **Predicted** If the Consip plan lists a health tender as planned, expect a TED contract notice from Consip naming that object within 365 days of the plan. Window closes 2026-01-27.  
  **Happened** 2025-06-25, 149 days later: Consip S.p.A., AQ SANITA’ DIGITALE - DATA GOVERNANCE E ARTIFICIAL INTELLIGENCE ID 2837. [ted:410339-2025](https://ted.europa.eu/en/notice/-/detail/410339-2025)
- **Saw** 2025-01-27: Consip S.p.A., AQ Gamma Camere e Gamma Camere/TC (Tomografo Computerizzato) | Piano Gare 2025, health pages, planned publication quarter IV 2025. [source](https://web.archive.org/web/20250127220215/https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf)  
  **Predicted** If the Consip plan lists a health tender as planned, expect a TED contract notice from Consip naming that object within 365 days of the plan. Window closes 2026-01-27.  
  **Happened** 2025-10-31, 277 days later: Consip S.p.A., AQ Sistemi Gamma Camera/TC ID 2889. [ted:720856-2025](https://ted.europa.eu/en/notice/-/detail/720856-2025)
- **Saw** 2025-01-27: Consip S.p.A., AQ Sistemi di chirurgia robotica mininvasiva video-assistita | Piano Gare 2025, health pages, planned publication quarter I 2025. [source](https://web.archive.org/web/20250127220215/https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf)  
  **Predicted** If the Consip plan lists a health tender as planned, expect a TED contract notice from Consip naming that object within 365 days of the plan. Window closes 2026-01-27.  
  **Happened** 2025-02-03, 7 days later: Consip spa, AQ Sistemi di chirurgia robotica mininvasiva video-assistita per le Pubbliche Amministrazioni, ed. 1. [ted:72001-2025](https://ted.europa.eu/en/notice/-/detail/72001-2025)
- **Saw** 2025-01-27: Consip S.p.A., AQ Sanità digitale - supporto strategico | Piano Gare 2025, health pages, planned publication quarter IV 2025. [source](https://web.archive.org/web/20250127220215/https://www.consip.it/sites/default/files/documenti/Piano%20gare%202025.pdf)  
  **Predicted** If the Consip plan lists a health tender as planned, expect a TED contract notice from Consip naming that object within 365 days of the plan. Window closes 2026-01-27.  
  **Happened** 2025-12-16, 323 days later: Consip S.p.A., SANITA’ DIGITALE – SUPPORTO STRATEGICO E HTA ID 2884. [ted:836758-2025](https://ted.europa.eu/en/notice/-/detail/836758-2025)
Tenders with no signal (misses): [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27; [ted:826233-2026](https://ted.europa.eu/en/notice/-/detail/826233-2026) 2026-11-27; [ted:822914-2026](https://ted.europa.eu/en/notice/-/detail/822914-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/cpb-calendars.md; signals_summary.csv row cpb-calendars", "n_signals": 16, "hit_rate": 0.94, "median_lead_days": 197, "baseline": null, "verdict": "PROVEN", "text": "15 of 16 planned health rows became a notice (14 dated pairs, median 197 days, range 56 to 323); robotic surgery excluded because its prior notice came before the plan; 3 rows of the 2026 plan still open (due Q4 2026); 9 of 14 had no prior information notice on TED"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
