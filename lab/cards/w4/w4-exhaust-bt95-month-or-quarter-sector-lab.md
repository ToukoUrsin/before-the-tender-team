# PARTIAL: TED next-notice field (day, month or quarter stated), sector lab

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.99 (95% interval 1.09 to 3.64) over a baseline of 21%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 77 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 22 of 52 (95% interval 30% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 42%; n=52) |
| Baseline 2: matched organisations without the signal | 7.7% (259 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.99 (95% interval 1.09 to 3.64) |
| Lift over matched organisations | 5.00 (95% interval 1.96 to 12.77) |
| Lead time (signal to tender) | median 511.0 days; middle half 347.0 to 941.8; 96% at least 30 days ahead (n=22) |
| Real tenders in scope | 11193; caught 30 (0.3%); missed 11163 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 54 | 35% (19) | 0.2% (20 of 11193) | 2.43 |
| balanced | 90 | 52 | 42% (22) | 0.3% (30 of 11193) | 1.99 |
| wide | 270 | 43 | 47% (20) | 0.3% (38 of 11193) | 1.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 30% to 56% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.99 (95% interval 1.09 to 3.64) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.00 (95% interval 1.96 to 12.77) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 511.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-28: before 25% (9 of 36), after 81% (13 of 16)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 77.

## Out of time
- cut 2022-09-28: before 25% (9 of 36), after 81% (13 of 16). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 25 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-09: Szpital Specjalistyczny w Kościerzynie Sp. z o.o., DZP/24/22 DOSTAWA ODCZYNNIKÓW, TESTÓW I DROBNEGO SPRZĘTU LABORATORYJNEGO | Estimated timing for further notices: wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (489862-2022). [source](https://ted.europa.eu/en/notice/-/detail/489862-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-18, 740 days later: Szpital Specjalistyczny w Kościerzynie sp. z o.o., DZP/31/24 DOSTAWA ODCZYNNIKÓW, TESTÓW I DROBNEGO SPRZĘTU LABORATORYJNEGO DLA ZAKŁADU DIAGNOSTYKI LABOLATORYJNEJ I MIKROBIOLOGICZNEJ Z BANKIEM KRWI ORAZ ZAKŁADU PATOMORFOLOGII Z PROSEKTORIUM. [ted:558791-2024](https://ted.europa.eu/en/notice/-/detail/558791-2024)
- **Saw** 2022-10-04: Pomorski Uniwersytet Medyczny w Szczecinie, Dostawa akcesoriów i materiałów laboratoryjnych | Estimated timing for further notices: IV kwartał 2023 roku | parsed window 2023-10-01..2023-12-31 (quarter) (540226-2022). [source](https://ted.europa.eu/en/notice/-/detail/540226-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-09-15, 346 days later: Pomorski Uniwersytet Medyczny w Szczecinie, Dzierżawa spektrometru mas z chromatografem cieczowym do analiz toksykologicznych: UHPLC-MS/MS. [ted:557698-2023](https://ted.europa.eu/en/notice/-/detail/557698-2023)
- **Saw** 2023-02-24: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ООД, Доставка на водомери и компоненти за свързване към система за дистанционно отчитане | Estimated timing for further notices: януари 2026г. | parsed window 2026-01-01..2026-01-31 (month) (118262-2023). [source](https://ted.europa.eu/en/notice/-/detail/118262-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2026-02-19, 1091 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ООД, „Доставка на водомери за студена питейна вода и компоненти на системa за дистанционно отчитане за нуждите на ВиК ООД – Русе в шест обособени позиции“. [ted:119023-2026](https://ted.europa.eu/en/notice/-/detail/119023-2026)
- **Saw** 2023-10-09: AGENCJA MIENIA WOJSKOWEGO, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Pozna | Estimated timing for further notices: II kwartał 2024 | parsed window 2024-04-01..2024-06-30 (quarter) (608554-2023). [source](https://ted.europa.eu/en/notice/-/detail/608554-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-03-25, 168 days later: Agencja Mienia Wojskowego, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Poznaniu. [ted:176154-2024](https://ted.europa.eu/en/notice/-/detail/176154-2024)
- **Saw** 2024-04-29: Główny Inspektorat Ochrony Środowiska, Zakup materiałów eksploatacyjnych i zużywalnych do sieci KSPM w podziale na zadania | BT-95: Przewidywany termin publikacji kolejnych ogłoszeń: II kwartał 2025 roku | parsed window 2025-04-01..2025-06-30 (quarter) (252294-2024). [source](https://ted.europa.eu/en/notice/-/detail/252294-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-05-08, 374 days later: Główny Inspektorat Ochrony Środowiska, Zakup materiałów eksploatacyjnych i zużywalnych do sieci KSPM w podziale na zadania. [ted:296655-2025](https://ted.europa.eu/en/notice/-/detail/296655-2025)

Signals with no tender (false alarms): 2023-01-16 Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk (26708-2023); 2021-05-28 DIGImeto GmbH & Co. KG (269425-2021); 2021-12-24 Skatteforvaltningen (660402-2021).
Tenders with no signal (misses): [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:825870-2026](https://ted.europa.eu/en/notice/-/detail/825870-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
