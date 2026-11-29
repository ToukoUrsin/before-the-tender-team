# PARTIAL: France (Brittany): council joins or creates a joint purchasing group

**Idea.** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days.
**Rule.** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Mégalis Bretagne open data, SCDL "Délibérations" (data.gouv.fr dataset 60645c94e2bfd21cdc16c0be), licence ouverte

**Verdict: PARTIAL.** fails: hit rate (9.3%, 95% interval 7.1% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 856 in the file, 504 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.3%: 47 of 504 (95% interval 7.1% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 9.3%; n=504) |
| Baseline 2: matched organisations without the signal | 1.1% (425 control organisations) |
| Same organisations, same length of time just before the signal | 3.0% |
| Lift over random days | 2.59 (95% interval 1.53 to 4.38) |
| Lift over matched organisations | 8.05 (95% interval 3.45 to 18.77) |
| Lead time (signal to tender) | median 45.0 days; middle half 20.5 to 135.0; 66% at least 30 days ahead (n=47) |
| Real tenders in scope | 5612; caught 92 (1.6%); missed 5520 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 604 | 8.0% (48) | 1.4% (78 of 5612) | 4.16 |
| balanced | 365 | 504 | 9.3% (47) | 1.6% (92 of 5612) | 2.59 |
| wide | 540 | 431 | 11% (46) | 1.8% (102 of 5612) | 2.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 504 scoreable signals (need 30)
- FAIL **hit rate**: 9.3%, 95% interval 7.1% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.59 (95% interval 1.53 to 4.38) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.05 (95% interval 3.45 to 18.77) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-06: before 9.6% (34 of 354), after 8.7% (13 of 150)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-06: before 9.6% (34 of 354), after 8.7% (13 of 150). Holds.

## Organisations
- 449 organisations in the signals, 328 found as buyers in the corpus (124 exact name, 18 by name inside name, 23 by key words, 163 by national id); 121 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-31: COMMUNE DE SAINT AVE, Marchés publics - Constitution d'un groupement de commandes entre la commune et le CCAS pour la passation de marchés relatifs à l'achat de titres-restaurant. [source](https://data.megalis.bretagne.bzh/OpenData/215602061/Deliberation/2023/421338/f8fd3978fde56202cd1ce33c1bae16b8467955d8a3fa04c322b5e905dea90b8f.pdf)  
  **Predicted** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days. Window closes 2024-05-30.  
  **Happened** 2023-07-15, 45 days later: COMMUNE DE SAINT AVE, fourniture et gestion de titres restaurant pour les agents la commune et du ccas de saint-avé. [boamp:23-93557](https://www.boamp.fr/pages/avis/?q=idweb:23-93557)
- **Saw** 2023-07-06: CA GOLFE DU MORBIHAN - VANNES AGGLOMERATION, 49. Convention de groupement de commandes pour la conception, fourniture et pose de centrales photovoltaïques, et la fourniture de services associés. [source](https://data.megalis.bretagne.bzh/OpenData/200067932/Deliberation/2023/448211/2c043936e2af1abca071ad4ed433240c5cd43771df1cc9883fdaa66c3a6573d1.pdf)  
  **Predicted** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days. Window closes 2024-07-05.  
  **Happened** 2023-11-18, 135 days later: CA GOLFE DU MORBIHAN - VANNES AGGLOMERATION, marché global de performance pour la conception, réalisation, exploitation et maintenance de centrales solaires photovoltaiques. [boamp:23-145337](https://www.boamp.fr/pages/avis/?q=idweb:23-145337)
- **Saw** 2023-10-11: LORIENT AGGLOMERATION, COMMUNE DE LANESTER TRAVAUX DE VOIRIE ET RESEAUX DIVERS GROUPEMENT DE COMMANDES. [source](https://data.megalis.bretagne.bzh/OpenData/200042174/Deliberation/2023/493895/5466ec62ea30df039c721d0d136f4cadb4691b1f9c19f7e72aef7a2965f75068.pdf)  
  **Predicted** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days. Window closes 2024-10-10.  
  **Happened** 2024-03-22, 163 days later: LORIENT AGGLOMERATION, La création, l'amélioration et l'entretien d'espaces publics (travaux de voirie, de réseaux et de signalisation) sur le territoire de Lorient Agglomération.. [boamp:24-34744](https://www.boamp.fr/pages/avis/?q=idweb:24-34744)
- **Saw** 2025-03-18: CA SAINT-BRIEUC ARMOR AGGLOMERATION, DB_045_2025 Groupement de commandes avec Lamballe Terre et Mer pour la passation du marché de ramassage, chargement et transport des algues vertes. [source](https://data.megalis.bretagne.bzh/OpenData/200069409/Deliberation/2025/819782/779443f909cb906e38dff70a291131cbf870ffad762e28c4b320b9c91e1b9c7a.pdf)  
  **Predicted** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days. Window closes 2026-03-18.  
  **Happened** 2025-03-21, 3 days later: Saint-Brieuc Armor Agglomération, Ramassage et transport d'algues vertes échouées sur le littoral de Saint-Brieuc Armor Agglomération et de Lamballe Terre et Mer. [ted:185392-2025](https://ted.europa.eu/en/notice/-/detail/185392-2025)
- **Saw** 2025-04-08: COMMUNE DE ELLIANT, CCA  Groupement de commandes transport scolaire. [source](https://data.megalis.bretagne.bzh/OpenData/212900492/Deliberation/2025/842785/c19dcf9262984586f47f308d1a10bd74cf871d39274f595ff3d9547524e34525.pdf)  
  **Predicted** If a local authority votes a joint purchasing group (groupement de commandes) for a named purchase, expect its own call for tenders for that purchase (BOAMP or TED) within 365 days. Window closes 2026-04-08.  
  **Happened** 2025-04-28, 20 days later: CONCARNEAU CORNOUILLE AGGLOMÉRATION, Accord-cadre pour les services réguliers publics routiers de transports de personnes créés pour assurer à titre principal la desserte des établissements scolaires primaires. [ted:271594-2025](https://ted.europa.eu/en/notice/-/detail/271594-2025)

Signals with no tender (false alarms): 2023-05-16 COMMUNE DE LESNEVEN; 2024-05-24 COMMUNE DE LOURMAIS; 2024-12-19 COMMUNE DE TREGUNC.
Tenders with no signal (misses): [boamp:26-115243](https://www.boamp.fr/pages/avis/?q=idweb:26-115243) 2026-11-27; [boamp:26-115407](https://www.boamp.fr/pages/avis/?q=idweb:26-115407) 2026-11-27; [boamp:26-115473](https://www.boamp.fr/pages/avis/?q=idweb:26-115473) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-boamp-bretagne.jsonl (46971 tenders). Thresholds: lab/bench.py, top of file.
