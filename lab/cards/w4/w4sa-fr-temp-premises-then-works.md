# PARTIAL: France: a call for temporary premises for a named school or public building, then the main works call

**Idea.** A buyer that tenders temporary premises (modular units, pavilions, containers) for a named building is about to renovate, demolish, extend or replace that building: the main works or design call follows.
**Rule.** If a buyer in France publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP (national notices), every call from 2023-06-01 whose title has a temporary-premises word and a named building

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 6.2% to 19% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.65 (95% interval 0.64 to 4.22) over a baseline of 6.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 115 in the file, 90 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 10 of 90 (95% interval 6.2% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.5% (organisation level; after the signal: 11%; n=90) |
| Baseline 2: matched organisations without the signal | 0% (236 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.65 (95% interval 0.64 to 4.22) |
| Lift over matched organisations | 21.00 (95% interval 1.25 to 353.08) |
| Lead time (signal to tender) | median 93.5 days; middle half 56.5 to 106.2; 80% at least 30 days ahead (n=10) |
| Real tenders in scope | 3275; caught 22 (0.7%); missed 3253 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the main works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 101 | 8.9% (9) | 0.5% (15 of 3275) | 2.64 |
| balanced | 365 | 90 | 11% (10) | 0.7% (22 of 3275) | 1.65 |
| wide | 730 | 60 | 8.3% (5) | 0.8% (26 of 3275) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 90 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 6.2% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.65 (95% interval 0.64 to 4.22) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 21.00 (95% interval 1.25 to 353.08) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-22: before 9.5% (6 of 63), after 15% (4 of 27)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-22: before 9.5% (6 of 63), after 15% (4 of 27). Holds.

## Organisations
- 101 organisations in the signals, 101 found as buyers in the corpus (99 exact name, 2 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-19: Ville de Rennes, Albert groupe scolaire: Fourniture, pose et location d'un bâtiment modulaire destiné à la restauration - Groupe scolaire Albert de Mun. [source](https://www.boamp.fr/pages/avis/?q=idweb:%2224-130805%22)  
  **Predicted** If a buyer in France publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2025-11-19.  
  **Happened** 2025-03-03, 104 days later: Ville de Rennes, Déconstruction, désamiantage et déplombage d'un bâtiment existant pour le groupe scolaire Albert de Mun. [boamp:25-24178](https://www.boamp.fr/pages/avis/?q=idweb:%2225-24178%22)
- **Saw** 2024-12-20: Ville de Saint Denis en Val, Champdoux groupe scolaire: Travaux d'installation de structures modulaires provisoires dans le cadre de la réhabilitation du groupe scolaire Champdoux. [source](https://www.boamp.fr/pages/avis/?q=idweb:%2224-144103%22)  
  **Predicted** If a buyer in France publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2025-12-20.  
  **Happened** 2025-02-13, 55 days later: Ville de Saint Denis en Val, Réhabilitation du groupe scolaire Champdoux. [boamp:25-17441](https://www.boamp.fr/pages/avis/?q=idweb:%2225-17441%22)
- **Saw** 2025-01-07: Ville de Craponne, Centre groupe scolaire: Location et installation de bâtiments modulaires pour le restaurant scolaire provisoire du Groupe Scolaire du Centre. [source](https://www.boamp.fr/pages/avis/?q=idweb:%2225-1651%22)  
  **Predicted** If a buyer in France publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-01-07.  
  **Happened** 2025-04-08, 91 days later: Ville de Craponne, Restructuration et extension du Groupe Scolaire du Centre et de son restaurant - Lot démolition et réemploi du restaurant scolaire. [boamp:25-39815](https://www.boamp.fr/pages/avis/?q=idweb:%2225-39815%22)
- **Saw** 2025-02-14: Mairie De Leyme, Leyme école maternelle: Fourniture, installation, mise en service et location d'un complexe modulaires pour l'école maternelle de Leyme 46120. [source](https://www.boamp.fr/pages/avis/?q=idweb:%2225-17894%22)  
  **Predicted** If a buyer in France publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-02-14.  
  **Happened** 2025-06-23, 129 days later: Mairie De Leyme, Rénovation de l'école maternelle de Leyme. [boamp:25-70419](https://www.boamp.fr/pages/avis/?q=idweb:%2225-70419%22)
- **Saw** 2025-07-11: Spl Arac Occitanie, Jean Vigo lycée: Restructuration et la rénovation énergétique du Lycée Jean Vigo à Millau (12) - Aménagements de locaux provisoires dans l'existant et de bâtiments modulaires pr. [source](https://www.boamp.fr/pages/avis/?q=idweb:%2225-79865%22)  
  **Predicted** If a buyer in France publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-07-11.  
  **Happened** 2025-07-15, 4 days later: SPL ARAC OCCITANIE, Restructuration et rénovation énergétique du Lycée Jean Vigo à Millau (12) - Bâtiments 10 et 12
15 Lots travaux. [ted:459922-2025](https://ted.europa.eu/en/notice/-/detail/459922-2025)

Signals with no tender (false alarms): 2023-06-02 IDF Construction Durable; 2024-04-23 Commune de Saint-André-les-Vergers; 2024-10-28 Mairie de Blain.
Tenders with no signal (misses): [boamp:26-115187](https://www.boamp.fr/pages/avis/?q=idweb:%2226-115187%22) 2026-11-27; [boamp:26-115476](https://www.boamp.fr/pages/avis/?q=idweb:%2226-115476%22) 2026-11-27; [boamp:26-115123](https://www.boamp.fr/pages/avis/?q=idweb:%2226-115123%22) 2026-11-27.

## Earlier claim
- {"where": "wave 4, replication of w4sa-fi-temp-premises-then-works outside Finland", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4sa-fr-boamp-national-no-temp.jsonl (154375 tenders). Thresholds: lab/bench.py, top of file.
