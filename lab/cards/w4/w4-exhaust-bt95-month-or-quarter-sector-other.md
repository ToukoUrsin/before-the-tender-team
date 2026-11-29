# PROVEN: TED next-notice field (day, month or quarter stated), sector other

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3147 in the file, 2314 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 1076 of 2314 (95% interval 44% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 46%; n=2314) |
| Baseline 2: matched organisations without the signal | 4.7% (3364 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.75 (95% interval 1.62 to 1.90) |
| Lift over matched organisations | 9.80 (95% interval 8.12 to 11.82) |
| Lead time (signal to tender) | median 365.0 days; middle half 279.8 to 763.0; 99% at least 30 days ahead (n=1076) |
| Real tenders in scope | 151235; caught 1489 (1.0%); missed 149746 |
| Of those in Viran's dataset | 598 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2427 | 35% (858) | 0.7% (1081 of 151235) | 1.82 |
| balanced | 90 | 2314 | 46% (1076) | 1.0% (1489 of 151235) | 1.75 |
| wide | 270 | 2058 | 59% (1211) | 1.4% (2131 of 151235) | 1.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2314 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 44% to 49% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.75 (95% interval 1.62 to 1.90) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.80 (95% interval 8.12 to 11.82) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 365.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-02: before 42% (681 of 1624), after 57% (395 of 690)

## Leakage
- Signals with any linked tender: 1430. Tender on or before the signal (and none after): 3. Same procedure as the signal: 7. Share not ahead: 0.4%.
- Hits inside 7 days: 2 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3147.

## Out of time
- cut 2022-12-02: before 42% (681 of 1624), after 57% (395 of 690). Holds.

## Organisations
- 1533 organisations in the signals, 1533 found as buyers in the corpus (885 exact name, 0 by name inside name, 0 by key words, 648 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-22: Górnośląskie Przedsiębiorstwo Wodociągów Spółka Akcyjna, Dostawa siarczanu glinu w ilości 2140 ton używanego do uzdatniania wody przeznaczonej do spożycia przez ludzi. | Estimated timing for further notices: Maj 2022 r. | parsed window 2022-05-01..2022-05-31 (month) (316181-2021). [source](https://ted.europa.eu/en/notice/-/detail/316181-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-08-14.  
  **Happened** 2022-06-22, 365 days later: Górnośląskie Przedsiębiorstwo Wodociągów Spółka Akcyjna, Dostawy kwasu solnego. [ted:336525-2022](https://ted.europa.eu/en/notice/-/detail/336525-2022)
- **Saw** 2022-04-12: HABITAT 08, Fourniture de peintures, papiers peints et produits connexes destinés à la réfection de logements ou parties communes d'HABITAT 08 | Estimated timing for further notices: Lancement prochain AO premier trimestre 2026 | parsed window 2026-01-01..2026-03-31 (quarter) (191647-2022). [source](https://ted.europa.eu/en/notice/-/detail/191647-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-05-15.  
  **Happened** 2026-03-09, 1427 days later: Habitat 08 - OPH des Ardennes, ACCORD-CADRE   FOURNITURES  DE  PEINTURES, PAPIERS-PEINTS ET  PRODUITS  CONNEXES  Années 2026 à 2030. [ted:163496-2026](https://ted.europa.eu/en/notice/-/detail/163496-2026)
- **Saw** 2022-11-14: Szkoła Policji w Pile, Dostawy wędlin i mięsa | Estimated timing for further notices: Pierwszy kwartał 2023 r. | parsed window 2023-01-01..2023-03-31 (quarter) (629604-2022). [source](https://ted.europa.eu/en/notice/-/detail/629604-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-05-15.  
  **Happened** 2023-04-19, 156 days later: Szkoła Policji w Pile, Dostawy mięsa i wędlin. [ted:231726-2023](https://ted.europa.eu/en/notice/-/detail/231726-2023)
- **Saw** 2023-04-12: Górnośląskie Przedsiębiorstwo Wodociągów Spółka Akcyjna, Dostawa kwasu solnego w ilości 7,2 tony | Estimated timing for further notices: styczeń / luty 2024 rok. | parsed window 2024-02-01..2024-02-29 (month) (219557-2023). [source](https://ted.europa.eu/en/notice/-/detail/219557-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-15.  
  **Happened** 2024-01-16, 279 days later: Górnośląskie Przedsiębiorstwo Wodociągów Spółka Akcyjna, Dostawa siarczanu glinu. [ted:29284-2024](https://ted.europa.eu/en/notice/-/detail/29284-2024)
- **Saw** 2023-11-29: ТЕРИТОРИАЛНО ПОДЕЛЕНИЕ "ДЪРЖАВНО ЛОВНО СТОПАНСТВО "КОРМИСОШ" - гр. ЛЪКИ", „Доставка на хранителни продукти, напитки, тютюн и свързани с него продукти за нуждите на ТП ДЛС „Кормисош” – гр. Лъки, за срок от 24 месеца, по обосо | Estimated timing for further notices: 21.11.2025г. | parsed window 2025-11-21..2025-11-21 (date) (724477-2023). [source](https://ted.europa.eu/en/notice/-/detail/724477-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-19.  
  **Happened** 2025-12-31, 763 days later: ТЕРИТОРИАЛНО ПОДЕЛЕНИЕ "ДЪРЖАВНО ЛОВНО СТОПАНСТВО "КОРМИСОШ" - гр. ЛЪКИ", „Доставка на хранителни продукти, напитки, тютюн и свързани с него продукти за нуждите на ТП „ДЛС-КОРМИСОШ, за срок от 24 месеца“, по обособени позиции. [ted:870196-2025](https://ted.europa.eu/en/notice/-/detail/870196-2025)

Signals with no tender (false alarms): 2023-01-25 SĄD APELACYJNY W SZCZECINIE (51365-2023); 2021-04-02 Chambre de commerce et d'industrie de la Région Nord de France (163694-2021); 2022-02-18 mairie de Talence (87313-2022).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
