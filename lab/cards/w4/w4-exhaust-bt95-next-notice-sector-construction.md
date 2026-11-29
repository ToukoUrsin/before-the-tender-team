# PARTIAL: TED next-notice field, sector construction

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.10 (95% interval 1.01 to 1.19) over a baseline of 35%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3568 in the file, 2137 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 814 of 2137 (95% interval 36% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 38%; n=2137) |
| Baseline 2: matched organisations without the signal | 21% (2525 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.10 (95% interval 1.01 to 1.19) |
| Lift over matched organisations | 1.81 (95% interval 1.64 to 2.00) |
| Lead time (signal to tender) | median 1322.0 days; middle half 797.2 to 1443.0; 100% at least 30 days ahead (n=814) |
| Real tenders in scope | 171893; caught 2140 (1.2%); missed 169753 |
| Of those in Viran's dataset | 783 in scope, 5 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2255 | 30% (678) | 0.9% (1517 of 171893) | 1.06 |
| balanced | 90 | 2137 | 38% (814) | 1.2% (2140 of 171893) | 1.10 |
| wide | 270 | 1512 | 50% (756) | 2.1% (3567 of 171893) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2137 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 36% to 40% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 1.01 to 1.19) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.81 (95% interval 1.64 to 2.00) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1322.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-04: before 38% (564 of 1496), after 39% (250 of 641)

## Leakage
- Signals with any linked tender: 1167. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3568.

## Out of time
- cut 2022-07-04: before 38% (564 of 1496), after 39% (250 of 641). Holds.

## Organisations
- 1675 organisations in the signals, 1675 found as buyers in the corpus (1182 exact name, 2 by name inside name, 0 by key words, 491 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-03: Iarnród Eireann-Irish Rail, Qualification System for Asset Inspection Services | Estimated timing for further notices: 2023 | parsed window 2023-01-01..2023-12-31 (year) (56841-2021). [source](https://ted.europa.eu/en/notice/-/detail/56841-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-09-30.  
  **Happened** 2023-04-11, 797 days later: Iarnród Eireann-Irish Rail, Qualification System for Structural Investigation Works for €50K to €1m. [ted:217744-2023](https://ted.europa.eu/en/notice/-/detail/217744-2023)
- **Saw** 2021-03-30: Grand Paris Seine Ouest, Contrôle des réseaux d'assainissement | Estimated timing for further notices: Le marché sera renouvelé dans quatre ans. | parsed window 2024-12-30..2025-06-30 (relative) (157605-2021). [source](https://ted.europa.eu/en/notice/-/detail/157605-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-06-29.  
  **Happened** 2025-03-12, 1443 days later: Etablissement Public Territorial Grand Paris Seine Ouest, Prestations de contrôle des réseaux d?assainissement devant être réalisées dans le cadre de projets d?infrastructure et de réseaux. [ted:159883-2025](https://ted.europa.eu/en/notice/-/detail/159883-2025)
- **Saw** 2021-11-03: sded 52, travaux neufs sur les réseaux d'éclairage public secteur Amance | Estimated timing for further notices: printemps 2025 | parsed window 2025-03-01..2025-05-31 (season) (560535-2021). [source](https://ted.europa.eu/en/notice/-/detail/560535-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-07-14.  
  **Happened** 2025-06-16, 1321 days later: SDED 52, Travaux neufs sur les réseaux d'éclairage public 2026 - 2029. [ted:384933-2025](https://ted.europa.eu/en/notice/-/detail/384933-2025)
- **Saw** 2022-03-25: ville de Levallois, pose, Depose, Maintenance Et Stockage Des Décors De Noël De La Ville De Levallois | Estimated timing for further notices: une nouvelle procédure sera lancée au plus tard dans le courant du 2ème trimestre 2026 | parsed window 2026-04-01..2026-06-30 (quarter) (157169-2022). [source](https://ted.europa.eu/en/notice/-/detail/157169-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-05-26, 1523 days later: Ville de Levallois, CONTRÔLES PÉRIODIQUES RÉGLEMENTAIRES DES INSTALLATIONS ET DES ÉQUIPEMENTS TECHNIQUES SITUÉS DANS LES BÂTIMENTS MUNICIPAUX DE LA VILLE ET DU CCAS DE LEVALLOIS. [ted:356507-2026](https://ted.europa.eu/en/notice/-/detail/356507-2026)
- **Saw** 2022-11-18: Landeshauptstadt München, Baureferat, Tiefbau-, Elektro- und Seiltragwerksarbeiten | Estimated timing for further notices: 4. Quartal 2023 | parsed window 2023-10-01..2023-12-31 (quarter) (639931-2022). [source](https://ted.europa.eu/en/notice/-/detail/639931-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-10-02, 318 days later: Landeshauptstadt München, Baureferat, Sanitärarbeiten, Gas-, Wasser-, Entwässerungs- und Feuerlöschanlagen. [ted:592340-2023](https://ted.europa.eu/en/notice/-/detail/592340-2023)

Signals with no tender (false alarms): 2023-01-25 troyes Champagne Métropole (50094-2023); 2021-06-25 Commune de Saint-Germain-en-Laye (320259-2021); 2022-03-11 Office Public de l'Habitat de Seine-et-Marne (129479-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
