# PARTIAL: TED prior notices with a planned date: LVA

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: lead time (median 18.0 days (need 30))

| | |
|---|---|
| Signals | 9277 in the file, 8803 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 87%: 7616 of 8803 (95% interval 86% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 87%; n=8803) |
| Baseline 2: matched organisations without the signal | 11% (110 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 2.55 (95% interval 2.48 to 2.63) |
| Lift over matched organisations | 7.69 (95% interval 7.24 to 8.16) |
| Lead time (signal to tender) | median 18.0 days; middle half 6.0 to 37.0; 32% at least 30 days ahead (n=7616) |
| Real tenders in scope | 17940; caught 12497 (70%); missed 5443 |
| Of those in Viran's dataset | 192 in scope, 72 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 9079 | 75% (6771) | 51% (9206 of 17940) | 3.11 |
| balanced | 90 | 8803 | 87% (7616) | 70% (12497 of 17940) | 2.55 |
| wide | 270 | 7215 | 92% (6628) | 79% (14224 of 17940) | 1.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8803 scoreable signals (need 30)
- PASS **hit rate**: 87%, 95% interval 86% to 87% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.55 (95% interval 2.48 to 2.63) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.69 (95% interval 7.24 to 8.16) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-20: before 86% (5327 of 6166), after 87% (2289 of 2637)

## Leakage
- Signals with any linked tender: 8556. Tender on or before the signal (and none after): 90. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2067 (27%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 9277.

## Out of time
- cut 2025-10-20: before 86% (5327 of 6166), after 87% (2289 of 2637). Holds.

## Organisations
- 412 organisations in the signals, 412 found as buyers in the corpus (34 exact name, 0 by name inside name, 0 by key words, 378 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-15: Aizkraukles novada pašvaldība, Latvia – Construction work – Kalna ielas asfalta seguma atjaunošana | planned date of the contract notice (BT-127): 2024-04-01 | notice type pin-only (27542-2024). [source](https://ted.europa.eu/en/notice/-/detail/27542-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-06-30.  
  **Happened** 2024-02-21, 37 days later: Aizkraukles novada pašvaldība, Artūra Piegāza, Bērzu, Draudzības, Robežu, Ozolu ielas segumu atjaunošana Aizkraukles novadā, Skrīveru pagastā. [ted:107802-2024](https://ted.europa.eu/en/notice/-/detail/107802-2024)
- **Saw** 2024-12-20: Akciju sabiedrība “Latvenergo”, Latvia – Portable computers – Biznesa klases portatīvo datoru pirkums un piegāde 2025.-2026.gadam | planned date of the contract notice (BT-127): 2025-01-24 | notice type pin-rtl (783752-2024). [source](https://ted.europa.eu/en/notice/-/detail/783752-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-04-24.  
  **Happened** 2025-02-24, 66 days later: Akciju sabiedrība “Latvenergo”, Biznesa klases portatīvo datoru pirkums un piegāde 2025.-2026.gadam. [ted:122506-2025](https://ted.europa.eu/en/notice/-/detail/122506-2025)
- **Saw** 2025-05-22: Latvijas Republikas Zemkopības ministrija, Latvia – Auditing services – Lauku atbalsta dienesta kā ELGF un ELFLA maksājumu aģentūras ikgadējā izdevumu sertifikācija | planned date of the contract notice (BT-127): 2025-05-26 | notice type pin-only (330101-2025). [source](https://ted.europa.eu/en/notice/-/detail/330101-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-24.  
  **Happened** 2025-05-28, 6 days later: Latvijas Republikas Zemkopības ministrija, Lauku atbalsta dienesta kā ELGF un ELFLA maksājumu aģentūras ikgadējā izdevumu sertifikācija. [ted:343165-2025](https://ted.europa.eu/en/notice/-/detail/343165-2025)
- **Saw** 2025-06-02: Saldus novada pašvaldība, Latvia – Architectural, construction, engineering and inspection services – Būvuzraudzības pakalpojumi objektā - Skolas ēkas pārbūve Kalnsētas iela 2, Saldū, Saldus novadā | planned date of the contract notice (BT-127): 2025-06-12 | notice type pin-only (350665-2025). [source](https://ted.europa.eu/en/notice/-/detail/350665-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-10.  
  **Happened** 2025-06-20, 18 days later: Saldus novada pašvaldība, Būvuzraudzības pakalpojumi objektā - Skolas ēkas pārbūve Kalnsētas iela 2, Saldū, Saldus novadā. [ted:401548-2025](https://ted.europa.eu/en/notice/-/detail/401548-2025)
- **Saw** 2026-04-21: Gulbenes novada pašvaldība, Latvia – Engineering design services – Paskaidrojuma raksta izstrāde un autoruzraudzība Tirzas pamatskolas vienkāršotai pārbūvei | planned date of the contract notice (BT-127): 2026-04-23 | notice type pin-only (269801-2026). [source](https://ted.europa.eu/en/notice/-/detail/269801-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-22.  
  **Happened** 2026-04-23, 2 days later: Gulbenes novada pašvaldība, Būvprojekta izstrāde un autoruzraudzība multimodālam sabiedriskā transporta mezglam Gulbenes pilsētā. [ted:277140-2026](https://ted.europa.eu/en/notice/-/detail/277140-2026)

Signals with no tender (false alarms): 2023-10-30 Tiesu administrācija (660476-2023); 2024-10-08 Valsts aizsardzības loģistikas un iepirkumu centrs (605344-2024); 2025-08-18 Neatliekamās medicīniskās palīdzības dienests (535352-2025).
Tenders with no signal (misses): [ted:824863-2026](https://ted.europa.eu/en/notice/-/detail/824863-2026) 2026-11-27; [ted:824942-2026](https://ted.europa.eu/en/notice/-/detail/824942-2026) 2026-11-27; [ted:825111-2026](https://ted.europa.eu/en/notice/-/detail/825111-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
