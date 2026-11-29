# PARTIAL: TED next-notice field, buyers in FRA

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.37 (95% interval 1.31 to 1.43) over a baseline of 18%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 25064 in the file, 14543 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 3679 of 14543 (95% interval 25% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 25%; n=14427) |
| Baseline 2: matched organisations without the signal | 8.4% (1138 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.37 (95% interval 1.31 to 1.43) |
| Lift over matched organisations | 3.02 (95% interval 2.85 to 3.21) |
| Lead time (signal to tender) | median 1389.0 days; middle half 1074.0 to 1473.5; 99% at least 30 days ahead (n=3679) |
| Real tenders in scope | 184995; caught 5877 (3.2%); missed 179118 |
| Of those in Viran's dataset | 470 in scope, 36 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 15364 | 19% (2982) | 2.3% (4248 of 184995) | 1.39 |
| balanced | 90 | 14543 | 25% (3679) | 3.2% (5877 of 184995) | 1.37 |
| wide | 270 | 10027 | 36% (3567) | 4.8% (8843 of 184995) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 14543 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 25% to 26% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 1.31 to 1.43) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.02 (95% interval 2.85 to 3.21) over a baseline of 8.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1389.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-14: before 26% (2681 of 10182), after 23% (998 of 4361)

## Leakage
- Signals with any linked tender: 5616. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 25064.

## Out of time
- cut 2022-06-14: before 26% (2681 of 10182), after 23% (998 of 4361). Holds.

## Organisations
- 6068 organisations in the signals, 6068 found as buyers in the corpus (4007 exact name, 1 by name inside name, 0 by key words, 2060 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-07: Département de Mayotte, Achat et livraison de lubrifiant marine relance lot 5 accord-cadre achat et livraison des produits lubrifiants, et autre fluides hydrauliques pour les | Estimated timing for further notices: Mai 2022. | parsed window 2022-05-01..2022-05-31 (month) (227784-2021). [source](https://ted.europa.eu/en/notice/-/detail/227784-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-08-14.  
  **Happened** 2022-07-27, 446 days later: département de Mayotte, maintenance, renouvellement, fourniture et pose du parc D'Extincteurs. [ted:408390-2022](https://ted.europa.eu/en/notice/-/detail/408390-2022)
- **Saw** 2022-01-28: département du Finistère, plantations forestières et entretien des peuplements forestiers - département du Finistère | Estimated timing for further notices: février 2026 | parsed window 2026-02-01..2026-02-28 (month) (48079-2022). [source](https://ted.europa.eu/en/notice/-/detail/48079-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-05-15.  
  **Happened** 2026-04-14, 1537 days later: Département du Finistère, Plantations forestières. [ted:251148-2026](https://ted.europa.eu/en/notice/-/detail/251148-2026)
- **Saw** 2022-09-09: Habitats de Haute-Alsace, Travaux de revêtements de sols | Estimated timing for further notices: 2ème semestre 2026 | parsed window 2026-01-01..2026-12-31 (year) (489138-2022). [source](https://ted.europa.eu/en/notice/-/detail/489138-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-09-21, 1473 days later: Habitats de Haute-Alsace, Construction d'un bâtiment de 12 logements locatifs sociaux, rue du Blauen à Village-Neuf. [ted:648800-2026](https://ted.europa.eu/en/notice/-/detail/648800-2026)
- **Saw** 2022-09-20: Toulon Habitat Méditerranée - OPH de le Métropole Toulon Provence Méditerranée, Service d'assurance risques statutaires du personnel affilié à la CNRACL de Toulon Habitat Méditerranée | Estimated timing for further notices: 2ème semestre 2026 | parsed window 2026-01-01..2026-12-31 (year) (512400-2022). [source](https://ted.europa.eu/en/notice/-/detail/512400-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-07-10, 1389 days later: Toulon Habitat Méditerranée, Assurance risques statutaires du personnel affilié à la CNRACL. [ted:477472-2026](https://ted.europa.eu/en/notice/-/detail/477472-2026)
- **Saw** 2023-02-13: Habitat 77 - Office public de l'habitat de Seine-et-Marne, Prestations de dépannage des installations individuelles de production et de distribution de chaleur et des installations de ventilation des résidence | Estimated timing for further notices: Printemps 2026 | parsed window 2026-03-01..2026-05-31 (season) (89855-2023). [source](https://ted.europa.eu/en/notice/-/detail/89855-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-01-22, 1074 days later: Habitat 77, MARCHE D’EXPLOITATION DES INSTALLATIONS DE PRODUCTION ET DE DISTRIBUTION DE CHAUFFAGE ET D’EAU CHAUDE SANITAIRE COLLECTIVES ET DE VENTILATION MECANIQUE CONTRÔLEE (VMC) _ 5 LOTS. [ted:47249-2026](https://ted.europa.eu/en/notice/-/detail/47249-2026)

Signals with no tender (false alarms): 2023-01-30 syndicat mixte Val d'oise Numérique (60617-2023); 2021-06-21 Ville de Carros (310545-2021); 2022-02-09 centre hospitalier regional unvt (70775-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824628-2026](https://ted.europa.eu/en/notice/-/detail/824628-2026) 2026-11-27; [ted:824757-2026](https://ted.europa.eu/en/notice/-/detail/824757-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
