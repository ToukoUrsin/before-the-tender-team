# PARTIAL: Czechia: EIA notification published (oznámení záměru) by a region, a municipality or one of their companies, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA notification published (oznámení záměru)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech region, municipality or one of their companies has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.48 (95% interval 0.74 to 2.95) over a baseline of 10%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 205 in the file, 136 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 22 of 136 (95% interval 11% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 15%; n=113) |
| Baseline 2: matched organisations without the signal | 0% (172 control organisations) |
| Same organisations, same length of time just before the signal | 6.2% |
| Lift over random days | 1.48 (95% interval 0.74 to 2.95) |
| Lift over matched organisations | 45.00 (95% interval 2.76 to 734.45) |
| Lead time (signal to tender) | median 392.5 days; middle half 147.2 to 541.5; 100% at least 30 days ahead (n=22) |
| Real tenders in scope | 8750; caught 84 (1.0%); missed 8666 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 171 | 7.6% (13) | 0.5% (44 of 8750) | 0.95 |
| balanced | 730 | 136 | 16% (22) | 1.0% (84 of 8750) | 1.48 |
| wide | 1095 | 108 | 19% (21) | 1.6% (142 of 8750) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 136 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 11% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.48 (95% interval 0.74 to 2.95) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 45.00 (95% interval 2.76 to 734.45) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 392.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-11: before 15% (14 of 95), after 20% (8 of 41)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-11: before 15% (14 of 95), after 20% (8 of 41). Holds.

## Organisations
- 127 organisations in the signals, 127 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 113 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-13: Správa a údržba silnic Pardubického kraje, Přeložka silnice II/322 Černá za Bory - Dašice (PAK916). [source](https://portal.cenia.cz/eiasea/detail/EIA_PAK916?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-08-13.  
  **Happened** 2023-02-28, 564 days later: Správa a údržba silnic Pardubického kraje, Přeložka silnice II/322 Černá za Bory - Dašice, ZAV - zemní práce. [ted:122743-2023](https://ted.europa.eu/en/notice/-/detail/122743-2023)
- **Saw** 2023-01-18: Svazek obcí Chýně-Hostivice, Svazková škola Chýně - Hostivice (STC2564). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2564?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-01-17.  
  **Happened** 2023-06-09, 142 days later: Svazek obcí Chýně-Hostivice, Svazková škola Chýně-Hostivice. [ted:342776-2023](https://ted.europa.eu/en/notice/-/detail/342776-2023)
- **Saw** 2023-05-18: Obec Kunice, Všešímy - kanalizace a vodovod (STC2586). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2586?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-05-17.  
  **Happened** 2023-08-04, 78 days later: Obec Kunice, Název akce:„Skupinový projekt: Všešímy – vodovod + Na Čihadle – doplnění vodovodu“a „Skupinový projekt: Všešímy – kanalizace + Na Čihadle -  doplnění kanalizace“. [ted:475049-2023](https://ted.europa.eu/en/notice/-/detail/475049-2023)
- **Saw** 2023-09-05: Dopravní podnik města Jihlavy, a.s., Jihozápadní trolejbusová tangenta Jihlava (VYS1243). [source](https://portal.cenia.cz/eiasea/detail/EIA_VYS1243?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-09-04.  
  **Happened** 2024-09-10, 371 days later: Dopravní podnik města Jihlavy, a.s., Jihozápadní trolejbusová tangenta Jihlava. [ted:542735-2024](https://ted.europa.eu/en/notice/-/detail/542735-2024)
- **Saw** 2024-10-24: Obec Zvole, Nová základní škola ve Zvoli (STC2734). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2734?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA notification published (oznámení záměru)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2026-10-24.  
  **Happened** 2026-04-14, 537 days later: Obec Zvole, Základní škola Zvole - projektové práce. [ted:251805-2026](https://ted.europa.eu/en/notice/-/detail/251805-2026)

Signals with no tender (false alarms): 2021-12-15 Královéhradecký kraj (HKK1041); 2022-11-16 Město Stráž pod Ralskem (LBK753); 2024-07-02 Městys Čachrov (PLK2067).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
