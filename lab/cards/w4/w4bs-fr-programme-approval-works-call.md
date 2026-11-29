# PARTIAL: France (Brittany): council approves the building programme or launches the design contest, then the works call on BOAMP

**Idea.** When a council approves the programme of a building, the works call follows two to three years later.
**Rule.** If a Breton local authority approves the programme of a named building or launches its design contest, expect its works call for that building on BOAMP within 1,095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Mégalis Bretagne open data, SCDL "Délibérations" (data.gouv.fr dataset 60645c94e2bfd21cdc16c0be), Licence Ouverte

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 4.5% to 22% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 5.50 (95% interval 0.68 to 44.63) over a baseline of 1.0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.86 (95% interval 0.67 to 91.56) over a baseline of 0.4%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-04-10: before 15% (5 of 34), after 0% (0 of 14))

| | |
|---|---|
| Signals | 96 in the file, 48 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 5 of 48 (95% interval 4.5% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.0% (organisation level; after the signal: 10%; n=48) |
| Baseline 2: matched organisations without the signal | 0.4% (80 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 5.50 (95% interval 0.68 to 44.63) |
| Lift over matched organisations | 7.86 (95% interval 0.67 to 91.56) |
| Lead time (signal to tender) | median 592.0 days; middle half 547.0 to 695.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 364; caught 8 (2.2%); missed 356 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 73 | 1.4% (1) | 0.3% (1 of 364) | 0.63 |
| balanced | 730 | 48 | 10% (5) | 2.2% (8 of 364) | 5.50 |
| wide | 1095 | 20 | 20% (4) | 2.5% (9 of 364) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 48 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 4.5% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.50 (95% interval 0.68 to 44.63) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.86 (95% interval 0.67 to 91.56) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 592.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-10: before 15% (5 of 34), after 0% (0 of 14)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-10: before 15% (5 of 34), after 0% (0 of 14). Does not hold.

## Organisations
- 69 organisations in the signals, 57 found as buyers in the corpus (8 exact name, 1 by name inside name, 1 by key words, 47 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-05: Ville de Lamballe-Armor (Bretagne), Aménagement - Rénovation énergétique de la mairie annexe de Meslin avec intégration de la bibliothèque - Programme technique détaillé. [source](https://data.megalis.bretagne.bzh/OpenData/200084176/Deliberation/2023/490201/6d5f843ae7886442b1ea32a0d613d5ae5860c7697ceebbe1e5f214992ab524ce.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its works call for that building on BOAMP within 1,095 days. Window closes 2025-10-04.  
  **Happened** 2025-04-04, 547 days later: Ville de Lamballe-Armor (Bretagne), La présente consultation concerne des travaux de rénovation énergétique de la mairie annexe de Meslin avec intégration de la bibliothèque.. [boamp:25-38572](https://www.boamp.fr/pages/avis/?q=idweb:"25-38572")
- **Saw** 2023-10-16: Ville de Rennes (Bretagne), DCM 2023-0307 - Famille  Accueil de la petite enfance  Crèche Bois Perrin  Construction neuve - Programme et enveloppe financière prévisionnelle - Concours de Maîtrise d'uvre  Approbation. [source](https://data.megalis.bretagne.bzh/OpenData/213502388/Deliberation/2023/496698/bb7ad32b1fe33f7ef1cb3cabf8556c7a562675b72e5de6ff098acec0ff03c1df.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its works call for that building on BOAMP within 1,095 days. Window closes 2025-10-15.  
  **Happened** 2025-09-29, 714 days later: Ville de Rennes (Bretagne), Construction neuve de la crèche municipale du Bois Perrin. [boamp:25-107927](https://www.boamp.fr/pages/avis/?q=idweb:"25-107927")
- **Saw** 2023-10-23: Lorient Agglomération (Bretagne), MODERNISATION DE LA RESIDENCE DE TOURISME DE KERGUELEN A LARMOR PLAGE APPROBATION DU PROGRAMME. [source](https://data.megalis.bretagne.bzh/OpenData/200042174/Deliberation/2023/500778/bab25722c995a5a6e060afe7141c8e82b81880b83917e5e6661da1c3ab4f8d98.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its works call for that building on BOAMP within 1,095 days. Window closes 2025-10-22.  
  **Happened** 2025-06-06, 592 days later: Lorient Agglomération (Bretagne), Travaux de modernisation de la résidence de tourisme de Kerguelen à Larmor-Plage. [boamp:25-64024](https://www.boamp.fr/pages/avis/?q=idweb:"25-64024")
- **Saw** 2023-12-05: Bains sur Oust (Bretagne), 2023. 170 /	RÉNOVATION ENERGETIQUE DE LA SALLE POLYVALENTE : Convention SDE35 et lancement consultation maîtrise duvre. [source](https://data.megalis.bretagne.bzh/OpenData/213500135/Deliberation/2023/525565/13c91f3a5437b7a4b65c236a1d6fd6720230709ac21ed35921105b8e5068b16a.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its works call for that building on BOAMP within 1,095 days. Window closes 2025-12-04.  
  **Happened** 2025-03-17, 468 days later: Bains sur Oust (Bretagne), 250101008_Marché public de Travaux pour la Rénovation de la salle polyvalente de Bains sur Oust. [boamp:25-30247](https://www.boamp.fr/pages/avis/?q=idweb:"25-30247")
- **Saw** 2024-04-10: Commune de Montgermont (Bretagne), Construction d'un nouveau restaurant municipal_Approbation du projet et lancement du concours de maîtrise d'oeuvre. [source](https://data.megalis.bretagne.bzh/OpenData/213501893/Deliberation/2024/616084/9301d8a3618fb42100686d774973b207fd837fe160b60a176114d1b0c16771f7.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its works call for that building on BOAMP within 1,095 days. Window closes 2026-04-10.  
  **Happened** 2026-03-06, 695 days later: Commune de Montgermont (Bretagne), Construction d'un Restaurant Scolaire
DCE consultable : https://marches.megalis.bretagne.bzh/entreprise. [boamp:26-23639](https://www.boamp.fr/pages/avis/?q=idweb:"26-23639")

Signals with no tender (false alarms): 2023-05-17 SYNDICAT SCOLAIRE DU PAYS DE JOSSELIN (Bretagne); 2023-10-12 Commune de PLABENNEC (Bretagne); 2024-04-10 Commune de Montgermont (Bretagne).
Tenders with no signal (misses): [boamp:26-113857](https://www.boamp.fr/pages/avis/?q=idweb:"26-113857") 2026-11-24; [boamp:26-112887](https://www.boamp.fr/pages/avis/?q=idweb:"26-112887") 2026-11-20; [boamp:26-112346](https://www.boamp.fr/pages/avis/?q=idweb:"26-112346") 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-02 to 2026-11-27; plus lab/corpus_extra/w4bs-fr-boamp-bretagne.jsonl (10449 tenders). Thresholds: lab/bench.py, top of file.
