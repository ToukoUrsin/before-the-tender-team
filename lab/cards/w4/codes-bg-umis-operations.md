# PARTIAL: Bulgaria: project number in the UMIS list of operations (public bodies)

**Idea.** When a Bulgarian public body signs an EU or recovery-plan grant contract, the project number appears in the open UMIS list of operations; its later tender quotes the same number.
**Rule.** If a project of a Bulgarian public body appears in the UMIS list of operations, expect a TED tender quoting the project number within 540 days of the operation start date.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** UMIS 2020 (ИСУН) list of operations, 2021-27 programmes and recovery plan

**Verdict: PARTIAL.** fails: hit rate (9.6%, 95% interval 8.8% to 10% (lower end must reach 10%)); fails: the code is not in tenders before the signal (141 of 844 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.13 (95% interval 1.09 to 1.16) over a baseline of 62%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (10% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 9654 in the file, 5217 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.6%: 501 of 5217 (95% interval 8.8% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 62% (organisation level; after the signal: 70%; n=4677) |
| Baseline 2: matched organisations without the signal | 59% (301 control organisations) |
| Same organisations, same length of time just before the signal | 60% |
| Lift over random days | 1.13 (95% interval 1.09 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.17 (95% interval 1.14 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 191 of 1077 codes ever seen in a notice |
| Lead time (signal to tender) | median 173.0 days; middle half 83.0 to 294.0; 91% at least 30 days ahead (n=501) |
| Real tenders in scope | 26342; caught 1175 (4.5%); missed 25167 |
| Of those in Viran's dataset | 29 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 6161 | 8.1% (499) | 3.6% (941 of 26342) | 1.13 |
| balanced | 540 | 5217 | 9.6% (501) | 4.5% (1175 of 26342) | 1.13 |
| wide | 730 | 3554 | 9.4% (334) | 5.0% (1326 of 26342) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5217 scoreable signals (need 30)
- FAIL **hit rate**: 9.6%, 95% interval 8.8% to 10% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 141 of 844 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.13 (95% interval 1.09 to 1.16) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 9654 of 9654 dates are estimates; scored 60 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 10% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 173.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-01: before 8.4% (309 of 3660), after 12% (192 of 1557)

## Leakage
- Signals with any linked tender: 844. Tender on or before the signal (and none after): 87. Same procedure as the signal: 0. Share not ahead: 10%.
- Hits inside 7 days: 17 (3.4%). Signals dated by an archive copy or an estimate: 9654. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1077; already in a notice on or before the signal date: 191; only ever in awards, direct awards or prior notices (no call): 233.

## Out of time
- cut 2024-12-01: before 8.4% (309 of 3660), after 12% (192 of 1557). Holds.

## Organisations
- 4033 organisations in the signals, 2325 found as buyers in the corpus (1258 exact name, 727 by name inside name, 340 by key words, 0 by national id); 1708 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-30: ОБЩИНА САТОВЧА, Топъл обяд в община Сатовча (BG05SFPR003-1.001-0100). [source](https://2020.eufunds.bg/bg/0/0/Operations1060)  
  **Predicted** If a project of a Bulgarian public body appears in the UMIS list of operations, expect a TED tender quoting the project number within 540 days of the operation start date. Window closes 2024-05-23.  
  **Happened** 2023-12-26, 391 days later: ОБЩИНА САТОВЧА, Доставка на хранителни продукти за нуждите на домашни социални патронажи на територията на общ. Сатовча по проект „Топъл обяд в община Сатовча“ , процедура BG05SFPR003-1.001-0100-C01. [ted:785878-2023](https://ted.europa.eu/en/notice/-/detail/785878-2023)
- **Saw** 2024-06-14: ПРОФЕСИОНАЛНА ГИМНАЗИЯ ПО ЗЕМЕДЕЛИЕ "СТЕФАН ЦАНОВ" - ГРАД КНЕЖА, "Изграждане на училищна STEM среда в Професионална гимназия по земеделие "Стефан Цанов" - град Кнежа" (BG-RRP-1.015-0209). [source](https://2020.eufunds.bg/bg/0/0/Operations1060)  
  **Predicted** If a project of a Bulgarian public body appears in the UMIS list of operations, expect a TED tender quoting the project number within 540 days of the operation start date. Window closes 2025-12-06.  
  **Happened** 2024-07-16, 32 days later: ПРОФЕСИОНАЛНА ГИМНАЗИЯ ПО ЗЕМЕДЕЛИЕ "СТЕФАН ЦАНОВ", „Доставка, монтаж и въвеждане в експлоатация на технологично оборудване за изграждане STEM център Професионална гимназия по земеделие „Стефан Цанов“ - град Кнежа“. [ted:425301-2024](https://ted.europa.eu/en/notice/-/detail/425301-2024)
- **Saw** 2024-09-13: ОБЩИНА БЕРКОВИЦА, „Извършване на строителни дейности и доставка на оборудване и обзавеждане с оглед реформиране на „Дом за стари хора”, гр. Берковица“ (BG-RRP-11.010-0041). [source](https://2020.eufunds.bg/bg/0/0/Operations1060)  
  **Predicted** If a project of a Bulgarian public body appears in the UMIS list of operations, expect a TED tender quoting the project number within 540 days of the operation start date. Window closes 2026-03-07.  
  **Happened** 2024-12-05, 83 days later: ОБЩИНА БЕРКОВИЦА, „Доставка и монтаж на обзавеждане и оборудване по проект „Извършване на строителни дейности и доставка на оборудване и обзавеждане с оглед реформиране на „Дом за стари хора”, гр. Берковица“, Договор № BG-RRP-11.010-0041-C01 от 15.07.2024 г. по Инвестиция „Модернизиране на дългосрочната грижа“ на Плана за възстановяване и устойчивост на Република България по обособени позиции. [ted:743048-2024](https://ted.europa.eu/en/notice/-/detail/743048-2024)
- **Saw** 2024-12-29: Община Кюстендил, Енергийно обновяване на многофамилна жилищна сграда, гр. Кюстендил, кв. Запад, бл.97 (BG-RRP-4.023-0229). [source](https://2020.eufunds.bg/bg/0/0/Operations1060)  
  **Predicted** If a project of a Bulgarian public body appears in the UMIS list of operations, expect a TED tender quoting the project number within 540 days of the operation start date. Window closes 2026-06-22.  
  **Happened** 2025-06-20, 173 days later: ОБЩИНА КЮСТЕНДИЛ, "Организация и управление на проекти за нуждите на Община Кюстендил, финансирани по Процедура BG-RRP-4.023 ПОДКРЕПА ЗА УСТОЙЧИВО ЕНЕРГИЙНО ОБНОВЯВАНЕ НА ЖИЛИЩНИЯ СГРАДЕН ФОНД -ЕТАП I".. [ted:399662-2025](https://ted.europa.eu/en/notice/-/detail/399662-2025)
- **Saw** 2025-05-16: Община Велико Търново, "Изграждане на сграда - Център за специализирана подкрепа за лица с увреждания и техните семейства и 2 бр. Резидентна грижа за пълнолетни лица с деменция" (BG-RRP-11.018-0053). [source](https://2020.eufunds.bg/bg/0/0/Operations1060)  
  **Predicted** If a project of a Bulgarian public body appears in the UMIS list of operations, expect a TED tender quoting the project number within 540 days of the operation start date. Window closes 2026-11-07.  
  **Happened** 2026-03-06, 294 days later: ОБЩИНА ВЕЛИКО ТЪРНОВО, Доставка и монтаж на мебели и специализирано оборудване във връзка с изпълнение на договори за финансиране по инвестиция „Модернизиране на дългосрочната грижа“ Към Национален план за възстановяване и устойчивост по обособени позиции:. [ted:159512-2026](https://ted.europa.eu/en/notice/-/detail/159512-2026)

Signals with no tender (false alarms): 2023-04-30 Община "Марица (BG05SFPR002-2.002-0072); 2024-12-31 ОБЩИНА ЛЕСИЧОВО (BG-RRP-4.028-0002); 2024-12-02 ОСНОВНО УЧИЛИЩЕ "ХРИСТО СМИРНЕНСКИ (BG-RRP-1.015-1059).
Tenders with no signal (misses): [ted:824568-2026](https://ted.europa.eu/en/notice/-/detail/824568-2026) 2026-11-27; [ted:824905-2026](https://ted.europa.eu/en/notice/-/detail/824905-2026) 2026-11-27; [ted:825480-2026](https://ted.europa.eu/en/notice/-/detail/825480-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Bulgaria route A", "n_signals": 6240, "hit_rate": 0.1024, "median_lead_days": 169, "baseline": null, "verdict": "PROVEN", "text": "public bodies 639 of 6,240; year after start vs year before 376 vs 35 notices"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-bg.jsonl (5418 tenders). Thresholds: lab/bench.py, top of file.
