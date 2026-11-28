# PARTIAL: TED BT-95: the recurrence text names a future year

**Idea.** When a buyer's notice names the year of the next call, the next call for the same object comes in that year.
**Rule.** If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Local TED mirror, competition notices 2024-01-01 to 2025-06-30, column recurrence (BT-95)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.12 (95% interval 1.06 to 1.19) over a baseline of 63%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2055 in the file, 1072 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 757 of 1072 (95% interval 68% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 63% (organisation level; after the signal: 71%; n=1072) |
| Baseline 2: matched organisations without the signal | 25% (2204 control organisations) |
| Same organisations, same length of time just before the signal | 59% |
| Lift over random days | 1.12 (95% interval 1.06 to 1.19) |
| Lift over matched organisations | 2.81 (95% interval 2.52 to 3.14) |
| Lead time (signal to tender) | median 330.0 days; middle half 195.0 to 372.0; 100% at least 30 days ahead (n=757) |
| Real tenders in scope | 49637; caught 3069 (6.2%); missed 46568 |
| Of those in Viran's dataset | 468 in scope, 39 caught |

## What to tune: how far past mid-year of the stated year we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2055 | 60% (1243) | 4.7% (2353 of 49637) | 1.16 |
| balanced | 183 | 1072 | 71% (757) | 6.2% (3069 of 49637) | 1.12 |
| wide | 365 | 1072 | 78% (833) | 6.9% (3406 of 49637) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1072 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 68% to 73% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 1.06 to 1.19) over a baseline of 63%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.81 (95% interval 2.52 to 3.14) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 330.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-03: before 69% (520 of 750), after 74% (237 of 322)

## Leakage
- Signals with any linked tender: 1533. Tender on or before the signal (and none after): 0. Same procedure as the signal: 18. Share not ahead: 0.5%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2055.

## Out of time
- cut 2024-10-03: before 69% (520 of 750), after 74% (237 of 322). Holds.

## Organisations
- 725 organisations in the signals, 725 found as buyers in the corpus (200 exact name, 0 by name inside name, 0 by key words, 525 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-22: Towarzystwo Budownictwa Społecznego "Zieleń Miejska" Sp. z o.o., Zadanie nr 1 - Utrzymanie czystości i porządku na nieruchomościach obejmujących budynki komunalne oraz tereny zewnętrzne wchodzące w skład mieszkaniow | BT-95: powtórzenie usługi w 2025 roku | stated year 2025 (42854-2024). [source](https://ted.europa.eu/en/notice/-/detail/42854-2024)  
  **Predicted** If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year. Window closes 2025-12-31.  
  **Happened** 2025-03-12, 415 days later: Towarzystwo Budownictwa Społecznego "Zieleń Miejska" Sp. z o.o., Zadanie  nr 1 - Utrzymanie czystości i porządku na nieruchomościach obejmujących budynki komunalne oraz tereny zewnętrzne wchodzące w skład mieszkaniowego zasobu Gminy Pruszków zarządzane przez  TBS „Zieleń Miejska” Sp. z o.o. 
Zadanie nr  2 - Utrzymania czystości i porządku na nieruchomościach obejmujących budynki oraz tereny zewnętrzne stanowiące własność TBS „Zieleń Miejska” Sp. z o.o.. [ted:158754-2025](https://ted.europa.eu/en/notice/-/detail/158754-2025)
- **Saw** 2024-03-27: Szpital Specjalistyczny Ducha Świętego w Sandomierzu, Dostawa implantów ortopedycznych i materiałów zespalających | BT-95: Przewidywany termin 2025 | stated year 2025 (182731-2024). [source](https://ted.europa.eu/en/notice/-/detail/182731-2024)  
  **Predicted** If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year. Window closes 2025-12-31.  
  **Happened** 2025-02-20, 330 days later: Szpital Specjalistyczny Ducha Świętego w Sandomierzu, Dostawa implantów ortopedycznych. [ted:113551-2025](https://ted.europa.eu/en/notice/-/detail/113551-2025)
- **Saw** 2024-06-18: Stadtentwässerung Frankfurt am Main, Entsorgung von Reststoffen aus dem Verbrennungsbetrieb | BT-95: Es handelt sich bei der Ausschreibung um einen festen Betsandteil der Prozesskette. Eine nächste Vergabe kann ab 2025 erfolgen, da im Rahmen einer Verlängerungsoption eine Kündigung beider Vertragspar | stated year 2025 (359182-2024). [source](https://ted.europa.eu/en/notice/-/detail/359182-2024)  
  **Predicted** If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year. Window closes 2025-12-31.  
  **Happened** 2025-06-25, 372 days later: Stadtentwässerung Frankfurt am Main, Entsorgung von Reststoffen aus dem Verbrennungsbetrieb. [ted:407480-2025](https://ted.europa.eu/en/notice/-/detail/407480-2025)
- **Saw** 2024-06-21: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach, Dostawa w okresie 12 miesięcy odczynników serologicznych dla potrzeb RCKiK w Katowicach | BT-95: Przewidywany termin wszczęcia kolejnego postępowania czerwiec 2025 r. Przewidywany termin wszczęcia kolejnego postępowania czerwiec 2025 r. | stated year 2025 (368643-2024). [source](https://ted.europa.eu/en/notice/-/detail/368643-2024)  
  **Predicted** If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year. Window closes 2025-12-31.  
  **Happened** 2025-01-02, 195 days later: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa, Dostawa odczynników wraz z dzierżawą analizatorów do badań immunohematologicznych techniką mikrokolumnową. [ted:1634-2025](https://ted.europa.eu/en/notice/-/detail/1634-2025)
- **Saw** 2024-10-22: Thüringer Landesamt für Bau und Verkehr, KKE 30006 - Fassadenbekleidung | BT-95: Bindefrist endet am : 27.01.2025 | stated year 2025 (638357-2024). [source](https://ted.europa.eu/en/notice/-/detail/638357-2024)  
  **Predicted** If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year. Window closes 2025-12-31.  
  **Happened** 2025-01-13, 83 days later: Thüringer Landesamt für Bau und Verkehr, KKE 0340.09.03. Metallbauarbeiten Türen TO2. [ted:20232-2025](https://ted.europa.eu/en/notice/-/detail/20232-2025)

Signals with no tender (false alarms): 2024-01-02 Vasútegészségügyi Szolgáltató Nonprofit Közhasznú Korlátolt Felelősségű Társaság (1496-2024); 2024-05-06 UNIVERSITE DE LILLE (266007-2024); 2024-09-17 Gmina Raszyn (556543-2024).
Tenders with no signal (misses): [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row ted-mirror; ted-mirror.md", "n_signals": 1072, "hit_rate": 0.43, "median_lead_days": 407.5, "baseline": null, "verdict": "PARTIAL", "text": "stated 2025: 1,072 notices, next same-buyer same-CPV4 competition in 2025 for 466 (43%), earlier 163, later 67, never 376; medtech/lab 317/348 followed, 86 in the stated year; recurring flag alone 31.0% vs 34.2% (no lift)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
