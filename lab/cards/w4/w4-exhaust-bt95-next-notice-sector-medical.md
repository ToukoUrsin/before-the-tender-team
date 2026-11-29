# PARTIAL: TED next-notice field, sector medical

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.09 (95% interval 1.06 to 1.12) over a baseline of 65%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 4614 in the file, 3985 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 2830 of 3985 (95% interval 70% to 72%) |
| Baseline 1: same organisations, random days away from the signal's own window | 65% (organisation level; after the signal: 71%; n=3985) |
| Baseline 2: matched organisations without the signal | 34% (2211 control organisations) |
| Same organisations, same length of time just before the signal | 71% |
| Lift over random days | 1.09 (95% interval 1.06 to 1.12) |
| Lift over matched organisations | 2.10 (95% interval 2.01 to 2.21) |
| Lead time (signal to tender) | median 467.0 days; middle half 306.0 to 704.0; 99% at least 30 days ahead (n=2830) |
| Real tenders in scope | 114152; caught 8427 (7.4%); missed 105725 |
| Of those in Viran's dataset | 899 in scope, 38 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 4051 | 64% (2580) | 5.7% (6550 of 114152) | 1.09 |
| balanced | 90 | 3985 | 71% (2830) | 7.4% (8427 of 114152) | 1.09 |
| wide | 270 | 3626 | 80% (2907) | 11% (12175 of 114152) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3985 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 70% to 72% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 1.06 to 1.12) over a baseline of 65%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.10 (95% interval 2.01 to 2.21) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 467.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-08: before 70% (1955 of 2792), after 73% (875 of 1193)

## Leakage
- Signals with any linked tender: 3245. Tender on or before the signal (and none after): 1. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 6 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4614.

## Out of time
- cut 2023-02-08: before 70% (1955 of 2792), after 73% (875 of 1193). Holds.

## Organisations
- 1090 organisations in the signals, 1090 found as buyers in the corpus (609 exact name, 0 by name inside name, 0 by key words, 481 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-12: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, Dostawa wyrobów do wykonywania zabiegów kardiologicznych | Estimated timing for further notices: Pierwsza polowa 2022 r. | parsed window 2022-01-01..2022-12-31 (year) (177837-2021). [source](https://ted.europa.eu/en/notice/-/detail/177837-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-07-22, 466 days later: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, Dostawa sprzętu medycznego. [ted:397425-2022](https://ted.europa.eu/en/notice/-/detail/397425-2022)
- **Saw** 2021-05-21: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach, „Dostawa zestawów do pobierania i preparatyki przeznaczonych do bezpośredniego automatycznego systemu rozdziału i preparatyki krwi pełnej oraz do prod | Estimated timing for further notices: Czerwiec 2022 | parsed window 2022-06-01..2022-06-30 (month) (254218-2021). [source](https://ted.europa.eu/en/notice/-/detail/254218-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-13.  
  **Happened** 2022-03-23, 306 days later: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach, Dostawa pojemników do pobierania i preparatyki krwi. [ted:151241-2022](https://ted.europa.eu/en/notice/-/detail/151241-2022)
- **Saw** 2022-04-15: assistance publique hopitaux de paris, fourniture de produits de contraste triiodes et PRODUITS D'Irm a base de gadolinium | Estimated timing for further notices: prochaine publication d'avis de marché au second trimestre 2025 | parsed window 2025-04-01..2025-06-30 (quarter) (199214-2022). [source](https://ted.europa.eu/en/notice/-/detail/199214-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-03-12, 1062 days later: AGEPS, Fourniture de PRODUITS DE CONTRASTE. [ted:158819-2025](https://ted.europa.eu/en/notice/-/detail/158819-2025)
- **Saw** 2022-07-29: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Dostawa różnych produktów leczniczych, w tym środków antywirusowych do użytku ogólnoustrojowego (programy lekowe) dla SPWSZ w Szczecinie | Estimated timing for further notices: ROK 2023 | parsed window 2023-01-01..2023-12-31 (year) (412191-2022). [source](https://ted.europa.eu/en/notice/-/detail/412191-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-09-30.  
  **Happened** 2023-04-14, 259 days later: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Dostawa różnych produktów leczniczych, w tym środki antybakteryjne do użytku ogólnoustrojowego, betablokery, środki przeciw nadciśnieniu, produkty dla niemowląt, specjalne produkty odżywcze, środki.... [ted:223665-2023](https://ted.europa.eu/en/notice/-/detail/223665-2023)
- **Saw** 2023-08-14: Instytut "Centrum Zdrowia Matki Polki", „ZP/66/2023 - Dostawa przyrządów używanych na salach operacyjnych dla Klinik Instytutu „CZMP” | Estimated timing for further notices: 24 miesiące | parsed window 2025-05-14..2025-11-14 (relative) (493344-2023). [source](https://ted.europa.eu/en/notice/-/detail/493344-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-11-12.  
  **Happened** 2025-07-18, 704 days later: Instytut „Centrum Zdrowia Matki Polki”, SZP.281.56.2025 - Dostawa sprzętu medycznego – generatora w ramach subwencji MNiSW dla Instytutu „CZMP”. [ted:471022-2025](https://ted.europa.eu/en/notice/-/detail/471022-2025)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2021-02-17 Groupement hospitalier Haute Corse (81707-2021); 2022-01-11 chu de bordeaux (13427-2022).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824628-2026](https://ted.europa.eu/en/notice/-/detail/824628-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
