# PARTIAL: Bulgaria: Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010)

**Idea.** The labour ministry lists the municipalities funded to rebuild homes for the elderly with their project numbers; the works and equipment tenders quote the number.
**Rule.** If a municipality is on the Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010; list public by 6 Feb 2025), expect a TED tender quoting the project number within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Labour and Social Policy, list of issued funding decisions, BG-RRP-11.010 (PDF)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (19 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 0.95 to 1.11) over a baseline of 97%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-02-06: before 35% (28 of 81), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 81 in the file, 81 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 28 of 81 (95% interval 25% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 100%; n=33) |
| Baseline 2: matched organisations without the signal | 100% (71 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.03 (95% interval 0.95 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.94 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 22 of 37 codes ever seen in a notice |
| Lead time (signal to tender) | median 234.5 days; middle half 90.5 to 389.2; 93% at least 30 days ahead (n=28) |
| Real tenders in scope | 1812; caught 58 (3.2%); missed 1754 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 81 | 22% (18) | 1.9% (35 of 1812) | 1.04 |
| balanced | 540 | 81 | 35% (28) | 3.2% (58 of 1812) | 1.03 |
| wide | 600 | 81 | 35% (28) | 3.3% (59 of 1812) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 81 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 25% to 45% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 19 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 0.95 to 1.11) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 234.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-06: before 35% (28 of 81), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 1 (3.6%). Signals dated by an archive copy or an estimate: 81. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 37; already in a notice on or before the signal date: 22; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2025-02-06: before 35% (28 of 81), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 31 organisations in the signals, 30 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-06: ОБЩИНА БЛАГОЕВГРАД, Home for the elderly reform, funding decision РД-26-27/06.06.2024 (BG-RRP-11.010-0065). [source](https://www.mlsp.government.bg/uploads/15/baneri/natsionalen-plan-za-vzstanovyavane-i-ustoychivost-na-republika-blgariya/protsedura-010/2025/02-2025/06-2025/s-izdadeni-resheniya-za-predostavyane-na-sredstva.pdf)  
  **Predicted** If a municipality is on the Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010; list public by 6 Feb 2025), expect a TED tender quoting the project number within 540 days. Window closes 2026-07-31.  
  **Happened** 2025-09-25, 231 days later: ОБЩИНА БЛАГОЕВГРАД, „Доставка на кухненска посуда в изпълнение на дейностите по проект, Договор № BG-RRP-11.010-0065-C01/28.06.2024 г. „Реформиране на Дом за стари хора в Община Благоевград", Инвестиция „Модернизиране на дългосрочната грижа“. [ted:629459-2025](https://ted.europa.eu/en/notice/-/detail/629459-2025)
- **Saw** 2025-02-06: ОБЩИНА РУСЕ, Home for the elderly reform, funding decision РД-26-64/13.08.2024 (BG-RRP-11.010-0060). [source](https://www.mlsp.government.bg/uploads/15/baneri/natsionalen-plan-za-vzstanovyavane-i-ustoychivost-na-republika-blgariya/protsedura-010/2025/02-2025/06-2025/s-izdadeni-resheniya-za-predostavyane-na-sredstva.pdf)  
  **Predicted** If a municipality is on the Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010; list public by 6 Feb 2025), expect a TED tender quoting the project number within 540 days. Window closes 2026-07-31.  
  **Happened** 2025-05-06, 89 days later: ОБЩИНА РУСЕ, "Предоставяне на външна експертна помощ за организация и управление и осигуряване на необходимите мерки за информация и комуникация на проект "Извършване на строителни дейности и доставка на оборудване и обзавеждане с оглед реформиране на Дом за стари хора "Възраждане" град Русе", финансиран по Национален план за възстановяване и устойчивост". [ted:290485-2025](https://ted.europa.eu/en/notice/-/detail/290485-2025)
- **Saw** 2025-02-06: ОБЩИНА ВАРНА, Home for the elderly reform, funding decision РД-26-12/19.04.2024 (BG-RRP-11.010-0009). [source](https://www.mlsp.government.bg/uploads/15/baneri/natsionalen-plan-za-vzstanovyavane-i-ustoychivost-na-republika-blgariya/protsedura-010/2025/02-2025/06-2025/s-izdadeni-resheniya-za-predostavyane-na-sredstva.pdf)  
  **Predicted** If a municipality is on the Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010; list public by 6 Feb 2025), expect a TED tender quoting the project number within 540 days. Window closes 2026-07-31.  
  **Happened** 2026-03-02, 389 days later: ОБЩИНА ВАРНА, „Доставка и монтаж на обзавеждане за Дом за стари хора в гр. Варна, бул. „Княз Борис I” № 364“. [ted:142690-2026](https://ted.europa.eu/en/notice/-/detail/142690-2026)
- **Saw** 2025-02-06: ОБЩИНА ШУМЕН, Home for the elderly reform, funding decision РД-26-20/23.05.2024 (BG-RRP-11.010-0044). [source](https://www.mlsp.government.bg/uploads/15/baneri/natsionalen-plan-za-vzstanovyavane-i-ustoychivost-na-republika-blgariya/protsedura-010/2025/02-2025/06-2025/s-izdadeni-resheniya-za-predostavyane-na-sredstva.pdf)  
  **Predicted** If a municipality is on the Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010; list public by 6 Feb 2025), expect a TED tender quoting the project number within 540 days. Window closes 2026-07-31.  
  **Happened** 2025-03-21, 43 days later: ОБЩИНА ШУМЕН, „ИЗПЪЛНЕНИЕ НА СТРОИТЕЛЕН НАДЗОР ЗА ОБЕКТ „ИЗГРАЖДАНЕ НА ЦЕНТЪР ЗА РЕЗИДЕНТНА ГРИЖА ЗА ПЪЛНОЛЕТНИ ЛИЦА С ПСИХИЧНИ РАЗСТРОЙСТВА В С. ЦАРЕВ БРОД, ОБЩИНА ШУМЕН“. [ted:184529-2025](https://ted.europa.eu/en/notice/-/detail/184529-2025)
- **Saw** 2025-02-06: ОБЩИНА БОЛЯРОВО, Home for the elderly reform, funding decision РД-26-69/22.08.2024 (BG-RRP-11.010-0047). [source](https://www.mlsp.government.bg/uploads/15/baneri/natsionalen-plan-za-vzstanovyavane-i-ustoychivost-na-republika-blgariya/protsedura-010/2025/02-2025/06-2025/s-izdadeni-resheniya-za-predostavyane-na-sredstva.pdf)  
  **Predicted** If a municipality is on the Labour ministry list of funding decisions for homes for the elderly (BG-RRP-11.010; list public by 6 Feb 2025), expect a TED tender quoting the project number within 540 days. Window closes 2026-07-31.  
  **Happened** 2026-03-16, 403 days later: ОБЩИНА БОЛЯРОВО, Доставка и монтаж на обзавеждане и оборудване за нуждите на Дом за стари хора в с. Воден, община Болярово по две обособени позиции. [ted:178500-2026](https://ted.europa.eu/en/notice/-/detail/178500-2026)

Signals with no tender (false alarms): 2025-02-06 Municipality named in the list row (BG-RRP-11.010-0003); 2025-02-06 Municipality named in the list row (BG-RRP-11.010-0013); 2025-02-06 Municipality named in the list row (BG-RRP-11.010-0068).
Tenders with no signal (misses): [ted:825909-2026](https://ted.europa.eu/en/notice/-/detail/825909-2026) 2026-11-27; [ted:826455-2026](https://ted.europa.eu/en/notice/-/detail/826455-2026) 2026-11-27; [ted:820001-2026](https://ted.europa.eu/en/notice/-/detail/820001-2026) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Bulgaria route E", "n_signals": 62, "hit_rate": 0.226, "median_lead_days": 163.5, "baseline": null, "verdict": "PARTIAL", "text": "14 of 62"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-bg.jsonl (5418 tenders). Thresholds: lab/bench.py, top of file.
