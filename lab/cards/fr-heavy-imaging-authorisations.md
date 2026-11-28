# DEAD: France: regional health agency authorisations to operate a heavy imaging device

**Idea.** A French hospital needs a dated authorisation from its regional health agency before it can install an MRI, CT, PET or gamma camera; its tender for the device or the room follows.
**Rule.** If a hospital gets an authorisation for a heavy imaging device, expect a national-bulletin contract notice from that hospital naming the device within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** FINESS open register, authorisations for heavy equipment (yearly files) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.91, interval 0.62 to 1.35, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 890 in the file, 205 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 39 of 205 (95% interval 14% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 19%; n=205) |
| Baseline 2: matched organisations without the signal | 3.7% (231 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 0.91 (95% interval 0.62 to 1.35) |
| Lift over matched organisations | 4.88 (95% interval 2.35 to 10.13) |
| Lead time (signal to tender) | median 216.0 days; middle half 146.0 to 414.0; 92% at least 30 days ahead (n=39) |
| Real tenders in scope | 12632; caught 72 (0.6%); missed 12560 |
| Of those in Viran's dataset | 69 in scope, 0 caught |

## What to tune: which authorisations count: only new ones of public hospitals, or also private holders and renewals
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["public new"] | 174 | 21% (37) | 0.6% (71 of 12632) | 0.91 |
| balanced | ["public new", "private new"] | 205 | 19% (39) | 0.6% (72 of 12632) | 0.91 |
| wide | ["private already in service", "private new", "public already in service", "public new"] | 211 | 18% (39) | 0.6% (72 of 12632) | 0.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 205 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 14% to 25% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.91 (95% interval 0.62 to 1.35) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.88 (95% interval 2.35 to 10.13) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 890 of 890 dates are estimates; scored 365 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 216.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-20: before 14% (21 of 146), after 31% (18 of 59)

## Leakage
- Signals with any linked tender: 40. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (5.1%). Signals dated by an archive copy or an estimate: 890. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-20: before 14% (21 of 146), after 31% (18 of 59). Holds.

## Organisations
- 537 organisations in the signals, 127 found as buyers in the corpus (62 exact name, 29 by name inside name, 36 by key words, 0 by national id); 410 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-05-27: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, authorisation to operate a MRI scanner (IRM), departement 75; in service 2014-09-10; first seen in the open register file of 20141231 (111426457). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-autorisations-dequipements-materiels-lourds)  
  **Predicted** If a hospital gets an authorisation for a heavy imaging device, expect a national-bulletin contract notice from that hospital naming the device within 730 days. Window closes 2017-05-26.  
  **Happened** 2017-01-19, 603 days later: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS, Création IRM n o2 Hôpital Avicenne. [BOAMP-17-9402](https://www.boamp.fr/pages/avis/?q=idweb:17-9402)
- **Saw** 2015-12-10: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, authorisation to operate a MRI scanner (IRM), departement 75; in service 2015-05-11; first seen in the open register file of 20151231 (111514371). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-autorisations-dequipements-materiels-lourds)  
  **Predicted** If a hospital gets an authorisation for a heavy imaging device, expect a national-bulletin contract notice from that hospital naming the device within 730 days. Window closes 2017-12-09.  
  **Happened** 2017-01-19, 406 days later: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS, Création IRM n o2 Hôpital Avicenne. [BOAMP-17-9402](https://www.boamp.fr/pages/avis/?q=idweb:17-9402)
- **Saw** 2021-03-25: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, authorisation to operate a MRI scanner (IRM), departement 75; in service 2020-03-25; first seen in the open register file of 20211231 (112123765). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-autorisations-dequipements-materiels-lourds)  
  **Predicted** If a hospital gets an authorisation for a heavy imaging device, expect a national-bulletin contract notice from that hospital naming the device within 730 days. Window closes 2023-03-25.  
  **Happened** 2021-08-05, 133 days later: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS, Prestations de contrôle, de maintenance préventive, corrective et fourniture des pièces détachées pour équipements de scanographie et d'IRM pour l'ensemble des établissements de l'AP-HP. [BOAMP-21-107790](https://www.boamp.fr/pages/avis/?q=idweb:21-107790)
- **Saw** 2021-04-10: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, authorisation to operate a CT scanner (CT), departement 75; in service 2020-04-11; first seen in the open register file of 20201231 (112103917). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-autorisations-dequipements-materiels-lourds)  
  **Predicted** If a hospital gets an authorisation for a heavy imaging device, expect a national-bulletin contract notice from that hospital naming the device within 730 days. Window closes 2023-04-10.  
  **Happened** 2021-05-21, 41 days later: Assistance publique hôpitaux de Paris, Fourniture, livraison, installation et mise en service d'un scanographe à orientation cardiologique à l'hôpital de la Pitié-Salpêtrière de l'assistance publique — hôpitaux de Paris. [ted:254055-2021](https://ted.europa.eu/en/notice/-/detail/254055-2021)
- **Saw** 2024-04-23: CENTRE HOSPITALIER DE LA COTE BASQUE, authorisation to operate a CT scanner (CT), departement 64; in service 2024-09-30; first seen in the open register file of 20241231 (752524579). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-autorisations-dequipements-materiels-lourds)  
  **Predicted** If a hospital gets an authorisation for a heavy imaging device, expect a national-bulletin contract notice from that hospital naming the device within 730 days. Window closes 2026-04-23.  
  **Happened** 2024-11-25, 216 days later: Centre Hospitalier, Construction d'une Galerie de Liaison entre Le Service de Radiologie Conventionnelle et le Scanner au Centre Hospitalier de Péronne.. [BOAMP-24-132789](https://www.boamp.fr/pages/avis/?q=idweb:24-132789)

Signals with no tender (false alarms): 2015-03-06 CENTRE HOSPITALIER DE SAINT-PALAIS (721426236); 2018-11-24 CENTRE HOSPITALIER DE DIE (841925439); 2022-09-28 INSTITUT DE CANCEROLOGIE DE L'OUEST (522229436).
Tenders with no signal (misses): [ted:825910-2026](https://ted.europa.eu/en/notice/-/detail/825910-2026) 2026-11-27; [ted:826404-2026](https://ted.europa.eu/en/notice/-/detail/826404-2026) 2026-11-27; [ted:827109-2026](https://ted.europa.eu/en/notice/-/detail/827109-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/fr-heavy-equipment.md; signals_summary.csv row fr-heavy-equipment", "n_signals": 366, "hit_rate": 0.13, "median_lead_days": 220, "baseline": null, "verdict": "PARTIAL", "text": "13% of new public authorisations are followed by an own tender visible on BOAMP; 23 dated cases, median 220 days; most devices are bought through central purchasing bodies or a private radiology partner, and what is visible is often the building work"}

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-02 to 2026-11-27; plus lab/corpus_extra/fr-boamp-imaging-notices.jsonl (26191 tenders). Thresholds: lab/bench.py, top of file.
