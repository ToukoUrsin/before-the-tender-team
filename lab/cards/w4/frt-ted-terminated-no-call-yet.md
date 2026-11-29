# DEAD: Control: a terminated contract, and no call is out yet

**Idea.** The two termination lists under the same restriction as the no-call-yet bridge files.
**Rule.** If a modification or direct-award notice says a contract was terminated and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.70 to 1.22, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 919 in the file, 654 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 83 of 654 (95% interval 10% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 13%; n=654) |
| Baseline 2: matched organisations without the signal | 1.6% (2314 control organisations) |
| Same organisations, same length of time just before the signal | 1.7% |
| Lift over random days | 0.93 (95% interval 0.70 to 1.22) |
| Lift over matched organisations | 7.52 (95% interval 4.06 to 13.94) |
| Lead time (signal to tender) | median 111.0 days; middle half 56.0 to 195.5; 87% at least 30 days ahead (n=83) |
| Real tenders in scope | 121817; caught 268 (0.2%); missed 121549 |
| Of those in Viran's dataset | 820 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 790 | 8.7% (69) | 0.1% (152 of 121817) | 1.23 |
| balanced | 365 | 654 | 13% (83) | 0.2% (268 of 121817) | 0.93 |
| wide | 730 | 417 | 20% (85) | 0.4% (427 of 121817) | 0.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 654 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 10% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.70 to 1.22) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.52 (95% interval 4.06 to 13.94) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 111.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-29: before 15% (67 of 458), after 8.2% (16 of 196)

## Leakage
- Signals with any linked tender: 141. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0.7%.
- Hits inside 7 days: 2 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 919.

## Out of time
- cut 2025-01-29: before 15% (67 of 458), after 8.2% (16 of 196). Does not hold.

## Organisations
- 669 organisations in the signals, 669 found as buyers in the corpus (267 exact name, 0 by name inside name, 0 by key words, 402 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-07: JUDETUL BACAU, Direct award justified by a terminated contract ("rezilierea"): Lucrari pentru continuarea obiectivului “REGIUNEA NORD-EST-AXA RUTIERA STRATEGICA 3: NEAMT-BACAU - DJ 241 (limita judet Vrancea – Podu Turcului–Izvoru Berheciul (210574-2023). [source](https://ted.europa.eu/en/notice/-/detail/210574-2023)  
  **Predicted** If a modification or direct-award notice says a contract was terminated and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-04-06.  
  **Happened** 2023-06-02, 56 days later: INSTITUTIA PREFECTULUI - JUDETUL BACAU, Servicii de proiectare și execuție lucrări pentru Obiectivul de investiții “Reabilitare Palat Administrativ” Bacău. [ted:326436-2023](https://ted.europa.eu/en/notice/-/detail/326436-2023)
- **Saw** 2024-02-13: COMPANIA NATIONALA DE TRANSPORT AL ENERGIEI ELECTRICE "TRANSELECTRICA" S.A., Contract modification notice says the contract was terminated ("rezilierea"): “Statia electrica 400kV STALPU”  si  „Modernizare celule 110kV si medie tensiune  in statia electrica STALPU” (90048-2024). [source](https://ted.europa.eu/en/notice/-/detail/90048-2024)  
  **Predicted** If a modification or direct-award notice says a contract was terminated and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-02-12.  
  **Happened** 2024-06-03, 111 days later: COMPANIA NATIONALA DE TRANSPORT AL ENERGIEI ELECTRICE "TRANSELECTRICA" S.A., „Stația electrica 400kV Stâlpu” şi „Modernizare celule 110kV şi medie tensiune în stația electrica Stâlpu” - lucrări. [ted:325026-2024](https://ted.europa.eu/en/notice/-/detail/325026-2024)
- **Saw** 2024-06-07: Ayuntamiento de Tolosa - Ayuntamiento de Tolosa, Direct award justified by a terminated contract ("resuelto el contrato"): Gestión de las instalaciones deportivas municipales de Tolosa (337946-2024). [source](https://ted.europa.eu/en/notice/-/detail/337946-2024)  
  **Predicted** If a modification or direct-award notice says a contract was terminated and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-06-07.  
  **Happened** 2024-07-01, 24 days later: Ayuntamiento de Tolosa - Ayuntamiento de Tolosa, Gestión de las instalaciones deportivas municipales de Tolosa. [ted:387657-2024](https://ted.europa.eu/en/notice/-/detail/387657-2024)
- **Saw** 2024-10-29: Land Berlin – Sondervermögen Immobilien des Landes Berlin (SILB) c/o BIM Berliner Immobilienmanagement GmbH, Contract modification notice says the contract was terminated ("gekündigt"): Charlottenburger Chaussee 67,75_Gas-, Wasser- und Entwässerungsanlagen innerhalb von Gebäuden (655599-2024). [source](https://ted.europa.eu/en/notice/-/detail/655599-2024)  
  **Predicted** If a modification or direct-award notice says a contract was terminated and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-10-29.  
  **Happened** 2025-08-21, 296 days later: Land Berlin – Sondervermögen Immobilien des Landes Berlin (SILB) c/o BIM Berliner Immobilienmanagement GmbH, Charlottenburger Chaussee 67,75_ Gas-, Wasser- und Entwässerungsanlagen innerhalb von Gebäuden/Sanitärarbeiten und Abbrucharbeiten HLS. [ted:545318-2025](https://ted.europa.eu/en/notice/-/detail/545318-2025)
- **Saw** 2025-02-10: Stadt Neu-Ulm, Contract modification notice says the contract was terminated ("kündigung durch"): Ausschreibung der Gebäude- und Inventarversicherungen der Stadt Neu-Ulm (87752-2025). [source](https://ted.europa.eu/en/notice/-/detail/87752-2025)  
  **Predicted** If a modification or direct-award notice says a contract was terminated and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-02-10.  
  **Happened** 2025-08-21, 192 days later: Stadt Neu-Ulm, Ausschreibung der Gebäude- und Inventarversicherung. [ted:545236-2025](https://ted.europa.eu/en/notice/-/detail/545236-2025)

Signals with no tender (false alarms): 2023-01-03 Instytut Chemii Bioorganicznej Polskiej Akademii Nauk (2459-2023); 2023-12-15 GRAD JASTREBARSKO (758796-2023); 2025-01-09 Ministerstvo kultury (12819-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
