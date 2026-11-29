# PROVEN: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 17601 in the file, 17033 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 10236 of 17033 (95% interval 59% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 60%; n=17027) |
| Baseline 2: matched organisations without the signal | 15% (6803 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.51 (95% interval 1.48 to 1.55) |
| Lift over matched organisations | 4.05 (95% interval 3.89 to 4.20) |
| Lead time (signal to tender) | median 364.0 days; middle half 301.0 to 524.0; 99% at least 30 days ahead (n=10236) |
| Real tenders in scope | 387650; caught 18232 (4.7%); missed 369418 |
| Of those in Viran's dataset | 1784 in scope, 24 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 17100 | 49% (8404) | 3.5% (13412 of 387650) | 1.55 |
| balanced | 90 | 17033 | 60% (10236) | 4.7% (18232 of 387650) | 1.51 |
| wide | 270 | 16778 | 69% (11615) | 6.8% (26298 of 387650) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17033 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 59% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.51 (95% interval 1.48 to 1.55) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.05 (95% interval 3.89 to 4.20) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 364.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-14: before 61% (7250 of 11931), after 59% (2986 of 5102)

## Leakage
- Signals with any linked tender: 12500. Tender on or before the signal (and none after): 15. Same procedure as the signal: 16. Share not ahead: 0.1%.
- Hits inside 7 days: 37 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 17601.

## Out of time
- cut 2023-04-14: before 61% (7250 of 11931), after 59% (2986 of 5102). Holds.

## Organisations
- 6561 organisations in the signals, 6561 found as buyers in the corpus (3302 exact name, 6 by name inside name, 2 by key words, 3251 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-10: Zakład Karny w Strzelinie, Sukcesywne dostawy art. spoż. do wskazanych jednostek organizacyjnych Służby Więziennej tj.: Strzelin, Wrocław, Oleśnica | Estimated timing for further notices: III kwartał 2022 | parsed window 2022-07-01..2022-09-30 (quarter) (573311-2021). [source](https://ted.europa.eu/en/notice/-/detail/573311-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-11-13.  
  **Happened** 2022-05-27, 198 days later: Zakład Karny, Dostawy art. spożywczych. [ted:283078-2022](https://ted.europa.eu/en/notice/-/detail/283078-2022)
- **Saw** 2022-04-01: Instytut "Centrum Zdrowia Matki Polki", ZP/21/2022 - Dostawa materiałów opatrunkowych oraz wyrobów medycznych stosowanych przy zabiegach na salach operacyjnych i gabinetach medycznych dla In | Estimated timing for further notices: 24 miesiące | parsed window 2024-01-01..2024-07-01 (relative) (168430-2022). [source](https://ted.europa.eu/en/notice/-/detail/168430-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-06-30.  
  **Happened** 2024-03-11, 710 days later: Instytut „Centrum Zdrowia Matki Polki”, SZP.281.12.2024 - Dostawa implantów celem utworzenia depozytu dla Instytutu „CZMP”. [ted:146956-2024](https://ted.europa.eu/en/notice/-/detail/146956-2024)
- **Saw** 2022-09-20: Szpital Powiatowy w Chrzanowie, Dostawa leków z programów lekowych dla Szpitala Powiatowego w Chrzanowie | Estimated timing for further notices: za 18 miesięcy | parsed window 2023-12-20..2024-06-20 (relative) (511478-2022). [source](https://ted.europa.eu/en/notice/-/detail/511478-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-06-18.  
  **Happened** 2024-02-26, 524 days later: Szpital Powiatowy, Dostawa leków oraz żywienia dojelitowego dla Szpitala Powiatowego w Chrzanowie - sprawa 18/2024. [ted:116164-2024](https://ted.europa.eu/en/notice/-/detail/116164-2024)
- **Saw** 2023-07-25: Cēsu novada Priekuļu apvienības pārvalde, Pārtikas produktu iegāde pirmsskolas izglītības iestādēm "Saulīte" un "Mežmaliņa" | Estimated timing for further notices: 07/2024 | parsed window 2024-07-01..2024-07-31 (month) (451763-2023). [source](https://ted.europa.eu/en/notice/-/detail/451763-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-10-14.  
  **Happened** 2024-05-21, 301 days later: Cēsu novada Līgatnes apvienības pārvalde, Pārtikas produktu piegāde Jauno Līderu vidusskolai. [ted:296452-2024](https://ted.europa.eu/en/notice/-/detail/296452-2024)
- **Saw** 2024-02-13: Gmina Wałcz, Odbiór i zagospodarowanie odpadów komunalnych z nieruchomości zamieszkałych na terenie Gminy Wałcz na terenie Gminy Wałcz | BT-95: Zamówienie powtarzalne jest cyklicznie, na podobnych zasadach. Kolejne postępowanie o udzielenie zamówienia planowane jest w marcu/kwietniu 2025 | parsed window 2025-04- (89913-2024). [source](https://ted.europa.eu/en/notice/-/detail/89913-2024)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-07-14.  
  **Happened** 2025-02-11, 364 days later: Gmina Wałcz, Odbiór i zagospodarowanie odpadów komunalnych  z nieruchomości zamieszkałych
 na terenie Gminy Wałcz. [ted:91631-2025](https://ted.europa.eu/en/notice/-/detail/91631-2025)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2023-11-15 Gmina Nowy Żmigród (694463-2023); 2022-01-19 chd vendee (28700-2022).
Tenders with no signal (misses): [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
