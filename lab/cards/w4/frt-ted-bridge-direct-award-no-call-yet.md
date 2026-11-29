# PARTIAL: A direct award bridges the time until the new tender, and no call is out yet

**Idea.** The bridge wording in a direct award when the buyer has not published anything for this object for a year.
**Rule.** If a direct-award notice bridges the time until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 9.8% to 16% (lower end must reach 10%))

| | |
|---|---|
| Signals | 603 in the file, 403 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 51 of 403 (95% interval 9.8% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 13%; n=403) |
| Baseline 2: matched organisations without the signal | 1.4% (1413 control organisations) |
| Same organisations, same length of time just before the signal | 1.5% |
| Lift over random days | 2.68 (95% interval 1.62 to 4.44) |
| Lift over matched organisations | 8.17 (95% interval 3.62 to 18.48) |
| Lead time (signal to tender) | median 81.0 days; middle half 28.0 to 177.0; 72% at least 30 days ahead (n=51) |
| Real tenders in scope | 73093; caught 131 (0.2%); missed 72962 |
| Of those in Viran's dataset | 920 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 503 | 8.8% (44) | 0.1% (93 of 73093) | 3.07 |
| balanced | 365 | 403 | 13% (51) | 0.2% (131 of 73093) | 2.68 |
| wide | 730 | 281 | 16% (45) | 0.2% (171 of 73093) | 2.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 403 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 9.8% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.68 (95% interval 1.62 to 4.44) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.17 (95% interval 3.62 to 18.48) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 81.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-28: before 14% (39 of 282), after 9.9% (12 of 121)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 603.

## Out of time
- cut 2024-11-28: before 14% (39 of 282), after 9.9% (12 of 121). Holds.

## Organisations
- 434 organisations in the signals, 434 found as buyers in the corpus (188 exact name, 0 by name inside name, 0 by key words, 246 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-08: Gemeente Tilburg, Direct award to bridge until the new tender ("overbruggingsperiode"): Facilitair beheer opvanglocaties Oekraïense vluchtelingen (141280-2023). [source](https://ted.europa.eu/en/notice/-/detail/141280-2023)  
  **Predicted** If a direct-award notice bridges the time until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-03-07.  
  **Happened** 2023-04-05, 28 days later: Gemeente Tilburg, Facilitair beheer opvanglocaties Oekraïense vluchtelingen. [ted:202781-2023](https://ted.europa.eu/en/notice/-/detail/202781-2023)
- **Saw** 2023-04-07: Poste Italiane S.p.A. – Corporate Affairs - Acquisti – Acquisti di Logistica, Direct award to bridge until the new tender ("nelle more dell’"): Servizio di Manutenzione per gli impianti MSU (Mail Sampling Unit) (205720-2023). [source](https://ted.europa.eu/en/notice/-/detail/205720-2023)  
  **Predicted** If a direct-award notice bridges the time until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-04-06.  
  **Happened** 2023-06-27, 81 days later: Poste Italiane S.p.A., Servizio di conduzione, assunzione della funzione di Terzo Responsabile, manutenzione ordinaria e straordinaria degli impianti elevatori. [ted:382842-2023](https://ted.europa.eu/en/notice/-/detail/382842-2023)
- **Saw** 2024-08-23: Kreisspitalstiftung Weißenhorn Stiftung des öffentlichen Rechts, Direct award to bridge until the new tender ("interimsvergabe"): Kreisspitalstiftung Weißenhorn - Interimistische Stiftungsverwaltung (508451-2024). [source](https://ted.europa.eu/en/notice/-/detail/508451-2024)  
  **Predicted** If a direct-award notice bridges the time until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-08-23.  
  **Happened** 2025-06-05, 286 days later: Kreisspitalstiftung Weißenhorn Stiftung des öffentlichen Rechts, Übernahme der Aufgaben der Stiftungsverwaltung der Kreisspitalstiftung Weißenhorn. [ted:362212-2025](https://ted.europa.eu/en/notice/-/detail/362212-2025)
- **Saw** 2025-07-15: CLARA SPA - Ufficio Gare, Direct award to bridge until the new tender ("nelle more della"): Servizio di trattamento della frazione di rifiuto verde e ramaglie (EER 20.02.01) proveniente dalla raccolta presso i Comuni Soci di CLARA S.p.A. dal 01/01/2025 (462067-2025). [source](https://ted.europa.eu/en/notice/-/detail/462067-2025)  
  **Predicted** If a direct-award notice bridges the time until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-07-15.  
  **Happened** 2025-07-23, 8 days later: CLARA SPA - Ufficio Gare, Servizio di trattamento e recupero presso impianti autorizzati della frazione di rifiuto ingombrante (EER 20.03.07) proveniente dal bacino di CLARA S.p.A.. [ted:481880-2025](https://ted.europa.eu/en/notice/-/detail/481880-2025)
- **Saw** 2025-09-10: Železnice Slovenskej republiky, Direct award to bridge until the new tender ("do ukončenia procesu verejného obstarávania"): Služby aplikačnej, metodickej a užívateľskej podpory, zabezpečenie legislatívnych a iných zmien SAP a systémov na platforme SAP vrátane rozhraní s no- SAP aplik (589108-2025). [source](https://ted.europa.eu/en/notice/-/detail/589108-2025)  
  **Predicted** If a direct-award notice bridges the time until a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-09-10.  
  **Happened** 2026-03-05, 176 days later: Železnice Slovenskej republiky, Služby aplikačnej, metodickej a užívateľskej podpory, zabezpečenie legislatívnych a malých zmien SAP a systémov na platforme SAP, služby vývoja, rozvoja a úpravy funkcionalít SAP a systémov na platforme SAP, vývoj nových rozhraní medzi SAP a no- SAP aplikáciami do prechodu na SAP S/4HANA a BW/4 HANA. [ted:154175-2026](https://ted.europa.eu/en/notice/-/detail/154175-2026)

Signals with no tender (false alarms): 2023-01-02 SERVICIUL DE AMBULANTA JUDETEAN PRAHOVA (404-2023); 2023-10-13 Deutsche Rentenversicherung Bund Betriebswirtschaftlicher Service (618662-2023); 2024-11-07 Azienda Sanitaria dell’Alto Adige - Ripartizione acquisti (679982-2024).
Tenders with no signal (misses): [ted:824577-2026](https://ted.europa.eu/en/notice/-/detail/824577-2026) 2026-11-27; [ted:824643-2026](https://ted.europa.eu/en/notice/-/detail/824643-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
