# PARTIAL: TED next-notice field (day, month or quarter stated), sector construction (same 8-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.15 to 1.69) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1147 in the file, 669 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 191 of 669 (95% interval 25% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 29%; n=669) |
| Baseline 2: matched organisations without the signal | 6.5% (1573 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.40 (95% interval 1.15 to 1.69) |
| Lift over matched organisations | 4.38 (95% interval 3.21 to 5.98) |
| Lead time (signal to tender) | median 1161.0 days; middle half 558.0 to 1435.0; 100% at least 30 days ahead (n=191) |
| Real tenders in scope | 91494; caught 456 (0.5%); missed 91038 |
| Of those in Viran's dataset | 312 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 714 | 20% (142) | 0.3% (311 of 91494) | 1.24 |
| balanced | 90 | 669 | 29% (191) | 0.5% (456 of 91494) | 1.40 |
| wide | 270 | 537 | 41% (218) | 0.8% (741 of 91494) | 1.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 669 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 25% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.15 to 1.69) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.38 (95% interval 3.21 to 5.98) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1161.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-28: before 29% (134 of 468), after 28% (57 of 201)

## Leakage
- Signals with any linked tender: 301. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1147.

## Out of time
- cut 2022-06-28: before 29% (134 of 468), after 28% (57 of 201). Holds.

## Organisations
- 659 organisations in the signals, 659 found as buyers in the corpus (451 exact name, 0 by name inside name, 0 by key words, 208 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-04: Metz Métropole, Travaux d'aménagement sur le réseaux d'eaux pluviales | Estimated timing for further notices: Mai 2024. | parsed window 2024-05-01..2024-05-31 (month) (278221-2021). [source](https://ted.europa.eu/en/notice/-/detail/278221-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-08-08, 1161 days later: Metz Métropole, Mise en oeuvre de la ligne METTIS C : aménagements urbains et VRD. [ted:476848-2024](https://ted.europa.eu/en/notice/-/detail/476848-2024)
- **Saw** 2021-07-23: Conseil Général de la Loire, Missions de conseil architectural | Estimated timing for further notices: Juillet 2025. | parsed window 2025-07-01..2025-07-31 (month) (374812-2021). [source](https://ted.europa.eu/en/notice/-/detail/374812-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-06-27, 1435 days later: Département de la Loire, Missions de conseils en architecture, paysages et végétaux. [ted:415506-2025](https://ted.europa.eu/en/notice/-/detail/415506-2025)
- **Saw** 2021-09-10: Partenord Habitat, Accord Cadre De Prestations D'Audits Des Entretiens Des Installations De Plomberie, Chauffage, Vmc Et Aux Missions De Conseil, Expertise Et Suivi De P | Estimated timing for further notices: Janvier 2023, Janvier 2024, Janvier 2025, selon reconduction ou non du marché | parsed window 2023-01-01..202 (458019-2021). [source](https://ted.europa.eu/en/notice/-/detail/458019-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2023-04-16.  
  **Happened** 2023-03-15, 551 days later: Partenord Habitat, Accords cadres multi-attributaires à bons de commande relatifs aux prestations de repérage d'amiante, de diagnostic plomb et autres services associés sur le patrimoine bâti de Partenord Habitat. [ted:155489-2023](https://ted.europa.eu/en/notice/-/detail/155489-2023)
- **Saw** 2021-11-12: Landeshauptstadt München, Baureferat, Stadtgebiet München Nord, Unterhalt, Markierungsarbeiten, Weißmarkierung, Teil A; Vergabe-Nr.: T29c271521 | Estimated timing for further notices: 4. Quartal 2022 | parsed window 2022-10-01..2022-12-31 (quarter) (575872-2021). [source](https://ted.europa.eu/en/notice/-/detail/575872-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-09-14, 306 days later: Landeshauptstadt München, Baureferat, Markierungsarbeiten, Weißmarkierung. [ted:499810-2022](https://ted.europa.eu/en/notice/-/detail/499810-2022)
- **Saw** 2022-01-18: metropole europeenne de lille, réalisation d'études techniques et environnementales et élaboration de dossiers réglementaires pour la direction des déchets ménagers de la Métropole  | Estimated timing for further notices: si renouvelé, en Janvier 2026 | parsed window 2026-01-01..2026-01-31 (month) (26825-2022). [source](https://ted.europa.eu/en/notice/-/detail/26825-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2026-03-09, 1511 days later: Métropole européenne de Lille, Accord-cadre à bons de commande relatif aux missions d’assistance et d’accompagnement à la maîtrise d’ouvrage pour l’intégration de la gestion durable des eaux pluviales dans les projets d’aménagements métropolitains. [ted:161868-2026](https://ted.europa.eu/en/notice/-/detail/161868-2026)

Signals with no tender (false alarms): 2023-01-20 communauté de Communes flandre lys (40538-2023); 2021-05-19 Transport Infrastructure Ireland (TII) (250163-2021); 2022-02-14 collectivité de Saint Martin (79930-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824710-2026](https://ted.europa.eu/en/notice/-/detail/824710-2026) 2026-11-27; [ted:824803-2026](https://ted.europa.eu/en/notice/-/detail/824803-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
