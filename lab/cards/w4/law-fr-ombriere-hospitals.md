# DEAD: France: solar canopies on existing car parks (APER law art. 40), public hospitals, deadline 1 Jul 2026

**Idea.** Owners of outdoor car parks over 10,000 m² had to cover half of them with solar canopies by 1 Jul 2026; a big public hospital that has not tendered for canopies yet will.
**Rule.** If a French public hospital has published no solar-canopy call by 1 Jul 2025, expect its first one within 365 days (by the legal deadline of 1 Jul 2026 for car parks over 10,000 m²).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** FINESS register of health legal entities (categories 101 CHR and 355 CH) + law n° 2023-175 art. 40

**Verdict: DEAD.** almost never followed by a tender: 2.8% of 465, interval tops out at 4.7%

| | |
|---|---|
| Signals | 506 in the file, 465 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.8%: 13 of 465 (95% interval 1.6% to 4.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 2.8%; n=465) |
| Baseline 2: matched organisations without the signal | 3.9% (29 control organisations) |
| Same organisations, same length of time just before the signal | 1.5% |
| Lift over random days | 1.09 (95% interval 0.51 to 2.33) |
| Lift over matched organisations | 0.73 (95% interval 0.37 to 1.45) |
| Lead time (signal to tender) | median 24.0 days; middle half 24.0 to 173.0; 38% at least 30 days ahead (n=13) |
| Real tenders in scope | 20; caught 10 (50%); missed 10 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after deadline-minus-12-months we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 181 | 465 | 2.1% (10) | 25% (5 of 20) | 1.47 |
| balanced | 365 | 465 | 2.8% (13) | 50% (10 of 20) | 1.09 |
| wide | 500 | 465 | 3.4% (16) | 80% (16 of 20) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 465 scoreable signals (need 30)
- FAIL **hit rate**: 2.8%, 95% interval 1.6% to 4.7% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.51 to 2.33) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.73 (95% interval 0.37 to 1.45) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 506 of 506 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-07-01: before 2.8% (13 of 465), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 506. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-01: before 2.8% (13 of 465), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 506 organisations in the signals, 465 found as buyers in the corpus (187 exact name, 247 by name inside name, 17 by key words, 14 by national id); 41 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-07-01: POLE SANTE SARTHE ET LOIR, Public hospital (centre hospitalier) with no solar-canopy call on BOAMP or TED from 2015 to 1 Jul 2025; car park over the legal size assumed, not checked (FINESS:720016724). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-entites-juridiques/)  
  **Predicted** If a French public hospital has published no solar-canopy call by 1 Jul 2025, expect its first one within 365 days (by the legal deadline of 1 Jul 2026 for car parks over 10,000 m²). Window closes 2026-07-01.  
  **Happened** 2025-07-25, 24 days later: CENTRE HOSPITALIER INTERCOMMUNAL ELBEUF LOUVIERS VEL DE REUIL, CONCESSION DE TRAVAUX VALANT AUTORISATION D'OCCUPATION DOMANIALE POUR LA CONCEPTION, LA CONSTRUCTION, L'EXPLOITATION D'OMBRIERES SOLAIRES. [BOAMP-25-84432](https://www.boamp.fr/pages/avis/?q=idweb:25-84432)
- **Saw** 2025-07-01: CH DE LOCHES, Public hospital (centre hospitalier) with no solar-canopy call on BOAMP or TED from 2015 to 1 Jul 2025; car park over the legal size assumed, not checked (FINESS:370000614). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-entites-juridiques/)  
  **Predicted** If a French public hospital has published no solar-canopy call by 1 Jul 2025, expect its first one within 365 days (by the legal deadline of 1 Jul 2026 for car parks over 10,000 m²). Window closes 2026-07-01.  
  **Happened** 2025-07-25, 24 days later: CENTRE HOSPITALIER INTERCOMMUNAL ELBEUF LOUVIERS VEL DE REUIL, CONCESSION DE TRAVAUX VALANT AUTORISATION D'OCCUPATION DOMANIALE POUR LA CONCEPTION, LA CONSTRUCTION, L'EXPLOITATION D'OMBRIERES SOLAIRES. [BOAMP-25-84432](https://www.boamp.fr/pages/avis/?q=idweb:25-84432)
- **Saw** 2025-07-01: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, Public hospital (regional/university hospital) with no solar-canopy call on BOAMP or TED from 2015 to 1 Jul 2025; car park over the legal size assumed, not checked (FINESS:750712184). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-entites-juridiques/)  
  **Predicted** If a French public hospital has published no solar-canopy call by 1 Jul 2025, expect its first one within 365 days (by the legal deadline of 1 Jul 2026 for car parks over 10,000 m²). Window closes 2026-07-01.  
  **Happened** 2025-12-21, 173 days later: Assistance Publique Hôpitaux de Paris, Conception-réalisation pour la mise en œuvre d’une production photovoltaïque de type ombrières sur un parking à reconfigurer sur l’hôpital Louis Mourier. [BOAMP-25-140629](https://www.boamp.fr/pages/avis/?q=idweb:25-140629)
- **Saw** 2025-07-01: CH SAINT AMAND MONTROND, Public hospital (centre hospitalier) with no solar-canopy call on BOAMP or TED from 2015 to 1 Jul 2025; car park over the legal size assumed, not checked (FINESS:180000069). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-entites-juridiques/)  
  **Predicted** If a French public hospital has published no solar-canopy call by 1 Jul 2025, expect its first one within 365 days (by the legal deadline of 1 Jul 2026 for car parks over 10,000 m²). Window closes 2026-07-01.  
  **Happened** 2025-07-25, 24 days later: CENTRE HOSPITALIER INTERCOMMUNAL ELBEUF LOUVIERS VEL DE REUIL, CONCESSION DE TRAVAUX VALANT AUTORISATION D'OCCUPATION DOMANIALE POUR LA CONCEPTION, LA CONSTRUCTION, L'EXPLOITATION D'OMBRIERES SOLAIRES. [BOAMP-25-84432](https://www.boamp.fr/pages/avis/?q=idweb:25-84432)
- **Saw** 2025-07-01: CHU  DE  LIMOGES, Public hospital (regional/university hospital) with no solar-canopy call on BOAMP or TED from 2015 to 1 Jul 2025; car park over the legal size assumed, not checked (FINESS:870000015). [source](https://www.data.gouv.fr/datasets/finess-extraction-des-entites-juridiques/)  
  **Predicted** If a French public hospital has published no solar-canopy call by 1 Jul 2025, expect its first one within 365 days (by the legal deadline of 1 Jul 2026 for car parks over 10,000 m²). Window closes 2026-07-01.  
  **Happened** 2026-06-05, 339 days later: CHU de Limoges, en tant qu'établissement support du GHT du Limousin, Installation d'ombrières photovoltaïques du Centre Hospitalier Esquirol à Limoges. [BOAMP-26-55461](https://www.boamp.fr/pages/avis/?q=idweb:26-55461)

Signals with no tender (false alarms): 2025-07-01 CH PUBLIC HAUTEVILLE (FINESS:010007987); 2025-07-01 CH DU CHINONAIS (FINESS:370000606); 2025-07-01 HOPITAUX DE LANNEMEZAN (FINESS:650780174).
Tenders with no signal (misses): [ted:824178-2026](https://ted.europa.eu/en/notice/-/detail/824178-2026) 2026-11-26; [BOAMP-26-114159](https://www.boamp.fr/pages/avis/?q=idweb:26-114159) 2026-11-26; [BOAMP-26-114687](https://www.boamp.fr/pages/avis/?q=idweb:26-114687) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-04-23 to 2026-11-26; plus lab/corpus_extra/w4-law-fr-boamp-ombriere.jsonl (1525 tenders). Thresholds: lab/bench.py, top of file.
