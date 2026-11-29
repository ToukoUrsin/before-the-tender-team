# PARTIAL: Bulgaria: the direct award names the failed procedure (exact identifier join)

**Idea.** Bulgarian buyers fill in the identifier of the failed procedure in the direct award more than anyone else, so the two notices join exactly.
**Rule.** If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED result notices (eForms) of Bulgarian buyers with a lot without a winner; tender side: TED award notices without a call that quote the procedure identifier

**Verdict: PARTIAL.** fails: hit rate (5.9%, 95% interval 5.3% to 6.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 5378 in the file, 5378 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.9%: 316 of 5378 (95% interval 5.3% to 6.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 97%; n=5378) |
| Baseline 2: matched organisations without the signal | 69% (263 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.06 (95% interval 1.05 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.41 (95% interval 1.39 to 1.44) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 17 of 382 codes ever seen in a notice |
| Lead time (signal to tender) | median 67.0 days; middle half 48.0 to 105.0; 90% at least 30 days ahead (n=316) |
| Real tenders in scope | 42350; caught 358 (0.9%); missed 41992 |
| Of those in Viran's dataset | 143 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 5378 | 3.9% (212) | 0.5% (229 of 42350) | 1.07 |
| balanced | 180 | 5378 | 5.9% (316) | 0.9% (358 of 42350) | 1.06 |
| wide | 365 | 4197 | 5.8% (243) | 1.0% (419 of 42350) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5378 scoreable signals (need 30)
- FAIL **hit rate**: 5.9%, 95% interval 5.3% to 6.5% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 17 of 382 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.06 (95% interval 1.05 to 1.07) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 67.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-02: before 4.8% (179 of 3769), after 8.5% (137 of 1609)

## Leakage
- Signals with any linked tender: 382. Tender on or before the signal (and none after): 16. Same procedure as the signal: 0. Share not ahead: 4.2%.
- Hits inside 7 days: 3 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 5378.
- Codes seen in any notice: 382; already in a notice on or before the signal date: 17; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-10-02: before 4.8% (179 of 3769), after 8.5% (137 of 1609). Holds.

## Organisations
- 770 organisations in the signals, 770 found as buyers in the corpus (770 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-17: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД, Result notice, no winner in any lot (no tenders received): "Доставка на допълнителни лабораторни реактиви и консумативи и общ медицински консуматив за нуждите на МБАЛ "Д-р Атанас Дафовски" АД гр.Кърджали" (AC977577-6439-44A6-BE46-2AD64D512E93). [source](https://ted.europa.eu/en/notice/-/detail/628597-2024)  
  **Predicted** If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2025-04-15.  
  **Happened** 2024-12-04, 48 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД, "Доставка на реактиви за FIA8000 - клиничен анализатор, затворена система". [ted:741206-2024](https://ted.europa.eu/en/notice/-/detail/741206-2024)
- **Saw** 2024-10-23: АГЕНЦИЯ "ПЪТНА ИНФРАСТРУКТУРА", Result notice, no winner in any lot (all tenders rejected): „Доставка на фабрично нови МПС за нуждите на Агенция „Пътна инфраструктура“ (в т.ч. ЦА на АПИ и специализирани звена - 27бр. ОПУ, ИПМ и НТУ)“, по девет обособен (C0B5A20C-7314-4114-8B87-53A71BAD462D). [source](https://ted.europa.eu/en/notice/-/detail/641665-2024)  
  **Predicted** If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2025-04-21.  
  **Happened** 2025-03-13, 141 days later: АГЕНЦИЯ "ПЪТНА ИНФРАСТРУКТУРА", „Доставка на 3 броя фабрично нови електрически автомобили за нуждите на Агенция „Пътна инфраструктура“. [ted:162463-2025](https://ted.europa.eu/en/notice/-/detail/162463-2025)
- **Saw** 2025-08-11: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЙОВКОВЦИ ООД, Result notice, no winner in any lot (all tenders rejected): “Доставка на полиетиленови тръби (PE-HD) за питейно водоснабдяване и канализация, полипропиленови (РР) тръби за канализация и свързващи елементи към тях за нужд (9B70A684-8DD1-4249-97A3-068A71E2F40C). [source](https://ted.europa.eu/en/notice/-/detail/524071-2025)  
  **Predicted** If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2026-02-07.  
  **Happened** 2025-10-17, 67 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЙОВКОВЦИ ООД, “Доставка на полиетиленови тръби (PE-HD) за питейно водоснабдяване и канализация, полипропиленови (РР) тръби за канализация и свързващи елементи към тях за нуждите на “Водоснабдяване и канализация Йовковци” ООД, гр. Велико Търново”. [ted:685547-2025](https://ted.europa.eu/en/notice/-/detail/685547-2025)
- **Saw** 2025-08-26: ОБЩИНА ВРАЦА, Result notice, no winner in any lot (no tenders received): „Зимно поддържане на територията на община Враца за 2026 г. по две обособени позиции“ (F62549D8-BD7C-490B-BC64-6694D4C75654). [source](https://ted.europa.eu/en/notice/-/detail/554095-2025)  
  **Predicted** If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2026-02-22.  
  **Happened** 2025-12-09, 105 days later: ОБЩИНА ВРАЦА, „Зимно поддържане на територията на община Враца за 2026 г. по две обособени позиции“. [ted:815654-2025](https://ted.europa.eu/en/notice/-/detail/815654-2025)
- **Saw** 2026-03-24: ПРОФЕСИОНАЛНА ГИМНАЗИЯ ПО ДЪРВООБРАБОТВАНЕ И СТРОИТЕЛСТВО "ЦАР ИВАН АСЕН ВТОРИ", Result notice, no winner in any lot (no tenders received): „Доставка, монтаж и гаранционно обслужване на компютърна, периферна и аудио-визуална техника за СТЕМ Център в ПГДС "Цар Иван Асен II", гр. Хасково“ (51AC1371-A548-4EB5-A521-0E52DBC5B364). [source](https://ted.europa.eu/en/notice/-/detail/202455-2026)  
  **Predicted** If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2026-09-20.  
  **Happened** 2026-04-22, 29 days later: ПРОФЕСИОНАЛНА ГИМНАЗИЯ ПО ДЪРВООБРАБОТВАНЕ И СТРОИТЕЛСТВО "ЦАР ИВАН АСЕН ВТОРИ", Доставка, монтаж и гаранционно обслужване на периферна техника за СТЕМ Център в ПГДС "Цар Иван Асен II", гр. Хасково. [ted:274417-2026](https://ted.europa.eu/en/notice/-/detail/274417-2026)

Signals with no tender (false alarms): 2024-02-05 ТЕХНИЧЕСКИ УНИВЕРСИТЕТ (6DAD584C-E9D6-4B0E-86D8-1BA6C22CD5D3); 2024-11-27 УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ И СПЕШНА МЕДИЦИНА Н.И. ПИРОГОВ ЕАД (AE6F3D2C-2411-4BFC-A902-E19B06631B14); 2025-08-29 ОБЩИНА ЕЛХОВО (776462F4-1270-4208-9814-9FE65F1EDC7D).
Tenders with no signal (misses): [ted:824751-2026](https://ted.europa.eu/en/notice/-/detail/824751-2026) 2026-11-27; [ted:824768-2026](https://ted.europa.eu/en/notice/-/detail/824768-2026) 2026-11-27; [ted:824873-2026](https://ted.europa.eu/en/notice/-/detail/824873-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-prev-procedure-ids.jsonl (1805 tenders). Thresholds: lab/bench.py, top of file.
