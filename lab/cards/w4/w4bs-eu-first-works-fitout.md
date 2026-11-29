# PROVEN: EU: first works call for a named building, then the fit-out supply call

**Idea.** Furniture, kitchens, AV and IT, lab and medical equipment for the building are bought when the works near their end.
**Rule.** If a buyer publishes the first works call naming a building, expect a supply call for furniture or equipment (CPV 39, 33, 38, 30, 32, 37) from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3381 in the file, 1692 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 214 of 1692 (95% interval 11% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.0% (organisation level; after the signal: 13%; n=1372) |
| Baseline 2: matched organisations without the signal | 1.2% (3081 control organisations) |
| Same organisations, same length of time just before the signal | 5.5% |
| Lift over random days | 2.19 (95% interval 1.71 to 2.81) |
| Lift over matched organisations | 10.26 (95% interval 6.58 to 16.00) |
| Lead time (signal to tender) | median 281.0 days; middle half 120.0 to 475.0; 94% at least 30 days ahead (n=214) |
| Real tenders in scope | 48808; caught 964 (2.0%); missed 47844 |
| Of those in Viran's dataset | 591 in scope, 19 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2519 | 7.3% (185) | 1.2% (595 of 48808) | 1.92 |
| balanced | 730 | 1692 | 13% (214) | 2.0% (964 of 48808) | 2.19 |
| wide | 1095 | 1048 | 14% (147) | 2.5% (1194 of 48808) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1692 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.19 (95% interval 1.71 to 2.81) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.26 (95% interval 6.58 to 16.00) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 281.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-14: before 12% (142 of 1184), after 14% (72 of 508)

## Leakage
- Signals with any linked tender: 409. Tender on or before the signal (and none after): 0. Same procedure as the signal: 44. Share not ahead: 7.6%.
- Hits inside 7 days: 2 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3381.

## Out of time
- cut 2024-02-14: before 12% (142 of 1184), after 14% (72 of 508). Holds.

## Organisations
- 1913 organisations in the signals, 1913 found as buyers in the corpus (1913 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-27: Centre hospitalier de Pau, marché d'entretien et travaux d'aménagement des bâtiments et voirie et réseaux divers pour les Etablissements du GHT Béarn et Soule. [source](https://ted.europa.eu/en/notice/-/detail/432408-2021)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a supply call for furniture or equipment (CPV 39, 33, 38, 30, 32, 37) from the same buyer naming the same building within 730 days. Window closes 2023-08-27.  
  **Happened** 2023-06-06, 648 days later: centre Hospitalier de Pau, location de supports thérapeutiques pour les établissements du Ght Béarn et Soule. [ted:336622-2023](https://ted.europa.eu/en/notice/-/detail/336622-2023)
- **Saw** 2023-08-25: Tallinna Linnavaraamet, Punane tn 48B sotsiaalmajutusüksuse
ehitus. [source](https://ted.europa.eu/en/notice/-/detail/516860-2023)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a supply call for furniture or equipment (CPV 39, 33, 38, 30, 32, 37) from the same buyer naming the same building within 730 days. Window closes 2025-08-24.  
  **Happened** 2024-12-12, 475 days later: Tallinna Linnavaraamet, Lasnamäe sotsiaalmajutusüksuse Punane tn 48b sisustus. [ted:759236-2024](https://ted.europa.eu/en/notice/-/detail/759236-2024)
- **Saw** 2024-03-26: AB "Lietuvos geležinkeliai", Geležinkelio riedmenų nuoma statybos projektams su operatoriais. [source](https://ted.europa.eu/en/notice/-/detail/181436-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a supply call for furniture or equipment (CPV 39, 33, 38, 30, 32, 37) from the same buyer naming the same building within 730 days. Window closes 2026-03-26.  
  **Happened** 2024-05-15, 50 days later: AB "Lietuvos geležinkeliai", 27418 Riedmenų elektros dalys. [ted:285148-2024](https://ted.europa.eu/en/notice/-/detail/285148-2024)
- **Saw** 2024-06-12: société d'équipement de la Touraine, Travaux de curage, de désamiantage, de déplombage, de réemploi des matériaux et de démolition des aménagements intérieurs et extérieurs de l'ancienne clinique Saint-Gatien située à Tours (37).. [source](https://ted.europa.eu/en/notice/-/detail/346790-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a supply call for furniture or equipment (CPV 39, 33, 38, 30, 32, 37) from the same buyer naming the same building within 730 days. Window closes 2026-06-12.  
  **Happened** 2024-10-09, 119 days later: Société d'Equipement de la Touraine, Travaux d'individualisation des bâtiments d'origine de l'ancienne clinique Saint-Gatien située à Tours (37) afin d'accueillir des commerces, des bureaux et des équipements publics.. [ted:609113-2024](https://ted.europa.eu/en/notice/-/detail/609113-2024)
- **Saw** 2024-11-12: Eötvös Loránd Tudományegyetem, ELTE Savaria Campus D ép. energetikai felújítása. [source](https://ted.europa.eu/en/notice/-/detail/688623-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a supply call for furniture or equipment (CPV 39, 33, 38, 30, 32, 37) from the same buyer naming the same building within 730 days. Window closes 2026-11-12.  
  **Happened** 2025-08-19, 280 days later: Eötvös Loránd Tudományegyetem, WIFI rendszer beszerzése. [ted:539237-2025](https://ted.europa.eu/en/notice/-/detail/539237-2025)

Signals with no tender (false alarms): 2021-06-25 Agentur für die Verfahren und die Aufsicht im Bereich öffentliche Bau- Dienstleistungs- und Lieferaufträge; 2024-10-11 Stiftung Preußische Schlösser und Gärten Berlin-Brandenburg; 2022-06-20 Stromnetz Hamburg GmbH.
Tenders with no signal (misses): [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824710-2026](https://ted.europa.eu/en/notice/-/detail/824710-2026) 2026-11-27; [ted:824758-2026](https://ted.europa.eu/en/notice/-/detail/824758-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
