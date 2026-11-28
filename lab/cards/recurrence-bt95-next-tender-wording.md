# PROVEN: TED BT-95: the buyer states when the next tender comes (next-tender wording)

**Idea.** When a buyer writes in its notice that the next call for the same object comes in a named month, quarter or year, the call comes then.
**Rule.** If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED eForms notices, field BT-95 (RecurringProcurementDescription): the buyer's own statement of when the next call comes

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3732 in the file, 835 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 549 of 835 (95% interval 62% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 66%; n=835) |
| Baseline 2: matched organisations without the signal | 20% (2756 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.62 (95% interval 1.47 to 1.78) |
| Lift over matched organisations | 3.21 (95% interval 2.79 to 3.70) |
| Lead time (signal to tender) | median 357.0 days; middle half 289.0 to 452.0; 99% at least 30 days ahead (n=549) |
| Real tenders in scope | 72324; caught 1033 (1.4%); missed 71291 |
| Of those in Viran's dataset | 619 in scope, 20 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 917 | 52% (474) | 1.1% (756 of 72324) | 1.63 |
| balanced | 90 | 835 | 66% (549) | 1.4% (1033 of 72324) | 1.62 |
| wide | 270 | 558 | 78% (433) | 1.9% (1364 of 72324) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 835 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 62% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.62 (95% interval 1.47 to 1.78) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.21 (95% interval 2.79 to 3.70) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 357.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-19: before 67% (389 of 584), after 64% (160 of 251)

## Leakage
- Signals with any linked tender: 768. Tender on or before the signal (and none after): 5. Same procedure as the signal: 18. Share not ahead: 1.6%.
- Hits inside 7 days: 2 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3732.

## Out of time
- cut 2024-11-19: before 67% (389 of 584), after 64% (160 of 251). Holds.

## Organisations
- 1077 organisations in the signals, 1077 found as buyers in the corpus (440 exact name, 1 by name inside name, 0 by key words, 636 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-13: ZARZĄD PRASKICH TERENÓW PUBLICZNYCH W DZIELNICY PRAGA-PÓŁNOC M.ST. WARSZAWY, „Utrzymanie porządku i czystości na terenach Dzielnicy Praga Północ m.st. Warszawy” | BT-95: Kolejne przewidywane zamówienie ­ IV kwartał 2024 | parsed window 2024-10-01..2024-12-31 (quarter) (278113-2024). [source](https://ted.europa.eu/en/notice/-/detail/278113-2024)  
  **Predicted** If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-10-10, 150 days later: ZARZĄD PRASKICH TERENÓW PUBLICZNYCH W DZIELNICY PRAGA-PÓŁNOC M.ST. WARSZAWY, „Utrzymanie porządku i czystości na terenie Dzielnicy Praga-Północ m.st. Warszawy". [ted:610440-2024](https://ted.europa.eu/en/notice/-/detail/610440-2024)
- **Saw** 2024-10-21: Gmina Kłaj, Odbiór, transport i zagospodarowanie stałych odpadów komunalnych z nieruchomości zamieszkałych z terenu Gminy Kłaj w 2025 r. | BT-95: Kolejne postępowanie zostanie ogłoszone w III kwartale 2025 r. | parsed window 2025-07-01..2025-09-30 (quarter) (636375-2024). [source](https://ted.europa.eu/en/notice/-/detail/636375-2024)  
  **Predicted** If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-11-13.  
  **Happened** 2025-10-13, 357 days later: GMINA KŁAJ, Odbiór, transport i zagospodarowanie stałych odpadów komunalnych z nieruchomości zamieszkałych z terenu Gminy Kłaj w 2026 r.. [ted:669038-2025](https://ted.europa.eu/en/notice/-/detail/669038-2025)
- **Saw** 2024-12-02: „Uzdrowisko Busko-Zdrój” S.A., Trzecie postępowanie na dostawę leków, środków farmaceutycznych i produktów leczniczych | BT-95: Kolejne postępowanie przewidziane jest do ogłoszenia we wrześniu 2025 roku. | parsed window 2025-09-01..2025-09-30 (month) (735227-2024). [source](https://ted.europa.eu/en/notice/-/detail/735227-2024)  
  **Predicted** If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-14.  
  **Happened** 2025-09-17, 289 days later: „Uzdrowisko Busko-Zdrój” S.A., DOSTAWA LEKÓW W RAMACH PROGRAMU LEKOWEGO ORAZ ŚRODKÓW FARMACEUTYCZNYCH. [ted:606989-2025](https://ted.europa.eu/en/notice/-/detail/606989-2025)
- **Saw** 2024-12-03: ОБЩИНА ЗЛАТОГРАД, „Зимно поддържане на общинските пътища и уличната мрежа на гр. Златоград, за два зимни експлоатационни сезона - 2024г./2025г. и 2025г./2026г. до 30.04 | BT-95: Естеството на възлаганите дейности по настоящата обособена позиция е повтарящо се. Предстои ново обявяване през м. Август 2026 г. | parsed w (737663-2024). [source](https://ted.europa.eu/en/notice/-/detail/737663-2024)  
  **Predicted** If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-14.  
  **Happened** 2026-10-12, 678 days later: ОБЩИНА ЗЛАТОГРАД, „Зимно поддържане на общинските пътища и уличната мрежа на гр. Златоград, за два зимни експлоатационни сезона - 2026г./2027г. и 2027г./2028г. до 30.04.2028г. – по обособени позиции“. [ted:701066-2026](https://ted.europa.eu/en/notice/-/detail/701066-2026)
- **Saw** 2025-03-20: GELSENDIENSTE, Ersatzteile, Reparaturen und Wartungen an Mercedes-Benz Fahrzeugen | BT-95: Die Leistungen werden im Jahr 2026 erneut ausgeschrieben, sofern nicht die Verlängerungsoptionen gezogen werden. Andernfalls erfolgt eine Wiederkehr im Jahr 2027, 2028 oder 2029. | parsed window 2026-01-01..2026-12-31 (year) (179928-2025). [source](https://ted.europa.eu/en/notice/-/detail/179928-2025)  
  **Predicted** If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-06-15, 452 days later: GELSENDIENSTE, Beschaffung von Ersatzteilen und Zubehör, Durchführung von Reparaturen und Wartungen  der Firma Hansa - Maschinenbau Vertriebs- und Fertigungs GmbH. [ted:409070-2026](https://ted.europa.eu/en/notice/-/detail/409070-2026)

Signals with no tender (false alarms): 2023-11-17 Gmina Lisewo (701188-2023); 2024-04-09 COMMUNAUTE D'AGGLOMERATION TARBES-LOURDES-PYRENEES (208595-2024); 2024-11-06 Orosháza Város Önkormányzata (673728-2024).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row recurrence-field; recurrence-field.md table row 'All, next-tender wording'; WRITEUP.md section 3", "n_signals": 603, "hit_rate": 0.64, "median_lead_days": 344, "baseline": 0.5, "verdict": "PROVEN", "text": "385/603 (64%) met within +-90 days of the stated window; placebo (window moved one year) 121/193 vs 97/193; medical and lab with wording 103/119 (87%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
