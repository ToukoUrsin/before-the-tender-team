# PARTIAL: Bulgaria: ranking lists (evaluation results) in the UMIS public module

**Idea.** Before the grant contract is signed, the ranking of approved and reserve proposals is public with the future project number; the tender later quotes that number.
**Rule.** If a proposal is on a published UMIS ranking list as approved or reserve, expect a TED tender quoting its number within 730 days of the announcement of the ranking.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** UMIS 2020 (ИСУН) public module, evaluation session results; dated by the official announcement of each ranking

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-12-21: before 23% (124 of 529), after 12% (3 of 26))

| | |
|---|---|
| Signals | 902 in the file, 555 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 127 of 555 (95% interval 20% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 93%; n=521) |
| Baseline 2: matched organisations without the signal | 96% (235 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 0.99 (95% interval 0.96 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.97 (95% interval 0.94 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 173 codes ever seen in a notice |
| Lead time (signal to tender) | median 375.0 days; middle half 228.0 to 524.5; 100% at least 30 days ahead (n=127) |
| Real tenders in scope | 11541; caught 191 (1.7%); missed 11350 |
| Of those in Viran's dataset | 16 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 685 | 8.9% (61) | 0.8% (90 of 11541) | 1.02 |
| balanced | 730 | 555 | 23% (127) | 1.7% (191 of 11541) | 0.99 |
| wide | 1000 | 529 | 26% (138) | 2.0% (229 of 11541) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 555 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 20% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 152 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.96 to 1.02) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 375.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-21: before 23% (124 of 529), after 12% (3 of 26)

## Leakage
- Signals with any linked tender: 152. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 173; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 21.

## Out of time
- cut 2023-12-21: before 23% (124 of 529), after 12% (3 of 26). Does not hold.

## Organisations
- 506 organisations in the signals, 429 found as buyers in the corpus (358 exact name, 35 by name inside name, 36 by key words, 0 by national id); 77 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-01: Община Кърджали, Изграждане на младежки център в град Кърджали (BG-RRP-1.008-0001). [source](https://proeducation.bg/?go=news&p=detail&newsId=1204)  
  **Predicted** If a proposal is on a published UMIS ranking list as approved or reserve, expect a TED tender quoting its number within 730 days of the announcement of the ranking. Window closes 2025-07-31.  
  **Happened** 2025-03-13, 590 days later: ОБЩИНА КЪРДЖАЛИ, „ИЗГРАЖДАНЕ НА МЛАДЕЖКИ ЦЕНТЪР В УПИ XII КВ.101. ГР. КЪРДЖАЛИ“. [ted:163374-2025](https://ted.europa.eu/en/notice/-/detail/163374-2025)
- **Saw** 2023-08-28: ОБЩИНА КЪРДЖАЛИ, "Обновяване и модернизация на детска градина "Ян Бибиян" в гр. Кърджали" (BG-RRP-1.007-0129). [source](https://proeducation.bg/?go=news&p=detail&newsId=1218)  
  **Predicted** If a proposal is on a published UMIS ranking list as approved or reserve, expect a TED tender quoting its number within 730 days of the announcement of the ranking. Window closes 2025-08-27.  
  **Happened** 2024-09-06, 375 days later: ОБЩИНА КЪРДЖАЛИ, ИНЖЕНЕРИНГ (ИЗГОТВЯНЕ НА ТЕХНИЧЕСКИ ПРОЕКТ, ИЗПЪЛНЕНИЕ НА СМР И ОСЪЩЕСТВЯВАНЕ НА АВТОРСКИ НАДЗОР) за обект: „Обновяване, основен ремонт, благоустрояване и въвеждане на мерки за енергийна ефективност в ДГ „Ян Бибиян” в гр. Кърджали”. [ted:534590-2024](https://ted.europa.eu/en/notice/-/detail/534590-2024)
- **Saw** 2023-08-28: ОБЩИНА ПЛЕВЕН, Обновяване и модернизация на СУ "Стоян Заимов", гр. Плевен (BG-RRP-1.007-0032). [source](https://proeducation.bg/?go=news&p=detail&newsId=1218)  
  **Predicted** If a proposal is on a published UMIS ranking list as approved or reserve, expect a TED tender quoting its number within 730 days of the announcement of the ranking. Window closes 2025-08-27.  
  **Happened** 2024-04-10, 226 days later: ОБЩИНА ПЛЕВЕН, ,,ОСИП и Упражняване на строителен надзор по време на изпълнение на СМР на общински обекти в 3 (три) позиции“. [ted:210361-2024](https://ted.europa.eu/en/notice/-/detail/210361-2024)
- **Saw** 2023-08-28: ОБЩИНА БЕРКОВИЦА, Обновяване и модернизация на образователната инфраструктура и среда на Второ основно училище "Христо Смирненски" - гр. Берковица (BG-RRP-1.007-0117). [source](https://proeducation.bg/?go=news&p=detail&newsId=1218)  
  **Predicted** If a proposal is on a published UMIS ranking list as approved or reserve, expect a TED tender quoting its number within 730 days of the announcement of the ranking. Window closes 2025-08-27.  
  **Happened** 2024-02-05, 161 days later: ОБЩИНА БЕРКОВИЦА, Упражняване на СН при изпълнение на СМР за изпълн. на инвестиция „Обновяване и модернизация на образоват. инфраструктура и среда на II ОУ "Хр. Смирненски" - гр. Б-ца по НПВУ. [ted:72762-2024](https://ted.europa.eu/en/notice/-/detail/72762-2024)
- **Saw** 2023-12-21: ОБЩИНА КЪРДЖАЛИ, "Въвеждане на мерки за енергийна ефективност в сграда на Спортна зала "Арпезос" в град Кърджали" (BG-RRP-4.020-0249). [source](https://www.mrrb.bg/bg/nad-188-mln-lv-ot-pvu-ste-budat-vlojeni-v-merki-za-energijna-efektivnost-na-sportni-i-kulturni-sgradi-v-stranata/)  
  **Predicted** If a proposal is on a published UMIS ranking list as approved or reserve, expect a TED tender quoting its number within 730 days of the announcement of the ranking. Window closes 2025-12-20.  
  **Happened** 2025-05-20, 516 days later: ОБЩИНА КЪРДЖАЛИ, „ИЗПЪЛНЕНИЕ НА ИНЖЕНЕРИНГ (ИЗГОТВЯНЕ НА ТЕХНИЧЕСКИ ПРОЕКТ, ИЗПЪЛНЕНИЕ НА СМР И ОСЪЩЕСТВЯВАНЕ НА АВТОРСКИ НАДЗОР) на обект: „Въвеждане на мерки за енергийна ефективност и ремонт в сградата на спортна зала „АРПЕЗОС“ в град Кърджали“. [ted:323009-2025](https://ted.europa.eu/en/notice/-/detail/323009-2025)

Signals with no tender (false alarms): 2023-04-04 Национален СТЕМ център (BG-RRP-1.013-0001); 2023-10-05 ОБЩИНА РУСЕ (BG-RRP-1.011-0025); 2023-12-21 Община Тервел (BG-RRP-4.020-0175).
Tenders with no signal (misses): [ted:825909-2026](https://ted.europa.eu/en/notice/-/detail/825909-2026) 2026-11-27; [ted:826030-2026](https://ted.europa.eu/en/notice/-/detail/826030-2026) 2026-11-27; [ted:826455-2026](https://ted.europa.eu/en/notice/-/detail/826455-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Bulgaria route C", "n_signals": 503, "hit_rate": 0.193, "median_lead_days": 390.5, "baseline": 0.0, "verdict": "PROVEN", "text": "approved 97 of 503; rejected 0 of 37"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-bg.jsonl (5418 tenders). Thresholds: lab/bench.py, top of file.
