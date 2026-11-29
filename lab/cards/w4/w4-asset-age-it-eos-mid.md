# DEAD: IT end of support: buyer named the product in a TED notice, vendor published the end date (mid match)

**Idea.** A buyer's own tender notice shows it runs a product version (Windows Server 2012, SQL Server 2014, Drupal 7, vSphere 7 ...). The vendor has published the day support ends. Expect the buyer's replacement or migration tender around that day.
**Rule.** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product or its successor product, published between 18 months before and 6 months after that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices naming a product version (title, lot titles, description) + vendor lifecycle pages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.64 to 1.44, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1376 in the file, 793 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.2%: 57 of 793 (95% interval 5.6% to 9.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 6.0%; n=701) |
| Baseline 2: matched organisations without the signal | 1.8% (2385 control organisations) |
| Same organisations, same length of time just before the signal | 4.0% |
| Lift over random days | 0.96 (95% interval 0.64 to 1.44) |
| Lift over matched organisations | 3.81 (95% interval 2.18 to 6.65) |
| Lead time (signal to tender) | median 398.0 days; middle half 186.0 to 793.0; 98% at least 30 days ahead (n=57) |
| Real tenders in scope | 44204; caught 156 (0.4%); missed 44048 |
| Of those in Viran's dataset | 383 in scope, 14 caught |

## What to tune: how far around the end-of-support day we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-365, 90] | 845 | 5.8% (49) | 0.2% (80 of 44204) | 1.06 |
| balanced | 180 | 793 | 7.2% (57) | 0.4% (156 of 44204) | 0.96 |
| wide | [-730, 365] | 787 | 11% (86) | 0.5% (242 of 44204) | 0.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 793 scoreable signals (need 30)
- FAIL **hit rate**: 7.2%, 95% interval 5.6% to 9.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.64 to 1.44) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.81 (95% interval 2.18 to 6.65) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 398.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-15: before 8.8% (49 of 555), after 3.4% (8 of 238)

## Leakage
- Signals with any linked tender: 188. Tender on or before the signal (and none after): 21. Same procedure as the signal: 25. Share not ahead: 11%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1376.

## Out of time
- cut 2023-12-15: before 8.8% (49 of 555), after 3.4% (8 of 238). Does not hold.

## Organisations
- 1164 organisations in the signals, 1164 found as buyers in the corpus (544 exact name, 0 by name inside name, 0 by key words, 620 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-17: Naukowa i Akademicka Sieć Komputerowa - Państwowy Instytut Badawczy, competition notice 417791-2021 names Office 2019: "...ętu/ Oprogramowania Laptop typu 1 70 Laptop typu 2 35 Laptop typu 3 5 Komputer stacjonarny typu 1 5 Monitor typu 1 100 Monitor typu 2 20 Oprogramowanie typu MS Office 201...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/417791-2021)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product or its successor product, published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2024-09-27, 1137 days later: Naukowa i Akademicka Sieć Komputerowa - Państwowy Instytut Badawczy, Dostawa laptopa wraz z akcesoriami i oprogramowaniem oraz serwerów mobilnych. [ted:582926-2024](https://ted.europa.eu/en/notice/-/detail/582926-2024)
- **Saw** 2023-01-10: Technological University Dublin (TU Dublin), result notice 15267-2023 names Skype for Business Server 2015/2019 (and Lync): "...Unified Communications The University has a Microsoft Skype for Business solution in place to provide telephony services to approximately two hundred and twenty staff mem...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/15267-2023)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product or its successor product, published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2025-03-13, 793 days later: Technological University Dublin (TU Dublin), Establishment of Consultant Panel for Enhancing Processes, Systems, Teams, and Structures under title III services for Technological University Dublin at Technological University Dublin. [ted:165090-2025](https://ted.europa.eu/en/notice/-/detail/165090-2025)
- **Saw** 2023-01-20: Deutsche Rentenversicherung Knappschaft-Bahn-See (KBS) Verwaltungsgebäude Trimonte Park 2/3., competition notice 41562-2023 names IBM/HCL Notes Domino (9.0.x / 10.0.x and Lotus-era): "...llen Betriebssystem- und Applikationsumgebung (Microsoft Windows 10 Version 21H2 Enterprise 64 Bit (perspektivisch auch Windows 11 Version 22H2 Enterprise) und HCL Notes ...". Vendor end of support 2024-06-0. [source](https://ted.europa.eu/en/notice/-/detail/41562-2023)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product or its successor product, published between 18 months before and 6 months after that day. Window closes 2024-11-28.  
  **Happened** 2024-02-22, 398 days later: Deutsche Rentenversicherung Knappschaft-Bahn-See, Rahmenvertrag über die Lieferung von Notebooks sowie die Erbringung von Dienstleistungen. [ted:111985-2024](https://ted.europa.eu/en/notice/-/detail/111985-2024)
- **Saw** 2024-05-02: Agence Intercommunale IDETA scrl, competition notice 261381-2024 names Exchange Server 2016: "... des postes 1 à 7 sont des prix forfaitaires. Installation et mise en service L’installation et la mise en service consiste en la réinstallation d'un serveur Exchange 201...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/261381-2024)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product or its successor product, published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2024-11-04, 186 days later: Agence Intercommunale IDETA scrl, Renouvellement de l'infrastructure serveurs de virtualisation. [ted:668333-2024](https://ted.europa.eu/en/notice/-/detail/668333-2024)
- **Saw** 2025-09-15: Komenda Wojewódzka Policji w Krakowie, competition notice 600759-2025 names Exchange Server 2019: "...iotem zamówienia jest dostawa licencji wymaganych do aktualizacji obecnie funkcjonującego systemu pocztowego Microsoft Exchange Server 2010 do wersji Microsoft Exchange S...". Vendor end of support 2025-10-14.. [source](https://ted.europa.eu/en/notice/-/detail/600759-2025)  
  **Predicted** If a buyer's TED notice names a product version and the vendor has published its end-of-support day, expect from the same buyer an IT tender whose text names the old product or its successor product, published between 18 months before and 6 months after that day. Window closes 2026-04-12.  
  **Happened** 2025-11-07, 53 days later: Komenda Wojewódzka Policji w Krakowie, Dostawa licencji systemu pocztowego. [ted:739112-2025](https://ted.europa.eu/en/notice/-/detail/739112-2025)

Signals with no tender (false alarms): 2021-01-04 Szegedi Tudományegyetem; 2022-10-18 MINISTRSTVO ZA JAVNO UPRAVO; 2023-11-07 ORASUL BALS.
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824738-2026](https://ted.europa.eu/en/notice/-/detail/824738-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
