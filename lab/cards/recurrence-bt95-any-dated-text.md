# PARTIAL: TED BT-95: any recurrence text that contains a date or period

**Idea.** Any date or period a buyer writes in the recurrence field of its notice marks when the next call comes.
**Rule.** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED eForms notices, field BT-95 (RecurringProcurementDescription): the buyer's own statement of when the next call comes

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.32 (95% interval 1.25 to 1.38) over a baseline of 39%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 16434 in the file, 4315 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 2200 of 4315 (95% interval 49% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 51%; n=4315) |
| Baseline 2: matched organisations without the signal | 16% (5310 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.32 (95% interval 1.25 to 1.38) |
| Lift over matched organisations | 3.13 (95% interval 2.91 to 3.37) |
| Lead time (signal to tender) | median 331.0 days; middle half 158.0 to 406.0; 90% at least 30 days ahead (n=2200) |
| Real tenders in scope | 198206; caught 4446 (2.2%); missed 193760 |
| Of those in Viran's dataset | 1502 in scope, 41 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 4607 | 42% (1941) | 1.7% (3348 of 198206) | 1.34 |
| balanced | 90 | 4315 | 51% (2200) | 2.2% (4446 of 198206) | 1.32 |
| wide | 270 | 3016 | 60% (1810) | 3.3% (6544 of 198206) | 1.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4315 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 49% to 52% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.32 (95% interval 1.25 to 1.38) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.13 (95% interval 2.91 to 3.37) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 331.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-03: before 55% (1661 of 3025), after 42% (539 of 1290)

## Leakage
- Signals with any linked tender: 3058. Tender on or before the signal (and none after): 45. Same procedure as the signal: 117. Share not ahead: 1.2%.
- Hits inside 7 days: 96 (4.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 16434.

## Out of time
- cut 2025-02-03: before 55% (1661 of 3025), after 42% (539 of 1290). Holds.

## Organisations
- 3896 organisations in the signals, 3895 found as buyers in the corpus (1636 exact name, 1 by name inside name, 0 by key words, 2258 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-15: AMW Towarzystwo Budownictwa Społecznego "KWATERA" Sp. z o.o., Wykonanie usługi konserwacji nieruchomości zabudowanej położonej przy ul. Piechoty 16 i 17 w Elblągu. | BT-95: I kwartał 2026 | parsed window 2026-01-01..2026-03-31 (quarter) (158502-2024). [source](https://ted.europa.eu/en/notice/-/detail/158502-2024)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-15.  
  **Happened** 2025-12-31, 656 days later: AMW Towarzystwo Budownictwa Społecznego "KWATERA" Sp. z o.o., Wykonywanie usług konserwacji budynków internatowych i kwater internatowych w obszarze działania Oddziału Terenowego Dolnośląskiego.. [ted:868803-2025](https://ted.europa.eu/en/notice/-/detail/868803-2025)
- **Saw** 2024-05-02: Mindszent Város Önkormányzata, Élelmiszer-alapanyagok beszerzése 6 hónapra | BT-95: A következő - azonos tárgyban kiírandó - közbeszerzési eljárás megindításának várható dátuma: 2024. november. | parsed window 2024-11-01..2024-11-30 (month) (261630-2024). [source](https://ted.europa.eu/en/notice/-/detail/261630-2024)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-02-13.  
  **Happened** 2024-10-07, 158 days later: Mindszent Város Önkormányzata, Élelmiszer-alapanyagok beszerzése 6 hónapra. [ted:602775-2024](https://ted.europa.eu/en/notice/-/detail/602775-2024)
- **Saw** 2024-06-18: Szpital Lipno Sp. z o.o., Dostawa produktów spożywczych do Szpital Lipno Sp. z o.o. w Lipnie | BT-95: Ogłoszenie zostanie opublikowane w II kwartale 2025 r. | parsed window 2025-04-01..2025-06-30 (quarter) (360452-2024). [source](https://ted.europa.eu/en/notice/-/detail/360452-2024)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-14.  
  **Happened** 2025-07-29, 406 days later: Szpital Lipno Sp. z o.o., Dostawa produktów spożywczych do Szpital Lipno Sp. z o.o. w Lipnie. [ted:495445-2025](https://ted.europa.eu/en/notice/-/detail/495445-2025)
- **Saw** 2025-01-29: Commune de Ris Orangis, Travaux ponctuels de voirie | BT-95: Trois à quatre mois avant la date de fin du contrat | parsed window 2025-02-28..2025-08-29 (relative) (60185-2025). [source](https://ted.europa.eu/en/notice/-/detail/60185-2025)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-28.  
  **Happened** 2025-03-03, 33 days later: Commune de Ris Orangis, Projet d'aménagement d'espaces publics et paysagers le long des rives de la Seine. [ted:136856-2025](https://ted.europa.eu/en/notice/-/detail/136856-2025)
- **Saw** 2025-07-30: Szpital Lipno Sp. z o.o., Dostawa produktów spożywczych do Szpital Lipno Sp. z o.o. w Lipnie | BT-95: Ogłoszenie zostanie opublikowane w III kwartale 2026 r. | parsed window 2026-07-01..2026-09-30 (quarter) (499518-2025). [source](https://ted.europa.eu/en/notice/-/detail/499518-2025)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-11-13.  
  **Happened** 2026-06-26, 331 days later: Szpital Lipno Sp. z o.o., Dostawa produktów spożywczych do Szpital Lipno Sp. z o.o. w Lipnie. [ted:440517-2026](https://ted.europa.eu/en/notice/-/detail/440517-2026)

Signals with no tender (false alarms): 2023-11-07 Budapest Gyógyfürdői és Hévizei Zrt. (676325-2023); 2024-07-05 Comune di Teolo (403137-2024); 2025-02-20 Agence des Espaces verts - IDF Nature (113880-2025).
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27.

## Earlier claim
- {"where": "recurrence-field.md table row 'All, strict match'", "n_signals": 3115, "hit_rate": 0.48, "median_lead_days": 344, "baseline": 0.435, "verdict": "PARTIAL", "text": "1,496/3,115 (48%) met within +-90 days; placebo 631/1,162 vs 506/1,162; contract-term wording 299/930 (32%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
