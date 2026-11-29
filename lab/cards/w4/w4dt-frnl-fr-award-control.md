# DEAD: France (Brittany): control group, council decisions that award or sign a contract

**Idea.** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened.
**Rule.** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Mégalis Bretagne open data, SCDL "Délibérations" (data.gouv.fr dataset 60645c94e2bfd21cdc16c0be), licence ouverte

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.94, interval 0.73 to 1.21, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2993 in the file, 1886 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.7%: 108 of 1886 (95% interval 4.8% to 6.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 5.7%; n=1886) |
| Baseline 2: matched organisations without the signal | 0.9% (493 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 0.94 (95% interval 0.73 to 1.21) |
| Lift over matched organisations | 6.42 (95% interval 3.86 to 10.68) |
| Lead time (signal to tender) | median 143.0 days; middle half 62.2 to 246.8; 84% at least 30 days ahead (n=108) |
| Real tenders in scope | 4390; caught 158 (3.6%); missed 4232 |
| Of those in Viran's dataset | 7 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2130 | 3.0% (65) | 2.1% (92 of 4390) | 0.92 |
| balanced | 365 | 1886 | 5.7% (108) | 3.6% (158 of 4390) | 0.94 |
| wide | 540 | 1577 | 7.0% (111) | 4.2% (183 of 4390) | 0.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1886 scoreable signals (need 30)
- FAIL **hit rate**: 5.7%, 95% interval 4.8% to 6.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.94 (95% interval 0.73 to 1.21) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.42 (95% interval 3.86 to 10.68) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 143.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-12: before 6.1% (80 of 1321), after 5.0% (28 of 565)

## Leakage
- Signals with any linked tender: 163. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (4.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-12: before 6.1% (80 of 1321), after 5.0% (28 of 565). Does not hold.

## Organisations
- 644 organisations in the signals, 413 found as buyers in the corpus (161 exact name, 28 by name inside name, 30 by key words, 194 by national id); 231 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-28: EAU DU PAYS DE FOUGERES, CS_2024_19_PPT_Renouvellement_Réseau_Eau_Potable_2024_2025_Attribution_Marché. [source](https://data.megalis.bretagne.bzh/OpenData/253502603/Deliberation/2024/601439/ebe9e4185f3127a834d4e80c298a4ec4df8cdd55faa78eae2a206a96a482179a.pdf)  
  **Predicted** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened. Window closes 2025-03-28.  
  **Happened** 2024-05-24, 57 days later: EAU DU PAYS DE FOUGERES, Construction d'une nouvelle usine d'eau potable
Lot n°2 - Création des réseaux de transfert d'eau brute et d'eau traitée à Fougères. [ted:308513-2024](https://ted.europa.eu/en/notice/-/detail/308513-2024)
- **Saw** 2024-04-10: SYNDICAT MIXTE POUR LA COLLECTE ET LE TRI DES ORDURES MENAGERES DU SECTEUR SUD-EST D'ILLE ET VILAINE, D COLLECTE: Marché de lavage et désinfection des conteneurs aériens, semi-enterrés et enterrés, des bacs roulants et entretien préventif: attribution. [source](https://data.megalis.bretagne.bzh/OpenData/253500953/Deliberation/2024/615784/2888884b071eebf1ad78c7064e9fed35535fda67c74db93462bfe1825ea7d4d2.pdf)  
  **Predicted** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened. Window closes 2025-04-10.  
  **Happened** 2024-08-30, 142 days later: SMICTOM SUD EST 35, Lavage, désinfection et entretien préventif des conteneurs aériens, semi-enterrés, enterrés, abris bacs et de bacs roulants. [ted:522736-2024](https://ted.europa.eu/en/notice/-/detail/522736-2024)
- **Saw** 2024-04-17: CA REDON AGGLOMERATION, Attribution marché de prestations de transport urbain. [source](https://data.megalis.bretagne.bzh/OpenData/243500741/Deliberation/2024/625996/dccee5ba7044bf68e516dc2fe58749f10eb4725cdf7915699b31d61036dbbf91.pdf)  
  **Predicted** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened. Window closes 2025-04-17.  
  **Happened** 2024-05-02, 15 days later: REDON AGGLOMERATION, Exploitation du réseau de transport publics de REDON Agglomération  2025 - 2028. [ted:261556-2024](https://ted.europa.eu/en/notice/-/detail/261556-2024)
- **Saw** 2024-10-15: CA GOLFE DU MORBIHAN - VANNES AGGLOMERATION, 19.	Impression supports adhésifs  marché n° 2024-038 : attribution. [source](https://data.megalis.bretagne.bzh/OpenData/200067932/Deliberation/2024/723742/72b0fdc74c3377dadb01d4fc255f370b5fde1c595975b2ad154e21099ad9edcf.pdf)  
  **Predicted** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened. Window closes 2025-10-15.  
  **Happened** 2025-08-18, 307 days later: GMVA56, Impression de supports de communication de Golfe du Morbihan - Vannes agglomération. [ted:536626-2025](https://ted.europa.eu/en/notice/-/detail/536626-2025)
- **Saw** 2025-04-14: COMMUNE DE SAINT JACQUES DE LA LANDE, D-Attribution du marché de maitrise doeuvre pour le projet de remplacement de la production de chaleur de lEPI Condorcet et des CTA du groupe scolaire Suzanne Lacore. [source](https://data.megalis.bretagne.bzh/OpenData/213502818/Deliberation/2025/849154/c6860fd05e7e665842c8b47d6404646d704bdec61bd277dac5079a7c970d9864.pdf)  
  **Predicted** Control: if a local authority votes the award or signature of a contract for a named object, a call for tenders for that object within 365 days AFTER the decision should be rare, because the tender already happened. Window closes 2026-04-14.  
  **Happened** 2025-12-15, 245 days later: COMMUNE DE SAINT JACQUES DE LA LANDE, Travaux de la ventilation et des centrales de traitement de l’air de la cantine du groupe scolaire Suzanne Lacore. [boamp:25-137735](https://www.boamp.fr/pages/avis/?q=idweb:25-137735)

Signals with no tender (false alarms): 2023-05-17 ROCHE AUX FEES COMMUNAUTE; 2024-04-09 COMMUNE DE SAINT MALO DE PHILY; 2024-12-30 CA GOLFE DU MORBIHAN - VANNES AGGLOMERATION.
Tenders with no signal (misses): [boamp:26-115049](https://www.boamp.fr/pages/avis/?q=idweb:26-115049) 2026-11-28; [ted:824931-2026](https://ted.europa.eu/en/notice/-/detail/824931-2026) 2026-11-27; [boamp:26-114830](https://www.boamp.fr/pages/avis/?q=idweb:26-114830) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-boamp-bretagne.jsonl (46971 tenders). Thresholds: lab/bench.py, top of file.
