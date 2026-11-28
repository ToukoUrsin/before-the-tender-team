# DEAD: A public body confirms a cyber attack

**Idea.** A public body that has just been hit by a cyber attack has to rebuild, so IT and security tenders follow within a year.
**Rule.** If a public body confirms a cyber attack, expect a competition notice from that body with an IT or security CPV (30, 32, 48, 72) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Press reports and the bodies' own statements on cyber attacks (16 hand-collected incidents, 2021-2026)

**Verdict: DEAD.** these organisations publish such a tender anyway: 73% of random days are followed by one inside the window, so the best possible lift is 1.38 and the measured one is 1.17

| | |
|---|---|
| Signals | 16 in the file, 14 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 86%: 12 of 14 (95% interval 60% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 73% (organisation level; after the signal: 86%; n=14) |
| Baseline 2: matched organisations without the signal | 79% (79 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.17 (95% interval 0.79 to 1.74) |
| Lift over matched organisations | 1.09 (95% interval 0.76 to 1.56) |
| Lead time (signal to tender) | median 111.5 days; middle half 49.5 to 168.8; 83% at least 30 days ahead (n=12) |
| Real tenders in scope | 589; caught 95 (16%); missed 494 |
| Of those in Viran's dataset | 3 in scope, 2 caught |

## What to tune: how long we wait for the IT tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 210 | 16 | 69% (11) | 11% (67 of 589) | 1.01 |
| balanced | 365 | 14 | 86% (12) | 16% (95 of 589) | 1.17 |
| wide | 730 | 12 | 100% (12) | 29% (172 of 589) | 1.20 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 14 scoreable signals (need 30)
- FAIL **hit rate**: 86%, 95% interval 60% to 96% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.17 (95% interval 0.79 to 1.74) over a baseline of 73%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.76 to 1.56) over a baseline of 79%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 111.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-27: before 90% (9 of 10), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-27: before 90% (9 of 10), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (15 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-06: Landkreis Anhalt-Bitterfeld, Cyber attack confirmed: Landkreis Anhalt-Bitterfeld. [source](https://kommunalwiki.boell.de/index.php/Cyberangriff_auf_Landkreis_Anhalt-Bitterfeld_2021)  
  **Predicted** If a public body confirms a cyber attack, expect a competition notice from that body with an IT or security CPV (30, 32, 48, 72) within 365 days. Window closes 2022-07-06.  
  **Happened** 2021-10-04, 90 days later: Landkreis Anhalt-Bitterfeld, Freiberufliche- und Planungsleistungen für den Digitalpakt im Landkreis Anhalt-Bitterfeld. [ted:499920-2021](https://ted.europa.eu/en/notice/-/detail/499920-2021)
- **Saw** 2023-03-05: Hospital Clínic de Barcelona, Cyber attack confirmed: Hospital Clínic Barcelona. [source](https://www.redseguridad.com/actualidad/clinic-barcelona-sufre-ciberataque-que-impide-atender-urgencias_20230306.html)  
  **Predicted** If a public body confirms a cyber attack, expect a competition notice from that body with an IT or security CPV (30, 32, 48, 72) within 365 days. Window closes 2024-03-04.  
  **Happened** 2023-08-11, 159 days later: Hospital Clínic de Barcelona, Anuncio del Hospital Clinic de Barcelona sobre Licitación de contrato de Suministro de Equipamiento Informático con destino al Hospital Clínic de Barcelona (HCB). [ted:491002-2023](https://ted.europa.eu/en/notice/-/detail/491002-2023)
- **Saw** 2024-01-20: Kalix kommun, Cyber attack confirmed: Kalix kommun (Tietoevry). [source](https://www.helpnetsecurity.com/2024/01/22/tietoevry-ransomware/)  
  **Predicted** If a public body confirms a cyber attack, expect a competition notice from that body with an IT or security CPV (30, 32, 48, 72) within 365 days. Window closes 2025-01-19.  
  **Happened** 2024-02-19, 30 days later: Kalix kommun, E-handels- och fakturahanteringssystem 2024. [ted:102605-2024](https://ted.europa.eu/en/notice/-/detail/102605-2024)
- **Saw** 2024-01-27: Bezirkskliniken Mittelfranken, Cyber attack confirmed: Bezirkskliniken Mittelfranken. [source](https://borncity.com/blog/2024/01/30/cyberangriff-auf-bezirkskliniken-mittelfranken-daten-abgezogen-it-seit-27-1-2024-offline/)  
  **Predicted** If a public body confirms a cyber attack, expect a competition notice from that body with an IT or security CPV (30, 32, 48, 72) within 365 days. Window closes 2025-01-26.  
  **Happened** 2024-08-12, 198 days later: Bezirkskliniken Mittelfranken, Vergabe Patientenportal ohne digitales Entlass- und Überleitungsmanagement. [ted:484788-2024](https://ted.europa.eu/en/notice/-/detail/484788-2024)
- **Saw** 2024-11-14: Département de la Réunion, Cyber attack confirmed: Département de La Réunion. [source](https://www.memento.fr/article_14-11-2024-le-departement-de-la-reunion-touche-par-une-cyberattaque-des-mesures-prises-pour-limiter-les-impacts)  
  **Predicted** If a public body confirms a cyber attack, expect a competition notice from that body with an IT or security CPV (30, 32, 48, 72) within 365 days. Window closes 2025-11-14.  
  **Happened** 2024-12-12, 28 days later: Département de la Réunion, Accord-cadre relatif à l'analyse et l'accompagnement à la réalisation des projets dans le cadre des Budget d'Initiatives Citoyennes (BIC). [ted:762181-2024](https://ted.europa.eu/en/notice/-/detail/762181-2024)

Signals with no tender (false alarms): 2022-11-06 Département de Seine-et-Marne; 2025-01-05 Úrad geodézie, kartografie a katastra Slovenskej republiky.
Tenders with no signal (misses): [ted:810003-2026](https://ted.europa.eu/en/notice/-/detail/810003-2026) 2026-11-20; [ted:810212-2026](https://ted.europa.eu/en/notice/-/detail/810212-2026) 2026-11-20; [ted:802279-2026](https://ted.europa.eu/en/notice/-/detail/802279-2026) 2026-11-18.

## Earlier claim
- {"where": "signals_summary.csv row cyber-shocks; cyber-shocks.md; AUDIT.md section 2", "n_signals": 16, "hit_rate": 0.69, "median_lead_days": 106, "baseline": null, "verdict": "PARTIAL", "text": "competitive IT tender within 12 months: 11 of 16 (CSV); write-up: 12 of 16 later named the attack in a TED notice; audit rerun: 13 of 16 after and 14 of 16 in the 12 months BEFORE the attack"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
