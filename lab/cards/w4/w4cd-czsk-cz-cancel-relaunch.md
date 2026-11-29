# PARTIAL: Czechia: a procedure is cancelled in the national register (incl. below-threshold), and the same object comes back

**Idea.** A Czech buyer that cancels a whole procedure still has the need, so it comes back with a new call for the same object, usually within weeks.
**Rule.** If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Registr verejnych zakazek open data (NEN, Tender arena), field datum_a_cas_zruseni_postupu; same date is shown on the public NEN procedure page as 'Datum zruseni ZP'

**Verdict: PARTIAL.** fails: lead time (median 13.0 days (need 30))

| | |
|---|---|
| Signals | 11529 in the file, 8500 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 4510 of 8500 (95% interval 52% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 53%; n=8472) |
| Baseline 2: matched organisations without the signal | 1.0% (508 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 2.93 (95% interval 2.78 to 3.07) |
| Lift over matched organisations | 55.07 (95% interval 44.35 to 68.38) |
| Lead time (signal to tender) | median 13.0 days; middle half 4.0 to 36.0; 29% at least 30 days ahead (n=4510) |
| Real tenders in scope | 158344; caught 32991 (21%); missed 125353 |
| Of those in Viran's dataset | 173 in scope, 42 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 9959 | 49% (4832) | 18% (28412 of 158344) | 3.52 |
| balanced | 180 | 8500 | 53% (4510) | 21% (32991 of 158344) | 2.93 |
| wide | 365 | 6878 | 57% (3893) | 23% (36793 of 158344) | 2.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8500 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 52% to 54% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.93 (95% interval 2.78 to 3.07) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 55.07 (95% interval 44.35 to 68.38) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 13.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-20: before 54% (3221 of 5959), after 51% (1289 of 2541)

## Leakage
- Signals with any linked tender: 6049. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1575 (35%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-20: before 54% (3221 of 5959), after 51% (1289 of 2541). Holds.

## Organisations
- 1298 organisations in the signals, 1294 found as buyers in the corpus (579 exact name, 0 by name inside name, 3 by key words, 712 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-13: Ministerstvo práce a sociálních věcí, Procedure cancelled: Vzdělávací kurz „Kariérové poradenství“ pro projekt EURES+3Z Up!. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00009328)  
  **Predicted** If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days. Window closes 2024-11-09.  
  **Happened** 2024-08-07, 86 days later: Ministerstvo práce a sociálních věcí, Vzdělávací kurz „Kariérové poradenství“ pro projekt EURES+3Z Up! . [rvz:RVZ2400192704](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00024004)
- **Saw** 2024-05-23: statutární město Havířov, Procedure cancelled: Oprava volného bytu Střední 504/3, č.b. 37. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00013928)  
  **Predicted** If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days. Window closes 2024-11-19.  
  **Happened** 2024-05-27, 4 days later: statutární město Havířov, Oprava volného bytu Střední 504/3, č.b. 64. [rvz:RVZ2400142212](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00015564)
- **Saw** 2024-06-04: statutární město Havířov, Procedure cancelled: Oprava volného bytu Mládežnická 1562/7, č.b. 19. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00015376)  
  **Predicted** If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days. Window closes 2024-12-01.  
  **Happened** 2024-07-10, 36 days later: statutární město Havířov, Oprava volného bytu Mládežnická 1577/12, č.b. 104  - opakovaná soutěž 2. [rvz:RVZ2400144059](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00020823)
- **Saw** 2025-04-22: Ministerstvo obrany, Procedure cancelled: 147/2025 Elektrospotřebiče. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00011404)  
  **Predicted** If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days. Window closes 2025-10-19.  
  **Happened** 2025-05-05, 13 days later: Ministerstvo obrany, 147/2025 Elektrospotřebiče. [rvz:RVZ2500050817](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00014401)
- **Saw** 2025-08-20: Správa Krkonošského národního parku, Procedure cancelled: Těžba dříví s přiblížením lesní lanovkou na UP 34 dle ZL 07/34/4/2025. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00027716)  
  **Predicted** If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days. Window closes 2026-02-16.  
  **Happened** 2025-08-21, 1 days later: Správa Krkonošského národního parku, Těžba dříví s přiblížením lesní lanovkou na ÚP 32 - dle ZL č. 14/32/7/2025. [rvz:RVZ2500116831](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00027997)

Signals with no tender (false alarms): 2025-12-03 Statutární město Pardubice; 2025-08-21 Ministerstvo obrany; 2025-10-13 Ministerstvo obrany.
Tenders with no signal (misses): [ted:752705-2026](https://ted.europa.eu/en/notice/-/detail/752705-2026) 2026-10-30; [ted:752724-2026](https://ted.europa.eu/en/notice/-/detail/752724-2026) 2026-10-30; [ted:752822-2026](https://ted.europa.eu/en/notice/-/detail/752822-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-01 to 2026-10-30; plus lab/corpus_extra/w4cd-czsk-cz-rvz-calls.jsonl (154390 tenders). Thresholds: lab/bench.py, top of file.
