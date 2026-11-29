# PROVEN: Norway: Doffin planning notices for medical and laboratory purchases, matched to a later competition notice by buyer and three object words of the title

**Idea.** A Norwegian hospital buyer publishes an advisory notice or a market dialogue for medical or laboratory equipment on Doffin; the same buyer later publishes the competition with three of the words that name the purchase in the planning notice's title.
**Rule.** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin, Norway's national notice portal (all notice types, EU-level and national)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 623 in the file, 443 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 238 of 443 (95% interval 49% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.9% (organisation level; after the signal: 54%; n=443) |
| Baseline 2: matched organisations without the signal | 0.1% (114 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 6.70 (95% interval 4.83 to 9.28) |
| Lift over matched organisations | 340.71 (95% interval 32.74 to 3545.51) |
| Lead time (signal to tender) | median 104.0 days; middle half 57.0 to 178.8; 89% at least 30 days ahead (n=238) |
| Real tenders in scope | 27830; caught 428 (1.5%); missed 27402 |
| Of those in Viran's dataset | 467 in scope, 21 caught |

## What to tune: how long we wait for the competition notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 525 | 40% (212) | 1.2% (322 of 27830) | 5.88 |
| balanced | 365 | 443 | 54% (238) | 1.5% (428 of 27830) | 6.70 |
| wide | 540 | 366 | 57% (210) | 1.6% (456 of 27830) | 6.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 443 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 49% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.70 (95% interval 4.83 to 9.28) over a baseline of 7.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 340.71 (95% interval 32.74 to 3545.51) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 104.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-05: before 56% (174 of 311), after 48% (64 of 132)

## Leakage
- Signals with any linked tender: 329. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-05: before 56% (174 of 311), after 48% (64 of 132). Holds.

## Organisations
- 79 organisations in the signals, 79 found as buyers in the corpus (41 exact name, 0 by name inside name, 0 by key words, 38 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-24: Finnut AS, Veiledende kunngjøring: medisinsk forbruksmateriell, medisinteknisk utstyr og laboratorieteknisk utstyr | advisory notice | also on TED (DOFFIN:2023-101405). [source](https://doffin.no/notices/2023-101405)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2024-11-23.  
  **Happened** 2024-03-07, 104 days later: Finnut AS, Medisinsk forbruksmateriell, medisinteknisk utstyr og laboratorieteknisk utstyr: 22 kommuner i Nord-Norge. [doffin:2024-103392](https://doffin.no/notices/2024-103392)
- **Saw** 2024-03-26: SYKEHUSINNKJØP HF, Markedsdialog: Sprøytepumper, volumpumper og "rack" til Nye UNN Narvik | advisory notice | also on TED (DOFFIN:2024-104555). [source](https://doffin.no/notices/2024-104555)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2025-03-26.  
  **Happened** 2024-11-28, 247 days later: SYKEHUSINNKJØP HF, Trinn 1 Kvalifikasjonsfase: Infusjonsutstyr til Universitetssykehuset Nord Norge (UNN) HF, Narvik. [doffin:2024-117119](https://doffin.no/notices/2024-117119)
- **Saw** 2024-08-12: Møre og Romsdal Fylkeskommune, 2024-075 Markedsdialog - Renholdsprodukter og -maskiner til Møre og Romsdal fylkeskommune | advisory notice | also on TED (DOFFIN:2024-111512). [source](https://doffin.no/notices/2024-111512)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2025-08-12.  
  **Happened** 2025-02-06, 178 days later: Møre og Romsdal Fylkeskommune, 2025-010 Driftskontrakt 1502 Indre Sunnmøre. [doffin:2025-101715](https://doffin.no/notices/2025-101715)
- **Saw** 2025-09-02: Sykehusbygg HF, Veiledende kunngjøring og høring av kravspesifikasjon: Ekstraksjon automasjonsløsning til Klinikk for Laboratoriemedisin ved Oslo universitetssykehus i Livsvitenskapsbygget | advisory notice | also on TED (DOFFIN:2025-112551). [source](https://doffin.no/notices/2025-112551)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2026-09-02.  
  **Happened** 2025-09-30, 28 days later: Sykehusbygg HF, Pipetteringsrobot til forbehandling med instrumentavhengig forbruksmateriell til Klinikk for laboratoriemedisin ved Oslo universitetssykehus HF i Livsvitenskapsbygget. [doffin:2025-113921](https://doffin.no/notices/2025-113921)
- **Saw** 2025-09-15: SYKEHUSINNKJØP HF, Veiledende kunngjøring: spesialfargemaskin til Sykehuset i Vestfold HF | advisory notice | also on TED (DOFFIN:2025-113205). [source](https://doffin.no/notices/2025-113205)  
  **Predicted** If a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2026-09-15.  
  **Happened** 2025-11-11, 57 days later: SYKEHUSINNKJØP HF, Spesialfargemaskin til Sykehuset i Vestfold HF. [doffin:2025-116451](https://doffin.no/notices/2025-116451)

Signals with no tender (false alarms): 2023-01-05 Sykehuset Innlandet HF (DOFFIN:2023-614532); 2024-02-22 SYKEHUSINNKJØP HF (DOFFIN:2024-102569); 2025-03-05 Gjesdal Kommune (DOFFIN:2025-103349).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28; [doffin:2026-118471](https://doffin.no/notices/2026-118471) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/no-doffin-notices.jsonl (64946 tenders). Thresholds: lab/bench.py, top of file.
