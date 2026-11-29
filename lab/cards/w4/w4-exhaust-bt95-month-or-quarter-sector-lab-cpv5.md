# PARTIAL: TED next-notice field (day, month or quarter stated), sector lab (same 5-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.14 (95% interval 1.08 to 4.27) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 77 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 19 of 52 (95% interval 25% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 37%; n=52) |
| Baseline 2: matched organisations without the signal | 3.1% (259 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 2.14 (95% interval 1.08 to 4.27) |
| Lift over matched organisations | 9.29 (95% interval 2.36 to 36.60) |
| Lead time (signal to tender) | median 653.0 days; middle half 335.0 to 1013.5; 95% at least 30 days ahead (n=19) |
| Real tenders in scope | 11193; caught 26 (0.2%); missed 11167 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 54 | 28% (15) | 0.1% (17 of 11193) | 2.25 |
| balanced | 90 | 52 | 37% (19) | 0.2% (26 of 11193) | 2.14 |
| wide | 270 | 43 | 40% (17) | 0.3% (32 of 11193) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 25% to 50% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.14 (95% interval 1.08 to 4.27) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.29 (95% interval 2.36 to 36.60) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 653.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-28: before 22% (8 of 36), after 69% (11 of 16)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 77.

## Out of time
- cut 2022-09-28: before 22% (8 of 36), after 69% (11 of 16). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 25 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-08: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania | Estimated timing for further notices: 12.2021 | parsed window 2021-12-01..2021-12-31 (month) (508200-2021). [source](https://ted.europa.eu/en/notice/-/detail/508200-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2022-03-16.  
  **Happened** 2021-12-10, 63 days later: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Przedmiotem zamówienia jest dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania.. [ted:629876-2021](https://ted.europa.eu/en/notice/-/detail/629876-2021)
- **Saw** 2022-06-29: Główny Inspektorat Ochrony Środowiska, Zakup materiałów zużywalnych dla sieci KSPM w podziale na części | Estimated timing for further notices: II kwartał 2023 roku; | parsed window 2023-04-01..2023-06-30 (quarter) (349129-2022). [source](https://ted.europa.eu/en/notice/-/detail/349129-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-05-15, 320 days later: Główny Inspektorat Ochrony Środowiska, Zakup materiałów zużywalnych dla sieci KSPM w podziale na części. [ted:286322-2023](https://ted.europa.eu/en/notice/-/detail/286322-2023)
- **Saw** 2022-09-28: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - ВАРНА ООД, Доставка на водомери за питейна вода, радиомодули за дистанционно отчитане на водомери, водомерни шахти с монтирани водомери за питейна вода и устройс | Estimated timing for further notices: м. септември 2024г. | parsed window 2024-09-01..2024-09-30 (month) (530616-2022). [source](https://ted.europa.eu/en/notice/-/detail/530616-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-07-12, 653 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - ВАРНА ООД, Доставка на водомери за питейна вода и фиксирани системи за отчитане по обособени позиции за нуждите на „Водоснабдяване и канализация – Варна“ ООД. [ted:418051-2024](https://ted.europa.eu/en/notice/-/detail/418051-2024)
- **Saw** 2023-05-17: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ООД, Доставка на водомери и компоненти за свързване към система за дистанционно отчитане | Estimated timing for further notices: март 2026г. | parsed window 2026-03-01..2026-03-31 (month) (292877-2023). [source](https://ted.europa.eu/en/notice/-/detail/292877-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-02-19, 1009 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ООД, „Доставка на водомери за студена питейна вода и компоненти на системa за дистанционно отчитане за нуждите на ВиК ООД – Русе в шест обособени позиции“. [ted:119023-2026](https://ted.europa.eu/en/notice/-/detail/119023-2026)
- **Saw** 2023-08-16: SPITALUL CLINIC PANAIT SIRBU, Furnizare consumabile medicale F.I.V. | Estimated timing for further notices: 15.08.2026 | parsed window 2026-08-15..2026-08-15 (date) (499221-2023). [source](https://ted.europa.eu/en/notice/-/detail/499221-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2026-11-13.  
  **Happened** 2026-11-10, 1182 days later: SPITALUL CLINIC PANAIT SIRBU, Furnizare reactivi, consumabile medicale si chirie echipament. [ted:780171-2026](https://ted.europa.eu/en/notice/-/detail/780171-2026)

Signals with no tender (false alarms): 2023-01-16 Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk (26708-2023); 2021-05-28 DIGImeto GmbH & Co. KG (269425-2021); 2022-01-12 cnam (15140-2022).
Tenders with no signal (misses): [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:825870-2026](https://ted.europa.eu/en/notice/-/detail/825870-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
