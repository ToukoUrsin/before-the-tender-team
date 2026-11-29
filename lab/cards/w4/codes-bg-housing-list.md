# PARTIAL: Bulgaria: approved list of the housing-renovation call BG-RRP-4.023

**Idea.** The ministry publishes the list of apartment blocks approved for renovation; the municipality later tenders the works and quotes the project number.
**Rule.** If an apartment block is on the approved list of the Bulgarian housing-renovation call BG-RRP-4.023 (published 22 Dec 2023), expect a TED tender quoting its project number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Regional Development and Public Works, final results of call BG-RRP-4.023, list of approved projects (PDF)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-12-22: before 17% (125 of 756), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 756 in the file, 756 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 125 of 756 (95% interval 14% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 99%; n=446) |
| Baseline 2: matched organisations without the signal | 96% (182 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.03 (95% interval 1.01 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.04 (95% interval 1.02 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 198 codes ever seen in a notice |
| Lead time (signal to tender) | median 440.0 days; middle half 371.0 to 546.0; 100% at least 30 days ahead (n=125) |
| Real tenders in scope | 4426; caught 40 (0.9%); missed 4386 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 756 | 9.5% (72) | 0.8% (33 of 4426) | 1.04 |
| balanced | 730 | 756 | 17% (125) | 0.9% (40 of 4426) | 1.03 |
| wide | 1000 | 756 | 21% (162) | 1.0% (43 of 4426) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 756 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 14% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 162 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.01 to 1.05) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 440.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-22: before 17% (125 of 756), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 162. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 198; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 36.

## Out of time
- cut 2023-12-22: before 17% (125 of 756), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 317 organisations in the signals, 300 found as buyers in the corpus (50 exact name, 246 by name inside name, 4 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-22: Municipality named in the list row, Approved apartment-block renovation project BG-RRP-4.023-0748 (BG-RRP-4.023-0748). [source](https://www.mrrb.bg/bg/756-bloka-sa-odobreni-za-sanirane-po-plana-za-vuzstanovyavane-i-ustojchivost/)  
  **Predicted** If an apartment block is on the approved list of the Bulgarian housing-renovation call BG-RRP-4.023 (published 22 Dec 2023), expect a TED tender quoting its project number within 730 days. Window closes 2025-12-21.  
  **Happened** 2025-03-06, 440 days later: РАЙОН "ИЛИНДЕН", Избор на изпълнители за инженеринг (проектиране, авторски надзор и изпълнение на СМР/СРР) за енергийно обновяване на многофамилни жилищни сгради на територията на Столична община, район „Илинден“ във връзка с процедура „Подкрепа за устойчиво енергийно обновяване на жилищния сграден фонд – Етап I“. [ted:147626-2025](https://ted.europa.eu/en/notice/-/detail/147626-2025)
- **Saw** 2023-12-22: ОБЩИНА ПЕЩЕРА, Approved apartment-block renovation project BG-RRP-4.023-1394 (BG-RRP-4.023-1394). [source](https://www.mrrb.bg/bg/756-bloka-sa-odobreni-za-sanirane-po-plana-za-vuzstanovyavane-i-ustojchivost/)  
  **Predicted** If an apartment block is on the approved list of the Bulgarian housing-renovation call BG-RRP-4.023 (published 22 Dec 2023), expect a TED tender quoting its project number within 730 days. Window closes 2025-12-21.  
  **Happened** 2024-12-27, 371 days later: ОБЩИНА ПЕЩЕРА, Изготвяне на Комплексен доклад за оценка на съответствието на инвестиционния проект със съществените изисквания към строежите и Упражняване на строителен надзор по време на строителството на многофамилни жилищни сгради в община Пещера по обособени позиции. [ted:796017-2024](https://ted.europa.eu/en/notice/-/detail/796017-2024)
- **Saw** 2023-12-22: ОБЩИНА КЮСТЕНДИЛ №, Approved apartment-block renovation project BG-RRP-4.023-1744 (BG-RRP-4.023-1744). [source](https://www.mrrb.bg/bg/756-bloka-sa-odobreni-za-sanirane-po-plana-za-vuzstanovyavane-i-ustojchivost/)  
  **Predicted** If an apartment block is on the approved list of the Bulgarian housing-renovation call BG-RRP-4.023 (published 22 Dec 2023), expect a TED tender quoting its project number within 730 days. Window closes 2025-12-21.  
  **Happened** 2025-06-20, 546 days later: ОБЩИНА КЮСТЕНДИЛ, "Организация и управление на проекти за нуждите на Община Кюстендил, финансирани по Процедура BG-RRP-4.023 ПОДКРЕПА ЗА УСТОЙЧИВО ЕНЕРГИЙНО ОБНОВЯВАНЕ НА ЖИЛИЩНИЯ СГРАДЕН ФОНД -ЕТАП I".. [ted:399662-2025](https://ted.europa.eu/en/notice/-/detail/399662-2025)
- **Saw** 2023-12-22: Municipality named in the list row, Approved apartment-block renovation project BG-RRP-4.023-0524 (BG-RRP-4.023-0524). [source](https://www.mrrb.bg/bg/756-bloka-sa-odobreni-za-sanirane-po-plana-za-vuzstanovyavane-i-ustojchivost/)  
  **Predicted** If an apartment block is on the approved list of the Bulgarian housing-renovation call BG-RRP-4.023 (published 22 Dec 2023), expect a TED tender quoting its project number within 730 days. Window closes 2025-12-21.  
  **Happened** 2024-09-30, 283 days later: ОБЩИНА ТЪРГОВИЩЕ, Предоставяне на външна експертна помощ за организация и управление на проекти на Община Търговище, които ще се изпълняват по процедура BG-RRP-4.023 „Подкрепа за устойчиво енергийно обновяване на жилищния сграден фонд – етап I“ на Националния план за възстановяване и устойчивост, по шестнадесет обособени позиции. [ted:584755-2024](https://ted.europa.eu/en/notice/-/detail/584755-2024)
- **Saw** 2023-12-22: РАЙОН ИЗТОЧЕН "Източен", гр. Пловдив, Approved apartment-block renovation project BG-RRP-4.023-1888 (BG-RRP-4.023-1888). [source](https://www.mrrb.bg/bg/756-bloka-sa-odobreni-za-sanirane-po-plana-za-vuzstanovyavane-i-ustojchivost/)  
  **Predicted** If an apartment block is on the approved list of the Bulgarian housing-renovation call BG-RRP-4.023 (published 22 Dec 2023), expect a TED tender quoting its project number within 730 days. Window closes 2025-12-21.  
  **Happened** 2025-11-03, 682 days later: ОБЩИНА ПЛОВДИВ, „Изпълнение на дейности по информация и публичност на проекти на Община Пловдив, които се изпълняват по процедура №BG-RRP-4.023 „Подкрепа за устойчиво енергийно обновяване на жилищния сграден фонд – Етап I“ от Механизма за възстановяване и устойчивост“ по три обособени позиции“. [ted:724436-2025](https://ted.europa.eu/en/notice/-/detail/724436-2025)

Signals with no tender (false alarms): 2023-12-22 ОБЩИНА СВИЩОВ Свищов. (BG-RRP-4.023-0001); 2023-12-22 ОБЩИНА БОТЕВГРАД Ботевград, ж.к. Саранск, бл. (BG-RRP-4.023-1087); 2023-12-22 ОБЩИНА КАЗАНЛЪК гр. Казанлък (BG-RRP-4.023-2078).
Tenders with no signal (misses): [ted:825595-2026](https://ted.europa.eu/en/notice/-/detail/825595-2026) 2026-11-27; [ted:825909-2026](https://ted.europa.eu/en/notice/-/detail/825909-2026) 2026-11-27; [ted:826455-2026](https://ted.europa.eu/en/notice/-/detail/826455-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Bulgaria route B", "n_signals": 756, "hit_rate": 0.214, "median_lead_days": 546, "baseline": 0.0009, "verdict": "PROVEN", "text": "approved 162 of 756; reserve list 2 of 2,178"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-bg.jsonl (5418 tenders). Thresholds: lab/bench.py, top of file.
