# PARTIAL: Germany: a call for temporary premises for a named school or public building, then the main works call

**Idea.** A buyer that tenders temporary premises (modular units, pavilions, containers) for a named building is about to renovate, demolish, extend or replace that building: the main works or design call follows.
**Rule.** If a buyer in Germany publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** oeffentlichevergabe.de (national notice service), every call from 2022-04-09 whose title has an interim-premises word (Interim, Containeranlage, Schulcontainer, Mietcontainer, Ausweichquartier, Provisorium, temporär ...) and a named building; calls for dismantling the containers, site offices or cleaning are left out

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.54 (95% interval 1.09 to 2.16) over a baseline of 15%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 356 in the file, 296 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 68 of 296 (95% interval 19% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 23%; n=296) |
| Baseline 2: matched organisations without the signal | 0% (638 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.54 (95% interval 1.09 to 2.16) |
| Lift over matched organisations | 137.00 (95% interval 8.52 to 2202.36) |
| Lead time (signal to tender) | median 102.0 days; middle half 14.8 to 194.5; 68% at least 30 days ahead (n=68) |
| Real tenders in scope | 31555; caught 436 (1.4%); missed 31119 |
| Of those in Viran's dataset | 21 in scope, 4 caught |

## What to tune: how long we wait for the main works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 334 | 16% (52) | 0.8% (240 of 31555) | 1.42 |
| balanced | 365 | 296 | 23% (68) | 1.4% (436 of 31555) | 1.54 |
| wide | 730 | 219 | 29% (63) | 2.2% (682 of 31555) | 0.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 296 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 19% to 28% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.54 (95% interval 1.09 to 2.16) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 137.00 (95% interval 8.52 to 2202.36) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 102.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-26: before 23% (48 of 207), after 22% (20 of 89)

## Leakage
- Signals with any linked tender: 100. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-26: before 23% (48 of 207), after 22% (20 of 89). Holds.

## Organisations
- 245 organisations in the signals, 245 found as buyers in the corpus (238 exact name, 7 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-17: Stadt Ratingen, Der Bürgermeister, Rechtsamt, Zentrale Vergabestelle, Weizsäcker gymnasium: Carl Friedrich von Weizsäcker-Gymnasium; Elektroinstallation KG 440+450, Sanierung Bestand und Interimsmassnahmen. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19141654)  
  **Predicted** If a buyer in Germany publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2023-12-17.  
  **Happened** 2022-12-21, 4 days later: Stadt Ratingen, Der Bürgermeister, Rechtsamt, Zentrale Vergabestelle, Carl Friedrich von Weizsäcker-Gymnasium; Elektroinstallation KG 440+450, Sanierung Bestand und Interimsmassnahmen. [ted:710188-2022](https://ted.europa.eu/en/notice/-/detail/710188-2022)
- **Saw** 2023-03-27: Stadt Kyritz, Kunterbunt kita: Containeranlage als Interimslösung für die Bauzeit des Neu- und Umbaus der Kita Kunterbunt in Kyritz. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19740122)  
  **Predicted** If a buyer in Germany publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2024-03-26.  
  **Happened** 2023-12-01, 249 days later: Stadt Kyritz, Projektsteuerung Neubau Kita Kunterbunt Projektstufen 3-5 (Stadt Kyritz). [ted:728267-2023](https://ted.europa.eu/en/notice/-/detail/728267-2023)
- **Saw** 2023-06-04: Landkreis Schaumburg - Vergabestelle, Obernkirchen grundschule: Grundschule Obernkirchen - Mietcontainer. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20118722)  
  **Predicted** If a buyer in Germany publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2024-06-03.  
  **Happened** 2023-12-15, 194 days later: Landkreis Schaumburg - Vergabestelle, Erweiterung Grundschule Obernkirchen - Generalplanerleistungen. [ted:762897-2023](https://ted.europa.eu/en/notice/-/detail/762897-2023)
- **Saw** 2025-04-23: Landkreis Fürth, Cadolzburg schule: Dillenberg-Schule Cadolzburg - Errichtung Raummodulanlage; Möblierung. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=23762044)  
  **Predicted** If a buyer in Germany publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-04-23.  
  **Happened** 2025-08-01, 100 days later: Landkreis Fürth, Neubau Gymnasium Cadolzburg in Egersdorf - Leistungen der technischen Gebäudeausrüstung ELT + FT (Anlagengruppe 4-6) gem. §§ 53 ff. HOAI - Leistungsphase 1 - 9. [ted:505676-2025](https://ted.europa.eu/en/notice/-/detail/505676-2025)
- **Saw** 2025-05-19: Stadt Grevenbroich, Heyerweg gesamtschule: GV ST 25030 Interim Heizung / Wärmepumpen - Erweiterung und Umbau 3. Gesamtschule Heyerweg 12, 41515 Grevenbroich. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=23866336)  
  **Predicted** If a buyer in Germany publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-05-19.  
  **Happened** 2025-06-02, 14 days later: Stadt Grevenbroich, GV ST 25035 Hoch- und Tiefbaubarbeiten im Zuge der Erweiterung und Umbau 3. Gesamtschule Heyerweg 12, 41515 Grevenbroich.. [ted:350748-2025](https://ted.europa.eu/en/notice/-/detail/350748-2025)

Signals with no tender (false alarms): 2022-04-10 Stadt Ludwigshafen, Bereich Gebäudemanagement; 2023-05-09 Stadt Emsdetten; 2024-07-01 Rhein-Sieg-Kreis.
Tenders with no signal (misses): [ted:824659-2026](https://ted.europa.eu/en/notice/-/detail/824659-2026) 2026-11-27; [ted:824738-2026](https://ted.europa.eu/en/notice/-/detail/824738-2026) 2026-11-27; [ted:825782-2026](https://ted.europa.eu/en/notice/-/detail/825782-2026) 2026-11-27.

## Earlier claim
- {"where": "wave 4, replication of w4sa-fi-temp-premises-then-works outside Finland", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4sa-de-national-notices-works-only.jsonl (443932 tenders). Thresholds: lab/bench.py, top of file.
