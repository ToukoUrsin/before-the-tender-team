# PROVEN: TED prior notices with a planned date: plain prior information notices

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 27598 in the file, 24216 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 16793 of 24216 (95% interval 69% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 69%; n=24022) |
| Baseline 2: matched organisations without the signal | 11% (7138 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 2.12 (95% interval 2.08 to 2.16) |
| Lift over matched organisations | 6.57 (95% interval 6.33 to 6.83) |
| Lead time (signal to tender) | median 31.0 days; middle half 11.0 to 73.0; 51% at least 30 days ahead (n=16793) |
| Real tenders in scope | 316354; caught 37632 (12%); missed 278722 |
| Of those in Viran's dataset | 4391 in scope, 790 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 25541 | 58% (14744) | 8.7% (27427 of 316354) | 2.27 |
| balanced | 90 | 24216 | 69% (16793) | 12% (37632 of 316354) | 2.12 |
| wide | 270 | 20108 | 79% (15867) | 15% (48843 of 316354) | 1.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24216 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 69% to 70% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.12 (95% interval 2.08 to 2.16) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.57 (95% interval 6.33 to 6.83) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-20: before 69% (11739 of 16972), after 70% (5054 of 7244)

## Leakage
- Signals with any linked tender: 20760. Tender on or before the signal (and none after): 283. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2968 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 27598.

## Out of time
- cut 2025-08-20: before 69% (11739 of 16972), after 70% (5054 of 7244). Holds.

## Organisations
- 5128 organisations in the signals, 5126 found as buyers in the corpus (1723 exact name, 2 by name inside name, 0 by key words, 3401 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Varuförsörjningen, Sweden – Medical equipments – RFI Intubering och tillbehör - PFAS och nyheter | planned date of the contract notice (BT-127): 2024-05-15 | notice type pin-only (75935-2024). [source](https://ted.europa.eu/en/notice/-/detail/75935-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-08-13.  
  **Happened** 2024-03-07, 31 days later: Region Uppsala, Blåsvolymmätare ramavtal. [ted:140053-2024](https://ted.europa.eu/en/notice/-/detail/140053-2024)
- **Saw** 2024-02-15: European Parliament, PERS - Directorate-General for Personnel, Belgium – Ophthalmologist services – Prestations de services dans le domaine de l’ophtalmologie au sein des cabinets médicaux du Parlement européen : Lot 1 : Bruxelles ; Lot 2 : Luxembourg | planned date of the contract notice (BT-127): 2024-02-16 | notice type pin-only (95635-2024). [source](https://ted.europa.eu/en/notice/-/detail/95635-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-05-16.  
  **Happened** 2024-02-26, 11 days later: European Parliament, PERS - Directorate-General for Personnel, Prestations de services dans le domaine de l’ophtalmologie au sein des cabinets médicaux du Parlement européen : Lot 1 : Bruxelles ; Lot 2 : Luxembourg. [ted:116293-2024](https://ted.europa.eu/en/notice/-/detail/116293-2024)
- **Saw** 2024-07-29: Liepājas valstspilsētas pašvaldība, Latvia – Architectural, construction, engineering and inspection services – Būvniecības ieceres dokumentācijas izstrāde objektam “Gājēju celiņa un invalīdu autostāvvietu izbūve Viršu ielā 9/11, Liepājā” | planned date of the contract notice (BT-127): 2024-08-16 | notice type pin-only (455150-2024). [source](https://ted.europa.eu/en/notice/-/detail/455150-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-11-14.  
  **Happened** 2024-08-02, 4 days later: Liepājas valstspilsētas pašvaldība, Būvniecības ieceres dokumentācijas izstrāde un autoruzraudzība objektam “Piemares pamatskolas  vienkāršota telpu grupu (sanmezglu) pārbūve Lazaretes ielā 8, Liepājā”. [ted:465225-2024](https://ted.europa.eu/en/notice/-/detail/465225-2024)
- **Saw** 2024-11-08: SYKEHUSINNKJØP HF, Norway – Pharmaceutical products – Prior information notice: 2614 PAH | planned date of the contract notice (BT-127): 2025-04-01 | notice type pin-only (683009-2024). [source](https://ted.europa.eu/en/notice/-/detail/683009-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-06-30.  
  **Happened** 2025-01-20, 73 days later: SYKEHUSINNKJØP HF, 2563 Mumps, Measles and Rubella (MMR). [ted:37261-2025](https://ted.europa.eu/en/notice/-/detail/37261-2025)
- **Saw** 2024-12-16: Bratislavské centrum služieb, Slovakia – Cleaning products – Čistiace a hygienické prostriedky | planned date of the contract notice (BT-127): 2025-01-31 | notice type pin-only (769765-2024). [source](https://ted.europa.eu/en/notice/-/detail/769765-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-01.  
  **Happened** 2025-04-28, 133 days later: Odvoz a likvidácia odpadu a.s. v skratke: OLO a.s., Kvapaliny do vozidiel a strojno-technologických zariadení. [ted:272200-2025](https://ted.europa.eu/en/notice/-/detail/272200-2025)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-08-28 LAWOG Gemeinn. Landeswohnungsgen. für OÖ für den Verein Schülerheim der HTBLA Hallstatt (517117-2024); 2025-06-30 Gemeente Den Haag (419773-2025).
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
