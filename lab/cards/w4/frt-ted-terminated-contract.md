# DEAD: A modification notice says the contract was terminated early

**Idea.** When a buyer publishes that it terminated, rescinded or withdrew from a running contract, the rest of the work must be bought again.
**Rule.** If a contract modification notice says the contract was terminated early, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.77, interval 0.62 to 0.96, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 653 in the file, 480 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 110 of 480 (95% interval 19% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 23%; n=480) |
| Baseline 2: matched organisations without the signal | 2.6% (1476 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 0.77 (95% interval 0.62 to 0.96) |
| Lift over matched organisations | 8.57 (95% interval 4.88 to 15.04) |
| Lead time (signal to tender) | median 100.5 days; middle half 35.2 to 212.2; 79% at least 30 days ahead (n=110) |
| Real tenders in scope | 101494; caught 803 (0.8%); missed 100691 |
| Of those in Viran's dataset | 478 in scope, 5 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 568 | 15% (86) | 0.4% (449 of 101494) | 0.88 |
| balanced | 365 | 480 | 23% (110) | 0.8% (803 of 101494) | 0.77 |
| wide | 730 | 317 | 32% (100) | 1.2% (1271 of 101494) | 0.64 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 480 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 19% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.77 (95% interval 0.62 to 0.96) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.57 (95% interval 4.88 to 15.04) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 100.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-10: before 24% (81 of 336), after 20% (29 of 144)

## Leakage
- Signals with any linked tender: 180. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0.6%.
- Hits inside 7 days: 8 (7.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 653.

## Out of time
- cut 2025-01-10: before 24% (81 of 336), after 20% (29 of 144). Does not hold.

## Organisations
- 412 organisations in the signals, 412 found as buyers in the corpus (171 exact name, 0 by name inside name, 0 by key words, 241 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-30: DB Netz AG (Bukr 16), Contract modification notice says the contract was terminated ("teilkündigung"): GMT 2022 Paket 5 (57946-2023). [source](https://ted.europa.eu/en/notice/-/detail/57946-2023)  
  **Predicted** If a contract modification notice says the contract was terminated early, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-01-30.  
  **Happened** 2023-02-10, 11 days later: DB Netz AG (Bukr 16), GE Löhne Westf Pbf - Herford und GRi, WE 3 Weichen Bf Herford  Paket 301657. [ted:83325-2023](https://ted.europa.eu/en/notice/-/detail/83325-2023)
- **Saw** 2023-04-11: Česká republika, Státní pozemkový úřad, Krajský pozemkový úřad pro Liberecký kraj, Contract modification notice says the contract was terminated ("odstoupení od smlouvy"): Zpracování návrhu 2 komplexních pozemkových úprav v k.ú. Kamenice u Zákup a Velenice u Zákup (217856-2023). [source](https://ted.europa.eu/en/notice/-/detail/217856-2023)  
  **Predicted** If a contract modification notice says the contract was terminated early, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-04-10.  
  **Happened** 2023-05-16, 35 days later: Česká republika - Státní pozemkový úřad, Krajský pozemkový úřad, KoPÚ Údlice, KoPÚ Přečaply. [ted:289219-2023](https://ted.europa.eu/en/notice/-/detail/289219-2023)
- **Saw** 2023-12-27: Universitätsklinikum Heidelberg (UKHD), Contract modification notice says the contract was terminated ("kündigung des"): Betriebsunterstützung SAP HCM (791019-2023). [source](https://ted.europa.eu/en/notice/-/detail/791019-2023)  
  **Predicted** If a contract modification notice says the contract was terminated early, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-12-26.  
  **Happened** 2024-09-25, 273 days later: Universitätsklinikum Heidelberg, Betriebsunterstützung SAP. [ted:576687-2024](https://ted.europa.eu/en/notice/-/detail/576687-2024)
- **Saw** 2024-08-08: Státní pozemkový úřad, Contract modification notice says the contract was terminated ("dohoda o ukončení"): KoPÚ Čeladná (477656-2024). [source](https://ted.europa.eu/en/notice/-/detail/477656-2024)  
  **Predicted** If a contract modification notice says the contract was terminated early, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-08-08.  
  **Happened** 2024-11-12, 96 days later: Státní pozemkový úřad, Komplexní pozemkové úpravy v k. ú. Čeladná – dokončení. [ted:688319-2024](https://ted.europa.eu/en/notice/-/detail/688319-2024)
- **Saw** 2025-10-03: Land Berlin – Sondervermögen Immobilien des Landes Berlin (SILB) c/o BIM Berliner Immobilienmanagement GmbH, Contract modification notice says the contract was terminated ("gekündigt"): Nikolaus-Groß-Weg 2_Tischlerarbeiten_Einbau Innenraumtüren, Stahltüren, Brandschutztüren (649752-2025). [source](https://ted.europa.eu/en/notice/-/detail/649752-2025)  
  **Predicted** If a contract modification notice says the contract was terminated early, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-10-03.  
  **Happened** 2026-04-16, 195 days later: Land Berlin – Sondervermögen Immobilien des Landes Berlin (SILB) c/o BIM Berliner Immobilienmanagement GmbH, Estricharbeiten_Gussasphalt und Terrazzo. [ted:259381-2026](https://ted.europa.eu/en/notice/-/detail/259381-2026)

Signals with no tender (false alarms): 2023-01-03 Instytut Chemii Bioorganicznej Polskiej Akademii Nauk (2459-2023); 2023-11-24 Bundesrepublik Deutschland und Freistaat Bayern, letztlich vertreten durch die WIGES Wasserbauliche Infrastrukturgesellschaft mbH (715514-2023); 2024-12-23 Landratsamt Rosenheim (789975-2024).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
