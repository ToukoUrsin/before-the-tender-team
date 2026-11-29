# DEAD: IT end of support: buyer named the product in a TED notice, vendor published the end date (wide match)

**Idea.** A buyer's own tender notice shows it runs a product version (Windows Server 2012, SQL Server 2014, Drupal 7, vSphere 7 ...). The vendor has published the day support ends. Expect the buyer's replacement or migration tender around that day.
**Rule.** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer any IT tender of the same product family (names the old product, its successor, or the family words, e.g. server / ERP / website), published between 18 months before and 6 months after that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version (title, lot titles, description) + vendor lifecycle pages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.81 to 1.08, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1376 in the file, 793 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 251 of 793 (95% interval 29% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 32%; n=705) |
| Baseline 2: matched organisations without the signal | 24% (2385 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 0.93 (95% interval 0.81 to 1.08) |
| Lift over matched organisations | 1.30 (95% interval 1.11 to 1.53) |
| Lead time (signal to tender) | median 407.0 days; middle half 165.0 to 796.5; 92% at least 30 days ahead (n=251) |
| Real tenders in scope | 44204; caught 1649 (3.7%); missed 42555 |
| Of those in Viran's dataset | 383 in scope, 30 caught |

## What to tune: how far around the end-of-support day we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-365, 90] | 845 | 27% (225) | 2.3% (1011 of 44204) | 0.99 |
| balanced | 180 | 793 | 32% (251) | 3.7% (1649 of 44204) | 0.93 |
| wide | [-730, 365] | 787 | 39% (310) | 5.7% (2524 of 44204) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 793 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 29% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.81 to 1.08) over a baseline of 34%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.30 (95% interval 1.11 to 1.53) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 407.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-15: before 35% (192 of 555), after 25% (59 of 238)

## Leakage
- Signals with any linked tender: 615. Tender on or before the signal (and none after): 78. Same procedure as the signal: 46. Share not ahead: 5.2%.
- Hits inside 7 days: 5 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1376.

## Out of time
- cut 2023-12-15: before 35% (192 of 555), after 25% (59 of 238). Holds.

## Organisations
- 1164 organisations in the signals, 1164 found as buyers in the corpus (544 exact name, 0 by name inside name, 0 by key words, 620 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-30: Bundesrechenzentrum GmbH, result notice 215216-2021 names Office 2016: "...BRZ — Gebrauchtlizenzen MS Office 2016 Professional Plus Ausgeschrieben wurde die Lieferung von 4 200 gebrauchten Microsoft Office 2016 Professional Plus Volumenlizenzen ...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/215216-2021)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer any IT tender of the same product family (names the old product, its successor, or the family words, e.g. server / ERP / website), published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2024-08-09, 1197 days later: Bundesrechenzentrum GmbH, SonarQube2024. [ted:479830-2024](https://ted.europa.eu/en/notice/-/detail/479830-2024)
- **Saw** 2022-08-03: Stiftung Deutsches Hygiene-Museum, competition notice 424121-2022 names Dynamics NAV 2009-2018 (Navision): "...Upgrade und Erweiterung ERP-System (Microsoft Dynamics NAV 2015) Die Stiftung Deutsches Hygiene-Museum Dresden (DHMD) plant das Upgrade und die Funktionserweiterung ihres...". Vendor end of support 2023-01-10.. [source](https://ted.europa.eu/en/notice/-/detail/424121-2022)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer any IT tender of the same product family (names the old product, its successor, or the family words, e.g. server / ERP / website), published between 18 months before and 6 months after that day. Window closes 2023-07-09.  
  **Happened** 2022-09-16, 44 days later: Stiftung Deutsches Hygiene-Museum, Upgrade und Erweiterung ERP-System (Microsoft Dynamics NAV 2015). [ted:505620-2022](https://ted.europa.eu/en/notice/-/detail/505620-2022)
- **Saw** 2023-01-10: Technological University Dublin (TU Dublin), result notice 15267-2023 names Skype for Business Server 2015/2019 (and Lync): "...Unified Communications The University has a Microsoft Skype for Business solution in place to provide telephony services to approximately two hundred and twenty staff mem...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/15267-2023)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer any IT tender of the same product family (names the old product, its successor, or the family words, e.g. server / ERP / website), published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2025-03-13, 793 days later: Technological University Dublin (TU Dublin), Establishment of Consultant Panel for Enhancing Processes, Systems, Teams, and Structures under title III services for Technological University Dublin at Technological University Dublin. [ted:165090-2025](https://ted.europa.eu/en/notice/-/detail/165090-2025)
- **Saw** 2023-11-01: Zakład Ubezpieczeń Społecznych, competition notice 304440-2022 names VMware vSphere / ESXi 7: "...wnoważne objęte wsparciem producenta oprogramowania. 2) Udzieli konsultacji zdalnych w liczbie do 120 godzin. 3) Dostarczy licencjonowane oprogramowanie VMware vSphere v....". Vendor end of support 2025-10-02.. [source](https://ted.europa.eu/en/notice/-/detail/304440-2022)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer any IT tender of the same product family (names the old product, its successor, or the family words, e.g. server / ERP / website), published between 18 months before and 6 months after that day. Window closes 2026-03-31.  
  **Happened** 2024-04-11, 162 days later: Zakład Ubezpieczeń Społecznych, Zakup licencji oprogramowania VMware Site Recovery Manager lub dostawa oprogramowania równoważnego wraz ze wsparciem.. [ted:213602-2024](https://ted.europa.eu/en/notice/-/detail/213602-2024)
- **Saw** 2024-12-16: Public Services Agency, competition notice 769561-2024 names Windows 10: "...apter type-C-USB2.0-USB 2.0 type-C (male) to type-A (female)); USB hub – min. 1xUSB, Type-A port (optional); Cable Length, cm – min. 150; System requirements – Windows 10...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/769561-2024)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer any IT tender of the same product family (names the old product, its successor, or the family words, e.g. server / ERP / website), published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2026-01-27, 407 days later: Instituția Publică „Agenția Servicii Publice”, Licente pentru produs program pentru anul 2026. [ted:59428-2026](https://ted.europa.eu/en/notice/-/detail/59428-2026)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-10-14 VĮ Registrų centras; 2023-12-08 JUDETUL TIMIS.
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824738-2026](https://ted.europa.eu/en/notice/-/detail/824738-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
