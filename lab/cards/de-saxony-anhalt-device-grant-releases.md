# PARTIAL: Germany (Sachsen-Anhalt): ministry press releases on grant hand-overs that name a device

**Idea.** When a state ministry hands a hospital a grant notice for a named large device, the hospital tenders that device.
**Rule.** If a ministry release names a device funded at a hospital, expect a TED contract notice from that hospital naming the device within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Press releases of the Sachsen-Anhalt health ministry and science ministry

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (5 scoreable signals (need 30)); fails: hit rate (80%, 95% interval 38% to 96% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 3.00 (95% interval 0.70 to 12.93) over a baseline of 20%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 6.43 (95% interval 0.68 to 60.97) over a baseline of 4.0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-07-25: before 75% (3 of 4), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 15 in the file, 5 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 80%: 4 of 5 (95% interval 38% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 80%; n=5) |
| Baseline 2: matched organisations without the signal | 4.0% (21 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 3.00 (95% interval 0.70 to 12.93) |
| Lift over matched organisations | 6.43 (95% interval 0.68 to 60.97) |
| Lead time (signal to tender) | median 518.5 days; middle half 503.0 to 554.5; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 371; caught 21 (5.7%); missed 350 |
| Of those in Viran's dataset | 4 in scope, 4 caught |

## What to tune: which named items count: only large devices, or also small items
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["large device"] | 5 | 80% (4) | 5.7% (21 of 371) | 3.00 |
| balanced | ["large device"] | 5 | 80% (4) | 5.7% (21 of 371) | 3.00 |
| wide | ["large device", "small item"] | 10 | 40% (4) | 5.7% (21 of 371) | 3.00 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 5 scoreable signals (need 30)
- FAIL **hit rate**: 80%, 95% interval 38% to 96% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 3.00 (95% interval 0.70 to 12.93) over a baseline of 20%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 6.43 (95% interval 0.68 to 60.97) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 518.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-25: before 75% (3 of 4), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-25: before 75% (3 of 4), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 5 organisations in the signals, 5 found as buyers in the corpus (3 exact name, 2 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-21: Städtisches Klinikum Dessau, two CT scanners | health ministry, Corona fund. [source](https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_21_06_2023_Pressemitteilung_6-millionen-euro-fuer-neue-grossgeraete-am-staedtischen-klinikum-dessau.pdf)  
  **Predicted** If a ministry release names a device funded at a hospital, expect a TED contract notice from that hospital naming the device within 730 days. Window closes 2025-06-20.  
  **Happened** 2024-11-05, 503 days later: Städtisches Klinikum Dessau, Modernisierung der CT-Ausstattung (2 Geräte) der Klinik für Diagnostische und Interventionelle Radiologie und Neuroradiologie des SKDs. [ted:671862-2024](https://ted.europa.eu/en/notice/-/detail/671862-2024)
- **Saw** 2023-06-21: Städtisches Klinikum Dessau, MRI scanner (Kernspin) | health ministry, Corona fund. [source](https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_21_06_2023_Pressemitteilung_6-millionen-euro-fuer-neue-grossgeraete-am-staedtischen-klinikum-dessau.pdf)  
  **Predicted** If a ministry release names a device funded at a hospital, expect a TED contract notice from that hospital naming the device within 730 days. Window closes 2025-06-20.  
  **Happened** 2024-11-05, 503 days later: Städtisches Klinikum Dessau, Modernisierung der MRT-Ausstattung der Klinik für Diagnostische und Interventionelle Radiologie und Neuroradiologie des SKDs. [ted:673547-2024](https://ted.europa.eu/en/notice/-/detail/673547-2024)
- **Saw** 2023-07-25: Krankenhaus Seehausen, operating tables | health ministry, Corona fund. [source](https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_25_07_2023_Pressemitteilung_627-330-euro-fuer-neue-medizintechnik-im-krankenhaus-seehausen.pdf)  
  **Predicted** If a ministry release names a device funded at a hospital, expect a TED contract notice from that hospital naming the device within 730 days. Window closes 2025-07-24.  
  **Happened** 2025-01-09, 534 days later: Krankenhaus Seehausen gGmbH, Krankenhaus Seehausen gGmbH, Lieferung,Montage,Inbetriebnahme von OP-Tischsystemen. [ted:11766-2025](https://ted.europa.eu/en/notice/-/detail/11766-2025)
- **Saw** 2024-04-09: Städtisches Klinikum Dessau, operating tables | health ministry, Corona fund. [source](https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_09_04_2024_Pressemitteilung_13-millionen-euro-corona-mittel-fuer-klinikum-in-dessau-rosslau.pdf)  
  **Predicted** If a ministry release names a device funded at a hospital, expect a TED contract notice from that hospital naming the device within 730 days. Window closes 2026-04-09.  
  **Happened** 2025-12-16, 616 days later: Städtisches Klinikum Dessau, Ersatz OP-Tische im Zentral-OP. [ted:836647-2025](https://ted.europa.eu/en/notice/-/detail/836647-2025)

Signals with no tender (false alarms): 2023-07-25 Krankenhaus Seehausen.
Tenders with no signal (misses): [ted:822035-2026](https://ted.europa.eu/en/notice/-/detail/822035-2026) 2026-11-26; [ted:822680-2026](https://ted.europa.eu/en/notice/-/detail/822680-2026) 2026-11-26; [ted:823297-2026](https://ted.europa.eu/en/notice/-/detail/823297-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/germany-hospital-plans.md; signals_summary.csv row germany-hospital-plans", "n_signals": 15, "hit_rate": 0.6, "median_lead_days": 503, "baseline": 0.11, "verdict": "PARTIAL", "text": "9 of 15 named items tendered after the release within 24 months; large devices 9 of 10 (1 before the release), small items 0 of 5; median lead 503 days (university grants 70, Corona fund 534); hand-count placebo about 4 of 38 device categories not named"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
