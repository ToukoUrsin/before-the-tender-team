# DEAD: IT end of support: buyer named the product in a TED notice, vendor published the end date (strict match)

**Idea.** A buyer's own tender notice shows it runs a product version (Windows Server 2012, SQL Server 2014, Drupal 7, vSphere 7 ...). The vendor has published the day support ends. Expect the buyer's replacement or migration tender around that day.
**Rule.** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product itself, published between 18 months before and 6 months after that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version (title, lot titles, description) + vendor lifecycle pages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.86, interval 0.50 to 1.48, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1376 in the file, 793 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.8%: 30 of 793 (95% interval 2.7% to 5.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 3.3%; n=706) |
| Baseline 2: matched organisations without the signal | 0% (2385 control organisations) |
| Same organisations, same length of time just before the signal | 1.2% |
| Lift over random days | 0.86 (95% interval 0.50 to 1.48) |
| Lift over matched organisations | 61.00 (95% interval 3.74 to 995.88) |
| Lead time (signal to tender) | median 278.0 days; middle half 85.2 to 578.5; 97% at least 30 days ahead (n=30) |
| Real tenders in scope | 44204; caught 55 (0.1%); missed 44149 |
| Of those in Viran's dataset | 383 in scope, 2 caught |

## What to tune: how far around the end-of-support day we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-365, 90] | 845 | 2.6% (22) | 0.1% (32 of 44204) | 0.88 |
| balanced | 180 | 793 | 3.8% (30) | 0.1% (55 of 44204) | 0.86 |
| wide | [-730, 365] | 787 | 5.7% (45) | 0.2% (86 of 44204) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 793 scoreable signals (need 30)
- FAIL **hit rate**: 3.8%, 95% interval 2.7% to 5.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.86 (95% interval 0.50 to 1.48) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 61.00 (95% interval 3.74 to 995.88) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 278.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-15: before 4.5% (25 of 555), after 2.1% (5 of 238)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 12. Same procedure as the signal: 21. Share not ahead: 20%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1376.

## Out of time
- cut 2023-12-15: before 4.5% (25 of 555), after 2.1% (5 of 238). Does not hold.

## Organisations
- 1164 organisations in the signals, 1164 found as buyers in the corpus (544 exact name, 0 by name inside name, 0 by key words, 620 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-05: Berliner Wasserbetriebe, competition notice 565726-2021 names Windows 10: "...Software Paketierung Paketierung von Softwarepaketen für Windows 10 (und folgende Versionen) mit Microfocus Zenworks Configuration Management 2020 (und folgende Versionen...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/565726-2021)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product itself, published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2024-08-13, 1012 days later: Berliner Wasserbetriebe, Rahmenvertrag für die Umstellung von 3.680 Softwarepaketen. [ted:485940-2024](https://ted.europa.eu/en/notice/-/detail/485940-2024)
- **Saw** 2022-06-15: AYUNTAMIENTO DE BARCELONA, planning notice 265416-2022 names Drupal 9: "...ización de contenidos de las webs de la Primera y Tercera Tenencias de Alcaldía y de la Gerencia Municipal Oficina Técnica de racionalización, reconversión a Drupal 9, co...". Vendor end of support 2023-11-01.. [source](https://ted.europa.eu/en/notice/-/detail/265416-2022)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product itself, published between 18 months before and 6 months after that day. Window closes 2024-04-29.  
  **Happened** 2022-09-07, 84 days later: AYUNTAMIENTO DE BARCELONA, Oficina técnica de conceptualización, diseño, programación, mantenimiento técnico y actualización de contenidos de las webs de la Primera y Tercera Tenencias de Alcaldía y de la Gerencia Municipal. [ted:487442-2022](https://ted.europa.eu/en/notice/-/detail/487442-2022)
- **Saw** 2022-08-03: Stiftung Deutsches Hygiene-Museum, competition notice 424121-2022 names Dynamics NAV 2009-2018 (Navision): "...Upgrade und Erweiterung ERP-System (Microsoft Dynamics NAV 2015) Die Stiftung Deutsches Hygiene-Museum Dresden (DHMD) plant das Upgrade und die Funktionserweiterung ihres...". Vendor end of support 2023-01-10.. [source](https://ted.europa.eu/en/notice/-/detail/424121-2022)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product itself, published between 18 months before and 6 months after that day. Window closes 2023-07-09.  
  **Happened** 2022-09-16, 44 days later: Stiftung Deutsches Hygiene-Museum, Upgrade und Erweiterung ERP-System (Microsoft Dynamics NAV 2015). [ted:505620-2022](https://ted.europa.eu/en/notice/-/detail/505620-2022)
- **Saw** 2023-01-03: АГЕНЦИЯ "МИТНИЦИ", result notice 3064-2023 names IBM/HCL Notes Domino (9.0.x / 10.0.x and Lotus-era): "...r (Security Orchestration, Automation And Response)“ „Доставка на лицензи за поддръжка, актуализации и права за ползване на нови версии на софтуерни продукти HCL Domino з...". Vendor end of support 2024-06-01.. [source](https://ted.europa.eu/en/notice/-/detail/3064-2023)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product itself, published between 18 months before and 6 months after that day. Window closes 2024-11-28.  
  **Happened** 2023-09-22, 262 days later: АГЕНЦИЯ "МИТНИЦИ", „Доставка на лицензи за поддръжка и права на ползване за софтуерни продукти и развитие на Технологичната архитектура на АМ“. [ted:569239-2023](https://ted.europa.eu/en/notice/-/detail/569239-2023)
- **Saw** 2024-03-18: Akademia Górniczo-Hutnicza im. Stanisława Staszica w Krakowie, competition notice 160867-2024 names Windows 10: "...Przedłużenie subskrypcji zbiorowej na posiadany system operacyjny Microsoft Windows 10 Pro lub równoważny dla WI AGH na okres 36 miesięcy - DE-dzp.272-93/24 Przedłużenie ...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/160867-2024)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product itself, published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2025-09-19, 550 days later: Akademia Górniczo-Hutnicza im. Stanisława Staszica w Krakowie, Dostawa 36 miesięcznej subskrypcji pakietu Microsoft 365 A3 wraz z pakietami dodatkowymi i platformą szkoleniową dla AGH w Krakowie - KC-DE-zp.272-540/25. [ted:615291-2025](https://ted.europa.eu/en/notice/-/detail/615291-2025)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-09-19 MINISTRSTVO ZA ZUNANJE ZADEVE; 2023-11-01 ДЪРЖАВЕН ФОНД "ЗЕМЕДЕЛИЕ".
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824738-2026](https://ted.europa.eu/en/notice/-/detail/824738-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
