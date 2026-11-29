# PARTIAL: Framework ceiling used up (TED text), strict object join

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches. Variant: the new call must be the same purchase, not just the same kind of purchase.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 0.83 to 1.60) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 217 in the file, 157 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 52 of 157 (95% interval 26% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 33%; n=157) |
| Baseline 2: matched organisations without the signal | 2.3% (608 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.15 (95% interval 0.83 to 1.60) |
| Lift over matched organisations | 12.80 (95% interval 4.80 to 34.14) |
| Lead time (signal to tender) | median 132.0 days; middle half 40.8 to 240.2; 79% at least 30 days ahead (n=52) |
| Real tenders in scope | 36158; caught 139 (0.4%); missed 36019 |
| Of those in Viran's dataset | 213 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 192 | 21% (41) | 0.2% (79 of 36158) | 1.37 |
| balanced | 365 | 157 | 33% (52) | 0.4% (139 of 36158) | 1.15 |
| wide | 540 | 135 | 36% (48) | 0.5% (181 of 36158) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 157 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 26% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.83 to 1.60) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.80 (95% interval 4.80 to 34.14) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 132.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 31% (34 of 110), after 38% (18 of 47)

## Leakage
- Signals with any linked tender: 84. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 217.

## Out of time
- cut 2025-01-07: before 31% (34 of 110), after 38% (18 of 47). Holds.

## Organisations
- 161 organisations in the signals, 161 found as buyers in the corpus (54 exact name, 0 by name inside name, 0 by key words, 107 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-16: Община Варна, modification notice, phrase bg:XW: „Доставка на мляко и млечни продукти за приготвяне на храна за децата от неорганизирания контингент – деца в детските ку | ...по обществена поръчка с уникален номер 0081-2022-0045. да се чете: член 4. (4.1) договорът влиза в сила след изчерпване на финансовия ресур. [source](https://ted.europa.eu/en/notice/-/detail/27218-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2024-01-16.  
  **Happened** 2023-09-13, 240 days later: ОБЩИНА ВАРНА, „Доставка чрез покупка на хранителни продукти за приготвяне на храна за децата от неорганизирания контингент ....по обособени позиции”. [ted:552280-2023](https://ted.europa.eu/en/notice/-/detail/552280-2023)
- **Saw** 2023-08-28: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, modification notice, phrase bg:XW: "Доставка на медицински изделия за Клиника по ортопедия и травматология, подлежащи на частично реимбурсиране от НЗОК" | ...info_modifications/unforeseen_circumstance: стойността по договора е почти изчерпана и на основание чл. 116, ал..1 т. 3 от зоп сумата по догов. [source](https://ted.europa.eu/en/notice/-/detail/517257-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2024-08-27.  
  **Happened** 2023-09-15, 18 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Доставка на медицински изделия за Клиника по ортопедия и травматология, подлежащи на частично реимбурсиране от НЗОК. [ted:558340-2023](https://ted.europa.eu/en/notice/-/detail/558340-2023)
- **Saw** 2023-10-30: ОБЩИНА БЛАГОЕВГРАД, modification notice, phrase bg:XS: Избор на изпълнител за доставка на хранителни продукти за нуждите на детските и социални заведения на територията на общ | ...., но към настоящия момент, максималния финансов ресурс за изпълнение на дейността, предмет на договора, е на изчерпване. респективно, след. [source](https://ted.europa.eu/en/notice/-/detail/658872-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2024-10-29.  
  **Happened** 2024-08-13, 288 days later: ОБЩИНА КОЧЕРИНОВО, Доставка на хранителни продукти за реализиране на дейността на Дом за стари хора – гр. Кочериново и ДГ „Ален мак” по 6 /шест/ обособени позиции». [ted:486952-2024](https://ted.europa.eu/en/notice/-/detail/486952-2024)
- **Saw** 2024-08-20: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ШУМЕН АД, modification notice, phrase bg:XW: „Периодична доставка на лабораторни реактиви и консумативи за нуждите на “МБАЛ - ШУМЕН” АД по обособени позиции – трета  | ...и. посочва се, че поради логистичните предизвикателства, увеличените доставни цени и застрахователни разходи, изчерпване на наличните колич. [source](https://ted.europa.eu/en/notice/-/detail/499875-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2025-08-20.  
  **Happened** 2024-09-26, 37 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ШУМЕН АД, „Периодична доставка на лабораторни реактиви и консумативи за нуждите на “МБАЛ - ШУМЕН” АД по обособени позиции – втора процедура”. [ted:577794-2024](https://ted.europa.eu/en/notice/-/detail/577794-2024)
- **Saw** 2025-03-11: ОБЩИНА МЕЗДРА, modification notice, phrase bg:XW: Периодична доставка на хранителни продукти на едро за детски и социални заведения на територията на Община Мездра | ...циални заведения на територията на община мездра, общата му прогнозната стойност, посочена в чл. 2.1, ще бъде изчерпана преди изтичане на срока на. [source](https://ted.europa.eu/en/notice/-/detail/155827-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-03-11.  
  **Happened** 2025-07-16, 127 days later: ОБЩИНА МЕЗДРА, Периодична доставка на хранителни продукти на едро за детски и социални заведения на територията на Община Мездра. [ted:464542-2025](https://ted.europa.eu/en/notice/-/detail/464542-2025)

Signals with no tender (false alarms): 2023-01-03 Miasto Stołeczne Warszawa; 2023-10-27 СТОЛИЧНА ОБЩИНА; 2024-12-04 АЕЦ КОЗЛОДУЙ ЕАД.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
