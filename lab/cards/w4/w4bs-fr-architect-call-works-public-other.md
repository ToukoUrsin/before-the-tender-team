# PROVEN: France: architect call for a named building, then the works call (BOAMP): public-other

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6997 in the file, 6802 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 1710 of 6802 (95% interval 24% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.4% (organisation level; after the signal: 25%; n=6801) |
| Baseline 2: matched organisations without the signal | 0.2% (902 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 5.72 (95% interval 5.08 to 6.44) |
| Lift over matched organisations | 110.35 (95% interval 67.00 to 181.76) |
| Lead time (signal to tender) | median 418.5 days; middle half 281.0 to 557.8; 98% at least 30 days ahead (n=1710) |
| Real tenders in scope | 129177; caught 2584 (2.0%); missed 126593 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 6857 | 10% (692) | 0.7% (901 of 129177) | 2.43 |
| balanced | 730 | 6802 | 25% (1710) | 2.0% (2584 of 129177) | 5.72 |
| wide | 1095 | 5798 | 34% (1966) | 2.8% (3662 of 129177) | 7.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6802 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 24% to 26% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.72 (95% interval 5.08 to 6.44) over a baseline of 4.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 110.35 (95% interval 67.00 to 181.76) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 418.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-14: before 28% (1320 of 4761), after 19% (390 of 2041)

## Leakage
- Signals with any linked tender: 2398. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2.

## Out of time
- cut 2022-12-14: before 28% (1320 of 4761), after 19% (390 of 2041). Holds.

## Organisations
- 4133 organisations in the signals, 3998 found as buyers in the corpus (3639 exact name, 313 by name inside name, 46 by key words, 0 by national id); 135 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-17: cc Rhône Lez Provence (dept 84), Réhabilitation du bâtiment MOREL : Maison du terroir (18-53164). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-53164")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-04-16.  
  **Happened** 2020-01-28, 651 days later: cc Rhône Lez Provence (dept 84), Réhabilitation du Bâtiment MOREL - Maison du Terroir à Bollène. [boamp:20-13271](https://www.boamp.fr/pages/avis/?q=idweb:"20-13271")
- **Saw** 2018-10-31: Conseil départemental de la Meuse (dept 55), Maîtrise d'oeuvre de l'opération de construction d'un centre d'exploitation routière à void vacon (DCE téléchargeable gratuitement sur https://profilacheteur.meuse.fr). (18-153297). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-153297")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-10-30.  
  **Happened** 2019-08-08, 281 days later: Conseil départemental de la Meuse (dept 55), rénovation de la charpente, couverture, zinguerie et remplacement des menuiseries à la gendarmerie de void-vacon (dce téléchargeable gratuitement sur https://profilacheteur.meuse.fr). [boamp:19-123200](https://www.boamp.fr/pages/avis/?q=idweb:"19-123200")
- **Saw** 2023-01-25: COMMUNE DE LA TRANCHE SUR MER (dept 85), Maîtrise d'oeuvre pour la construction d'un centre de remise en forme et de bien-être (suite à la résiliation du marché 04-21-MAPA-MO) (23-12070). [source](https://www.boamp.fr/pages/avis/?q=idweb:"23-12070")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2025-01-24.  
  **Happened** 2023-07-17, 173 days later: COMMUNE DE LA TRANCHE SUR MER (dept 85), Travaux de construction d'un centre de remise en forme et de bien-être. [boamp:23-101422](https://www.boamp.fr/pages/avis/?q=idweb:"23-101422")
- **Saw** 2024-09-15: Commune de Megève (dept 74), Mission de maîtrise d'oeuvre pour la création d'une cuisine centrale dans un bâtiment existant (24-104247). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-104247")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-09-15.  
  **Happened** 2025-11-07, 418 days later: Commune de Megève (dept 74), Réhabilitation dans le cadre de la création d'une cuisine centrale - Curage/Désamiantage. [boamp:25-124836](https://www.boamp.fr/pages/avis/?q=idweb:"25-124836")
- **Saw** 2024-10-18: DEPARTEMENT DE LA MANCHE (dept 50), Reconstruction du centre d'entretien routier de Saint-Pierre-Eglise
Maîtrise d'oeuvre (24-119519). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-119519")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-10-18.  
  **Happened** 2026-04-28, 557 days later: DEPARTEMENT DE LA MANCHE (dept 50), Construction d'un centre d'entretien routier à Saint-Pierre-Eglise. [boamp:26-42797](https://www.boamp.fr/pages/avis/?q=idweb:"26-42797")

Signals with no tender (false alarms): 2018-01-05 Ville de Marmande (dept 47) (18-1552); 2020-07-31 CA DU PAYS DE MEAUX (dept 77) (20-96535); 2022-11-18 Syndicat de rivière Bourret-Boudigau (dept 40) (22-153449).
Tenders with no signal (misses): [boamp:26-114930](https://www.boamp.fr/pages/avis/?q=idweb:"26-114930") 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:"26-115112") 2026-11-28; [boamp:26-115066](https://www.boamp.fr/pages/avis/?q=idweb:"26-115066") 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
