# DEAD: A contract is extended until the new tender, and no call is out yet

**Idea.** The bridge wording when it is really ahead: the buyer has not published anything for this object for a year.
**Rule.** If a contract modification notice extends a contract until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.15, interval 0.89 to 1.47, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 572 in the file, 384 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 99 of 384 (95% interval 22% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 26%; n=384) |
| Baseline 2: matched organisations without the signal | 3.2% (1192 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 1.15 (95% interval 0.89 to 1.47) |
| Lift over matched organisations | 7.83 (95% interval 4.45 to 13.81) |
| Lead time (signal to tender) | median 119.0 days; middle half 43.5 to 179.5; 83% at least 30 days ahead (n=99) |
| Real tenders in scope | 64240; caught 260 (0.4%); missed 63980 |
| Of those in Viran's dataset | 475 in scope, 9 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 461 | 21% (95) | 0.2% (161 of 64240) | 1.73 |
| balanced | 365 | 384 | 26% (99) | 0.4% (260 of 64240) | 1.15 |
| wide | 730 | 230 | 28% (65) | 0.5% (329 of 64240) | 0.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 384 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.89 to 1.47) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.83 (95% interval 4.45 to 13.81) over a baseline of 3.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-04: before 23% (61 of 269), after 33% (38 of 115)

## Leakage
- Signals with any linked tender: 166. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 0.6%.
- Hits inside 7 days: 2 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 572.

## Out of time
- cut 2025-03-04: before 23% (61 of 269), after 33% (38 of 115). Holds.

## Organisations
- 353 organisations in the signals, 353 found as buyers in the corpus (113 exact name, 0 by name inside name, 0 by key words, 240 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-08: Община Бургас, Contract extended until the new tender ("до сключване на нов договор"): Строителство, осн.рем., рех. и тек.поддържане на ул., /в т.ч. уч.от РПМ, попадащи в рег.на нас.места/, общин.пътища и техните съоръж. в териториален обхват попа (544007-2023). [source](https://ted.europa.eu/en/notice/-/detail/544007-2023)  
  **Predicted** If a contract modification notice extends a contract until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-09-07.  
  **Happened** 2024-03-04, 178 days later: ОБЩИНА НЕСЕБЪР, СМР по текущ ремонт на улична мрежа, общинска пътна мрежа и паркинги на територията на Община Несебър по обособени позиции: ОП 1 –гр. Свети Влас общ. Несебър , ОП 2 - гр. Обзор, с. Баня, с. Раковсково, с. Паницово и с. Приселци общ. Несебър”. [ted:132403-2024](https://ted.europa.eu/en/notice/-/detail/132403-2024)
- **Saw** 2025-07-08: ВИСШЕ УЧИЛИЩЕ ПО ТЕЛЕКОМУНИКАЦИИ И ПОЩИ, Contract extended until the new tender ("до сключване на нов договор"): Избор на доставчик на електрическа енергия и координатор на балансираща група за обекти на средно напрежение за нуждите на Висше училище по телекомуникации и по (444449-2025). [source](https://ted.europa.eu/en/notice/-/detail/444449-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-07-08.  
  **Happened** 2025-11-04, 119 days later: ВИСШЕ УЧИЛИЩЕ ПО ТЕЛЕКОМУНИКАЦИИ И ПОЩИ, Избор на доставчик на електрическа енергия и координатор на балансираща група за обекти на средно напражение за нуждите на "Висше училище по телекомуникации и пощи". [ted:729840-2025](https://ted.europa.eu/en/notice/-/detail/729840-2025)
- **Saw** 2025-07-24: НАЦИОНАЛНА АГЕНЦИЯ ЗА ПРИХОДИТЕ, Contract extended until the new tender ("до сключване на нов договор"): „Предоставяне на услуги, свързани с разпечатване и копиране на документи за нуждите на Централно управление, териториалните дирекции и учебните центрове Банкя и (486147-2025). [source](https://ted.europa.eu/en/notice/-/detail/486147-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-07-24.  
  **Happened** 2025-09-05, 43 days later: НАЦИОНАЛНА АГЕНЦИЯ ЗА ПРИХОДИТЕ, „Предоставяне на услуги, свързани с разпечатване и копиране на документи за нуждите на Централно управление, териториалните дирекции и учебните центрове Банкя и Боровец на Национална агенция за приходите“. [ted:581644-2025](https://ted.europa.eu/en/notice/-/detail/581644-2025)
- **Saw** 2025-07-24: ОБЩИНА БЛАГОЕВГРАД, Contract extended until the new tender ("до провеждане на нова обществена поръчка"): Избор на изпълнител за доставка на хранителни продукти за нуждите на детските и социални заведения на територията на община Благоевград по обособени позиции: (484952-2025). [source](https://ted.europa.eu/en/notice/-/detail/484952-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-07-24.  
  **Happened** 2025-08-08, 15 days later: ОБЩИНА БЛАГОЕВГРАД, Избор на изпълнител за доставка на хранителни продукти за нуждите на детските и социални заведения на територията на община Благоевград по обособени позиции. [ted:519881-2025](https://ted.europa.eu/en/notice/-/detail/519881-2025)
- **Saw** 2025-07-25: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ И СПЕШНА МЕДИЦИНА Н.И. ПИРОГОВ ЕАД, Contract extended until the new tender ("до сключване на нов договор"): "Доставка на еднократни, операционни, стерилни чаршафи за нуждите на УМБАЛСМ "Н.И.Пирогов ЕАД" (487257-2025). [source](https://ted.europa.eu/en/notice/-/detail/487257-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-07-25.  
  **Happened** 2026-05-21, 300 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ И СПЕШНА МЕДИЦИНА Н.И. ПИРОГОВ ЕАД, Доставка на медицинска апаратура и оборудване за нуждите на УМБАЛСМ „Н. И. Пирогов” ЕАД – част 9. [ted:347634-2026](https://ted.europa.eu/en/notice/-/detail/347634-2026)

Signals with no tender (false alarms): 2023-01-06 МИНИСТЕРСТВО НА КУЛТУРАТА (8411-2023); 2023-11-20 WIELKOPOLSKIE CENTRUM ONKOLOGII (701951-2023); 2024-12-27 AZIENDA PROVINCIALE PER I SERVIZI SANITARI DI TRENTO (796731-2024).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
