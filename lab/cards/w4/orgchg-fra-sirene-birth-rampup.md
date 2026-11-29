# PARTIAL: France: new public body in a buying category (SIRENE) -> quiet first two quarters, calls from month 7 to month 24

**Idea.** A new commune, syndicate, local public operator, public-interest group, university or chamber publishes few calls in its first two quarters (about a third to a half of what existing bodies of its kind publish) and reaches the normal rate around quarter 6; so the calls to wait for come from month 7 on.
**Rule.** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it on TED between day 180 and day 730 after creation.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** SIRENE stock file of legal units (INSEE, data.gouv.fr, Licence Ouverte 2.0), 1 Nov 2026 edition

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.22 (95% interval 1.07 to 1.38) over a baseline of 57%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 698 in the file, 293 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 202 of 293 (95% interval 63% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 57% (organisation level; after the signal: 69%; n=291) |
| Baseline 2: matched organisations without the signal | 45% (457 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.22 (95% interval 1.07 to 1.38) |
| Lift over matched organisations | 1.53 (95% interval 1.32 to 1.77) |
| Lead time (signal to tender) | median 250.0 days; middle half 194.0 to 414.2; 100% at least 30 days ahead (n=202) |
| Real tenders in scope | 13685; caught 4033 (29%); missed 9652 |
| Of those in Viran's dataset | 51 in scope, 4 caught |

## What to tune: how long we wait for the new body's calls
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 545 | 349 | 58% (204) | 21% (2834 of 13685) | 1.16 |
| balanced | 730 | 293 | 69% (202) | 29% (4033 of 13685) | 1.22 |
| wide | 1095 | 228 | 78% (177) | 44% (6000 of 13685) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 293 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 63% to 74% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 1.07 to 1.38) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.53 (95% interval 1.32 to 1.77) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 698 of 698 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 250.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-31: before 72% (148 of 205), after 61% (54 of 88)

## Leakage
- Signals with any linked tender: 282. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 698. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-31: before 72% (148 of 205), after 61% (54 of 88). Holds.

## Organisations
- 698 organisations in the signals, 397 found as buyers in the corpus (25 exact name, 195 by name inside name, 41 by key words, 136 by national id); 301 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-31: ROANNAISE DE L'EAU, New public legal unit in SIRENE, legal category 7354 (syndicat mixte ferme) (200094662). [source](https://recherche-entreprises.api.gouv.fr/search?q=200094662&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it on TED between day 180 and day 730 after creation. Window closes 2023-01-31.  
  **Happened** 2021-10-08, 250 days later: roannais Agglomération, acquisition de bus électriques et du système de charge pour le compte de Roannais Agglomération. [ted:511873-2021](https://ted.europa.eu/en/notice/-/detail/511873-2021)
- **Saw** 2021-01-31: CHAMBRE DE METIERS ET DE L'ARTISANAT DE REGION GRAND EST, New public legal unit in SIRENE, legal category 7381 (organisme consulaire) (130028012). [source](https://recherche-entreprises.api.gouv.fr/search?q=130028012&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it on TED between day 180 and day 730 after creation. Window closes 2023-01-31.  
  **Happened** 2021-08-06, 187 days later: region grand est, enquête de notoriété de la marque Fluo Grand-Est. [ted:401088-2021](https://ted.europa.eu/en/notice/-/detail/401088-2021)
- **Saw** 2021-01-31: SYNDICAT MIXTE DES PARCS DU TREMBLAY ET DE CHOISY PARIS-VAL-DE-MARNE, New public legal unit in SIRENE, legal category 7355 (syndicat mixte ouvert) (200094829). [source](https://recherche-entreprises.api.gouv.fr/search?q=200094829&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it on TED between day 180 and day 730 after creation. Window closes 2023-01-31.  
  **Happened** 2022-08-12, 558 days later: syndicat mixte, création d'un parcours filets et d'une tour de départ de la tyrolienne sur la Base de loisirs de Jumièges - le Mesnil. [ted:438971-2022](https://ted.europa.eu/en/notice/-/detail/438971-2022)
- **Saw** 2022-10-23: OFFICE DE TOURISME DE LA COMMUNAUTE DE COMMUNES DU SUD DE MAYOTTE, New public legal unit in SIRENE, legal category 4140 (regie locale EPIC) (920093408). [source](https://recherche-entreprises.api.gouv.fr/search?q=920093408&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it on TED between day 180 and day 730 after creation. Window closes 2024-10-22.  
  **Happened** 2023-05-05, 194 days later: communaute de communes du sud, travaux D'Amenagement de la plage de M'Bouanatsa. [ted:269807-2023](https://ted.europa.eu/en/notice/-/detail/269807-2023)
- **Saw** 2023-01-31: SYNDICAT MIXTE DE PRODUCTION D'EAU POTABLE DE MEDOUS, New public legal unit in SIRENE, legal category 7354 (syndicat mixte ferme) (200099422). [source](https://recherche-entreprises.api.gouv.fr/search?q=200099422&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it on TED between day 180 and day 730 after creation. Window closes 2025-01-30.  
  **Happened** 2024-03-12, 406 days later: Syndicat Mixte de production d'eau potable de Médous, MARCHE DE MAITRISE D'OEUVRE POUR LA CONSTRUCTION DE L'USINE DES EAUX DE MEDOUS ET DECONSTRUCTION DE L'ACTUELLE USINE DES EAUX. [ted:150381-2024](https://ted.europa.eu/en/notice/-/detail/150381-2024)

Signals with no tender (false alarms): 2021-01-31 CHAMBRE DE METIERS ET DE L'ARTISANAT DE REGION CORSE (130028046); 2022-07-31 SYNDICAT MIXTE DE LA LOSSE (200098572); 2024-01-31 SYNDICAT MIXTE D'ALIMENTATION EN EAU POTABLE RICHELIEU-COURCOUE (200103018).
Tenders with no signal (misses): [ted:824903-2026](https://ted.europa.eu/en/notice/-/detail/824903-2026) 2026-11-27; [ted:825211-2026](https://ted.europa.eu/en/notice/-/detail/825211-2026) 2026-11-27; [ted:825238-2026](https://ted.europa.eu/en/notice/-/detail/825238-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
