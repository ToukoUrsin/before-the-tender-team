# DEAD: EU: design contest for a named building not yet seen in any works call, then the works call

**Idea.** A design contest names a building that no works call of the buyer has named before.
**Rule.** If a buyer publishes a design contest naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.54, interval 0.42 to 0.69, a lift of 1.5 is ruled out; almost never followed by a tender: 3.8% of 2922, interval tops out at 4.6%

| | |
|---|---|
| Signals | 4060 in the file, 2922 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.8%: 112 of 2922 (95% interval 3.2% to 4.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 3.8%; n=2452) |
| Baseline 2: matched organisations without the signal | 0.4% (3363 control organisations) |
| Same organisations, same length of time just before the signal | 1.5% |
| Lift over random days | 0.54 (95% interval 0.42 to 0.69) |
| Lift over matched organisations | 8.33 (95% interval 4.75 to 14.62) |
| Lead time (signal to tender) | median 560.5 days; middle half 358.0 to 656.5; 98% at least 30 days ahead (n=112) |
| Real tenders in scope | 83342; caught 387 (0.5%); missed 82955 |
| Of those in Viran's dataset | 220 in scope, 3 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3532 | 1.3% (46) | 0.1% (120 of 83342) | 0.30 |
| balanced | 730 | 2922 | 3.8% (112) | 0.5% (387 of 83342) | 0.54 |
| wide | 1095 | 2209 | 9.2% (203) | 1.1% (881 of 83342) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2922 scoreable signals (need 30)
- FAIL **hit rate**: 3.8%, 95% interval 3.2% to 4.6% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.54 (95% interval 0.42 to 0.69) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.33 (95% interval 4.75 to 14.62) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 560.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-13: before 2.4% (49 of 2046), after 7.2% (63 of 876)

## Leakage
- Signals with any linked tender: 510. Tender on or before the signal (and none after): 0. Same procedure as the signal: 15. Share not ahead: 2.7%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4060.

## Out of time
- cut 2023-09-13: before 2.4% (49 of 2046), after 7.2% (63 of 876). Holds.

## Organisations
- 3007 organisations in the signals, 3007 found as buyers in the corpus (3007 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-20: SUA Nardò - Comune di Nardò, CONCORSO DI PROGETTAZIONE IN DUE GRADI - “Costruzione di un nuovo palazzetto dello sport della capienza di 2.000 spettatori” da realizzare nel Comune di Nardò (LE). [source](https://ted.europa.eu/en/notice/-/detail/37894-2023)  
  **Predicted** If a buyer publishes a design contest naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2025-01-19.  
  **Happened** 2024-11-05, 655 days later: Comune di Nardò, COSTRUZIONE DI UN NUOVO PALAZZETTO DELLO SPORT DELLA CAPIENZA DI 2000 SPETTATORI DA REALIZZARE NEL COMUNE DI NARDO&#8217; (LE). CUP: H75B22000500006<br /><br /> <br />. [ted:671928-2024](https://ted.europa.eu/en/notice/-/detail/671928-2024)
- **Saw** 2023-05-02: Dortmunder Stadtentwicklungsgesellschaft mbH & Co.KG (DSG KG), Realisierungswettbewerb westl. Wellinghofer Str.. [source](https://ted.europa.eu/en/notice/-/detail/261197-2023)  
  **Predicted** If a buyer publishes a design contest naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2025-05-01.  
  **Happened** 2024-04-18, 352 days later: Dortmunder Stadtentwicklungsgesellschaft mbH & Co. KG, Wohnungsbau Stettiner Straße, Erdarbeiten. [ted:229125-2024](https://ted.europa.eu/en/notice/-/detail/229125-2024)
- **Saw** 2023-09-04: Turun kaupunki, Historian ja tulevaisuuden museon kansainvälinen arkkitehtuurikilpailu. [source](https://ted.europa.eu/en/notice/-/detail/531696-2023)  
  **Predicted** If a buyer publishes a design contest naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2025-09-03.  
  **Happened** 2024-01-11, 129 days later: Turun kaupunki, Wäinö Aaltosen museo peruskorjaus ja laajennus, pää-/rakennusurakka. [ted:17632-2024](https://ted.europa.eu/en/notice/-/detail/17632-2024)
- **Saw** 2024-02-14: Département des Hautes Pyrénées, Marché de maîtrise d'oeuvre - extension du collège de Loures-Barousse. [source](https://ted.europa.eu/en/notice/-/detail/94352-2024)  
  **Predicted** If a buyer publishes a design contest naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2026-02-13.  
  **Happened** 2026-01-16, 702 days later: Département des Hautes Pyrénées, LOCATION DE MATÉRIEL DE TRAVAUX PUBLICS ET DE MOYENS DE TRANSPORT. [ted:32638-2026](https://ted.europa.eu/en/notice/-/detail/32638-2026)
- **Saw** 2024-10-30: Morbihan Habitat (56), Concours de Maîtrise d'œuvre pour les études et travaux de construction d’un pôle multifonction à LARMOR BADEN (56). [source](https://ted.europa.eu/en/notice/-/detail/661934-2024)  
  **Predicted** If a buyer publishes a design contest naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2026-10-30.  
  **Happened** 2026-04-30, 547 days later: Morbihan Habitat (56), 26S0066 - Construction d'un EHPAD de 84 places à LARMOR PLAGE - Site de Kerhoas. [ted:296642-2026](https://ted.europa.eu/en/notice/-/detail/296642-2026)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-04-22 habitat hauts de france - eSH; 2023-06-26 ADMINISTRATIA NATIONALA  APELE ROMANE.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
