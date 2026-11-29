# PARTIAL: Czechia: EIA screening conclusion published (závěr zjišťovacího řízení) by a region, a municipality or one of their companies, then the design or works tender for the same named project

**Idea.** When a Czech public body's project reaches the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' in the national EIA register, its tender for the design or the works of that named project follows.
**Rule.** If a Czech region, municipality or one of their companies has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Informační systém EIA (CENIA / Ministry of the Environment)

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 9.0% to 22% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.47 (95% interval 0.69 to 3.16) over a baseline of 9.3%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-07-19: before 17% (14 of 84), after 8.3% (3 of 36))

| | |
|---|---|
| Signals | 186 in the file, 120 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 17 of 120 (95% interval 9.0% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.3% (organisation level; after the signal: 14%; n=100) |
| Baseline 2: matched organisations without the signal | 0% (167 control organisations) |
| Same organisations, same length of time just before the signal | 5.2% |
| Lift over random days | 1.47 (95% interval 0.69 to 3.16) |
| Lift over matched organisations | 35.00 (95% interval 2.13 to 575.48) |
| Lead time (signal to tender) | median 189.0 days; middle half 76.0 to 522.0; 82% at least 30 days ahead (n=17) |
| Real tenders in scope | 8697; caught 72 (0.8%); missed 8625 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 153 | 8.5% (13) | 0.5% (43 of 8697) | 1.06 |
| balanced | 730 | 120 | 14% (17) | 0.8% (72 of 8697) | 1.47 |
| wide | 1095 | 94 | 19% (18) | 1.6% (136 of 8697) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 120 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 9.0% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 0.69 to 3.16) over a baseline of 9.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 35.00 (95% interval 2.13 to 575.48) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 189.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-19: before 17% (14 of 84), after 8.3% (3 of 36)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-19: before 17% (14 of 84), after 8.3% (3 of 36). Does not hold.

## Organisations
- 124 organisations in the signals, 124 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 111 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-24: Správa a údržba silnic Pardubického kraje, Přeložka silnice II/322 Černá za Bory - Dašice (PAK916). [source](https://portal.cenia.cz/eiasea/detail/EIA_PAK916?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2023-09-24.  
  **Happened** 2023-02-28, 522 days later: Správa a údržba silnic Pardubického kraje, Přeložka silnice II/322 Černá za Bory - Dašice, ZAV. [ted:124215-2023](https://ted.europa.eu/en/notice/-/detail/124215-2023)
- **Saw** 2022-06-18: Krajská správa a údržba silnic Středočeského kraje, příspěvková organizace, Elektrifikace úseku Praha – Dřevčice – Brandýs nad Labem-Stará Boleslav (PHA1153). [source](https://portal.cenia.cz/eiasea/detail/EIA_PHA1153?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-06-17.  
  **Happened** 2022-09-02, 76 days later: Krajská správa a údržba silnic Středočeského kraje, příspěvková organizace, Elektrifikace úseku Praha - Dřevčice - Brandýs nad Labem-Stará Boleslav - PD. [ted:478444-2022](https://ted.europa.eu/en/notice/-/detail/478444-2022)
- **Saw** 2022-08-24: Dopravní podnik Ostrava a.s., Rozvoj vodíkové mobility v Ostravě, I. etapa, III. fáze (MSK2285). [source](https://portal.cenia.cz/eiasea/detail/EIA_MSK2285?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-08-23.  
  **Happened** 2023-03-01, 189 days later: Dopravní podnik Ostrava a.s., Rozvoj vodíkové mobility v Ostravě, 1. etapa - opakované zadání. [ted:127455-2023](https://ted.europa.eu/en/notice/-/detail/127455-2023)
- **Saw** 2022-12-16: Jihočeský kraj, Severní obchvat Dačic, silnice II/151 (JHC1044). [source](https://portal.cenia.cz/eiasea/detail/EIA_JHC1044?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2024-12-15.  
  **Happened** 2024-09-20, 644 days later: Jihočeský kraj, „Severní obchvat Dačic, silnice II/151, 1. část“ – vypracování projektové dokumentace včetně inženýrské činnosti, výkonu funkce „Koordinátora bezpečnosti práce“ ve fázi přípravy stavby a dozoru projektanta při realizaci stavby. [ted:567296-2024](https://ted.europa.eu/en/notice/-/detail/567296-2024)
- **Saw** 2023-07-12: Obec Kunice, Všešímy - kanalizace a vodovod (STC2586). [source](https://portal.cenia.cz/eiasea/detail/EIA_STC2586?lang=cs)  
  **Predicted** If a Czech region, municipality or one of their companies has the step 'EIA screening conclusion published (závěr zjišťovacího řízení)' published in the EIA register, expect its call for tenders for design/engineering (CPV 71) or works (CPV 45) naming the same project within 730 days. Window closes 2025-07-11.  
  **Happened** 2023-08-04, 23 days later: Obec Kunice, Název akce:„Skupinový projekt: Všešímy – vodovod + Na Čihadle – doplnění vodovodu“a „Skupinový projekt: Všešímy – kanalizace + Na Čihadle -  doplnění kanalizace“. [ted:475049-2023](https://ted.europa.eu/en/notice/-/detail/475049-2023)

Signals with no tender (false alarms): 2022-05-18 Královéhradecký kraj (HKK1046); 2021-01-12 Statutární město Opava (MSK2207); 2021-03-05 Statutární město Mladá Boleslav (STC2353).
Tenders with no signal (misses): [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:825006-2026](https://ted.europa.eu/en/notice/-/detail/825006-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
