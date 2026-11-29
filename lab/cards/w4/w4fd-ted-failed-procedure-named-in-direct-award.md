# PARTIAL: The direct award names the failed procedure: exact identifier join

**Idea.** A buyer that awards without a call because the tender failed must give the legal ground; the notice form has a field for the identifier of the failed procedure.
**Rule.** If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED result notices (eForms) with a lot without a winner; tender side: TED award notices without a call that quote the procedure identifier

**Verdict: PARTIAL.** fails: hit rate (0.4%, 95% interval 0.2% to 0.5% (lower end must reach 10%)); fails: the code is not in tenders before the signal (3 of 26 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.13 to 1.17) over a baseline of 81%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.4%: 22 of 6000 (95% interval 0.2% to 0.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 81% (organisation level; after the signal: 93%; n=6000) |
| Baseline 2: matched organisations without the signal | 77% (8153 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.15 (95% interval 1.13 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.20 (95% interval 1.18 to 1.22) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 26 codes ever seen in a notice |
| Lead time (signal to tender) | median 57.5 days; middle half 40.2 to 69.8; 77% at least 30 days ahead (n=22) |
| Real tenders in scope | 442907; caught 29 (0.0%); missed 442878 |
| Of those in Viran's dataset | 3030 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 0.3% (17) | 0.0% (23 of 442907) | 1.15 |
| balanced | 180 | 6000 | 0.4% (22) | 0.0% (29 of 442907) | 1.15 |
| wide | 365 | 4642 | 0.3% (14) | 0.0% (31 of 442907) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 0.4%, 95% interval 0.2% to 0.5% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 3 of 26 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.13 to 1.17) over a baseline of 81%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-29: before 0.3% (11 of 4206), after 0.6% (11 of 1794)

## Leakage
- Signals with any linked tender: 26. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 7.7%.
- Hits inside 7 days: 1 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.
- Codes seen in any notice: 26; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-09-29: before 0.3% (11 of 4206), after 0.6% (11 of 1794). Holds.

## Organisations
- 4152 organisations in the signals, 4152 found as buyers in the corpus (4152 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-24: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - СВЕТИ НИКОЛАЙ ЧУДОТВОРЕЦ ЕООД, Result notice, no winner in any lot (no-signed): Доставка на хранителни продукти за нуждите на МБАЛ „Св. Николай Чудотворец” ЕООД – гр. Лом, по четири обособени позиции (BEC43642-61BE-4D70-8828-4A6DA979CCE9). [source](https://ted.europa.eu/en/notice/-/detail/242439-2024)  
  **Predicted** If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2024-10-21.  
  **Happened** 2024-07-02, 69 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - СВЕТИ НИКОЛАЙ ЧУДОТВОРЕЦ ЕООД, Доставка на хранителни продукти за нуждите на МБАЛ „Св. Николай Чудотворец” ЕООД – гр. Лом – плодове и зеленчуци. [ted:391076-2024](https://ted.europa.eu/en/notice/-/detail/391076-2024)
- **Saw** 2024-08-22: Aktsiaselts Lääne-Tallinna Keskhaigla, Result notice, no winner in any lot (no tenders received): Antidootide ostmine (74180203-FFA2-4203-8993-227B98760DB6). [source](https://ted.europa.eu/en/notice/-/detail/504515-2024)  
  **Predicted** If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2025-02-18.  
  **Happened** 2024-10-17, 56 days later: Aktsiaselts Lääne-Tallinna Keskhaigla, Antidootide ostmine KORDUSHANGE. [ted:628780-2024](https://ted.europa.eu/en/notice/-/detail/628780-2024)
- **Saw** 2024-10-31: 2 WOJSKOWY ODDZIAŁ GOSPODARCZY, Result notice, no winner in any lot (several reasons): Dostawa materiałów, filtrów i części zamiennych do pojazdów (4 zadania) (74E4E904-89B7-46DA-9C8A-63ED665E3580). [source](https://ted.europa.eu/en/notice/-/detail/662883-2024)  
  **Predicted** If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2025-04-29.  
  **Happened** 2024-11-15, 15 days later: 2 WOJSKOWY ODDZIAŁ GOSPODARCZY, Dostawa filtrów do pojazdów. [ted:696772-2024](https://ted.europa.eu/en/notice/-/detail/696772-2024)
- **Saw** 2026-02-24: ТРАКИЙСКИ УНИВЕРСИТЕТ, Result notice, no winner in any lot (all tenders rejected): „Периодична доставка на ветеринарномедицински лекарствени продукти за нуждите на Структурни звена и Университетска ветеринарна болница с клиники при Тракийски у (8686D757-92B2-467E-8D84-A308D52898AC). [source](https://ted.europa.eu/en/notice/-/detail/127930-2026)  
  **Predicted** If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2026-08-23.  
  **Happened** 2026-07-21, 147 days later: ТРАКИЙСКИ УНИВЕРСИТЕТ, „ Ветеринарни клинични консумативи". [ted:502096-2026](https://ted.europa.eu/en/notice/-/detail/502096-2026)
- **Saw** 2026-04-01: Komenda Wojewódzka Policji w Krakowie, Result notice, no winner in any lot (no tenders received): Świadczenie usług z zakresu medycyny pracy dla policjantów i pracowników Policji woj. małopolskiego – Komendy Powiatowej Policji w Olkuszu i Suchej Beskidzkiej (B72748C9-1027-4259-8439-CE4194BC9C01). [source](https://ted.europa.eu/en/notice/-/detail/225860-2026)  
  **Predicted** If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days. Window closes 2026-09-28.  
  **Happened** 2026-05-11, 40 days later: Komenda Wojewódzka Policji w Krakowie, Świadczenie usług z zakresu medycyny pracy dla policjantów i pracowników Policji woj. małopolskiego – Komendy Powiatowej Policji w Suchej Beskidzkiej. [ted:320841-2026](https://ted.europa.eu/en/notice/-/detail/320841-2026)

Signals with no tender (false alarms): 2024-01-02 Alcaldía del Ayuntamiento de Azuqueca de Henares (A3BD24B5-5347-4DD9-A5FE-F95BAB46DE7E); 2024-11-21 Bundesanstalt für Immobilienaufgaben, vertreten durch das Bundesamt für Bauwesen und Raumordnung (2DFBDA71-A415-4043-B9FE-D1B6408CD669); 2025-09-02 Municipiul Cluj-Napoca (92F349D6-01CE-4863-8399-16E28C0D0354).
Tenders with no signal (misses): [ted:824542-2026](https://ted.europa.eu/en/notice/-/detail/824542-2026) 2026-11-27; [ted:824545-2026](https://ted.europa.eu/en/notice/-/detail/824545-2026) 2026-11-27; [ted:824548-2026](https://ted.europa.eu/en/notice/-/detail/824548-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-prev-procedure-ids.jsonl (1805 tenders). Thresholds: lab/bench.py, top of file.
