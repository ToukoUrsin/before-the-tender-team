# PARTIAL: France (Brittany): council approves the building programme or launches the design contest, then the architect call on BOAMP

**Idea.** When a council approves the programme of a building or launches the design contest, the call for the architect follows within weeks.
**Rule.** If a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer (maîtrise d'oeuvre) for that building on BOAMP within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Mégalis Bretagne open data, SCDL "Délibérations" (data.gouv.fr dataset 60645c94e2bfd21cdc16c0be), Licence Ouverte

**Verdict: PARTIAL.** fails: hit rate (16%, 95% interval 9.7% to 27% (lower end must reach 10%)); fails: lead time (median 16.0 days (need 30)); fails: holds after the cut date (cut 2024-12-26: before 20% (10 of 51), after 9.1% (2 of 22))

| | |
|---|---|
| Signals | 96 in the file, 73 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 12 of 73 (95% interval 9.7% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.8% (organisation level; after the signal: 16%; n=73) |
| Baseline 2: matched organisations without the signal | 0% (50 control organisations) |
| Same organisations, same length of time just before the signal | 9.6% |
| Lift over random days | 11.93 (95% interval 1.67 to 85.26) |
| Lift over matched organisations | 25.00 (95% interval 1.51 to 414.55) |
| Lead time (signal to tender) | median 16.0 days; middle half 5.2 to 27.0; 25% at least 30 days ahead (n=12) |
| Real tenders in scope | 89; caught 14 (16%); missed 75 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the architect call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 78 | 15% (12) | 15% (13 of 89) | 11.34 |
| balanced | 365 | 73 | 16% (12) | 16% (14 of 89) | 11.93 |
| wide | 730 | 48 | 23% (11) | 17% (15 of 89) | 6.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 73 scoreable signals (need 30)
- FAIL **hit rate**: 16%, 95% interval 9.7% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 11.93 (95% interval 1.67 to 85.26) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 1.51 to 414.55) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 16.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-26: before 20% (10 of 51), after 9.1% (2 of 22)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (33%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-26: before 20% (10 of 51), after 9.1% (2 of 22). Does not hold.

## Organisations
- 69 organisations in the signals, 57 found as buyers in the corpus (8 exact name, 1 by name inside name, 1 by key words, 47 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-29: Ville d'Ergué Gabéric (Bretagne), Projet construction ALSH - Concours de maîtrise d'uvre : constitution du jury. [source](https://data.megalis.bretagne.bzh/OpenData/212900518/Deliberation/2023/440830/a506cfdb9a9b084891a9cf0a3abb089b955ce93540a26fe0321571dfbeefcf96.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer (maîtrise d'oeuvre) for that building on BOAMP within 365 days. Window closes 2024-06-28.  
  **Happened** 2023-07-02, 3 days later: Ville d'Ergué Gabéric (Bretagne), Concours restreint de maîtrise d'oeuvre pour la construction d'un ALSH à Ergué-Gabéric. [boamp:23-91905](https://www.boamp.fr/pages/avis/?q=idweb:"23-91905")
- **Saw** 2023-10-23: Lorient Agglomération (Bretagne), MODERNISATION DE LA RESIDENCE DE TOURISME DE KERGUELEN A LARMOR PLAGE APPROBATION DU PROGRAMME. [source](https://data.megalis.bretagne.bzh/OpenData/200042174/Deliberation/2023/500778/bab25722c995a5a6e060afe7141c8e82b81880b83917e5e6661da1c3ab4f8d98.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer (maîtrise d'oeuvre) for that building on BOAMP within 365 days. Window closes 2024-10-22.  
  **Happened** 2023-11-25, 33 days later: Lorient Agglomération (Bretagne), Mission de maîtrise d'oeuvre relative à la modernisation de la résidence de tourisme de Kerguelen à Larmor-Plage. [boamp:23-164419](https://www.boamp.fr/pages/avis/?q=idweb:"23-164419")
- **Saw** 2024-04-15: Commune de SAINT NOLFF (Bretagne), COMPOSITION du JURY de CONCOURS RESTREINT de MAITRISE d'OEUVRE pour les études et travaux de construction d'un RESTAURANT SCOLAIRE. [source](https://data.megalis.bretagne.bzh/OpenData/215602319/Deliberation/2024/621294/f68cd2539ba24f240d9ab50c95f07c6666b2844d4b29549b7d1a7853e735394c.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer (maîtrise d'oeuvre) for that building on BOAMP within 365 days. Window closes 2025-04-15.  
  **Happened** 2024-04-28, 13 days later: Commune de SAINT NOLFF (Bretagne), Concours restreint d'Architecture et d'Ingénierie sur esquisse Construction d'un restaurant scolaire. [boamp:24-50315](https://www.boamp.fr/pages/avis/?q=idweb:"24-50315")
- **Saw** 2024-07-01: Ville de Lamballe-Armor (Bretagne), Aménagement de la salle municipale Pierre Lanoë - Programme technique détaillé. [source](https://data.megalis.bretagne.bzh/OpenData/200084176/Deliberation/2024/670378/37bc44226e680753e2cba755b8520a4735914e6d626b6b9ae838c97404deec87.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer (maîtrise d'oeuvre) for that building on BOAMP within 365 days. Window closes 2025-07-01.  
  **Happened** 2024-07-03, 2 days later: Ville de Lamballe-Armor (Bretagne), MISSION DE MAITRISE D'OEUVRE POUR LA RÉNOVATION DE LA SALLE MUNICIPALE PIERRE LANOE. [boamp:24-76897](https://www.boamp.fr/pages/avis/?q=idweb:"24-76897")
- **Saw** 2025-09-29: Ville de Betton (Bretagne), CONSTRUCTION DUNE SALLE DE TENNIS ET MULTISPORTS AU COMPLEXE SPORTIF DES OMBLAIS - JURY DE CONCOURS. [source](https://data.megalis.bretagne.bzh/OpenData/213500242/Deliberation/2025/938657/9e7ec311ba0798bbcb60e67d34ab32fafc311140fd9272535c24e3e264deb2be.pdf)  
  **Predicted** If a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer (maîtrise d'oeuvre) for that building on BOAMP within 365 days. Window closes 2026-09-29.  
  **Happened** 2025-10-24, 25 days later: Ville de Betton (Bretagne), MAÎTRISE D'OEUVRE POUR LA CONSTRUCTION D'UNE SALLE DE TENNIS ET MULTISPORT AU COMPLEXE SPORTIF DES OMBLAIS. [boamp:25-118270](https://www.boamp.fr/pages/avis/?q=idweb:"25-118270")

Signals with no tender (false alarms): 2023-05-17 SYNDICAT SCOLAIRE DU PAYS DE JOSSELIN (Bretagne); 2024-01-31 Commune de Benodet (Bretagne); 2024-12-26 COMMUNE DE TRELIVAN (Bretagne).
Tenders with no signal (misses): [boamp:26-107371](https://www.boamp.fr/pages/avis/?q=idweb:"26-107371") 2026-11-04; [boamp:26-94460](https://www.boamp.fr/pages/avis/?q=idweb:"26-94460") 2026-10-02; [boamp:26-83929](https://www.boamp.fr/pages/avis/?q=idweb:"26-83929") 2026-08-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-02 to 2026-11-27; plus lab/corpus_extra/w4bs-fr-boamp-bretagne.jsonl (10449 tenders). Thresholds: lab/bench.py, top of file.
