# PROVEN: France (Brittany): council decision to launch a procurement

**Idea.** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days.
**Rule.** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Mégalis Bretagne open data, SCDL "Délibérations" (data.gouv.fr dataset 60645c94e2bfd21cdc16c0be), licence ouverte

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 694 in the file, 413 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 81 of 413 (95% interval 16% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.3% (organisation level; after the signal: 20%; n=413) |
| Baseline 2: matched organisations without the signal | 1.5% (335 control organisations) |
| Same organisations, same length of time just before the signal | 7.3% |
| Lift over random days | 4.44 (95% interval 2.73 to 7.23) |
| Lift over matched organisations | 12.16 (95% interval 5.60 to 26.43) |
| Lead time (signal to tender) | median 31.0 days; middle half 9.0 to 82.0; 52% at least 30 days ahead (n=81) |
| Real tenders in scope | 2348; caught 149 (6.3%); missed 2199 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 480 | 17% (83) | 5.7% (133 of 2348) | 6.70 |
| balanced | 365 | 413 | 20% (81) | 6.3% (149 of 2348) | 4.44 |
| wide | 540 | 336 | 22% (73) | 6.9% (162 of 2348) | 3.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 413 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 16% to 24% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.44 (95% interval 2.73 to 7.23) over a baseline of 4.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.16 (95% interval 5.60 to 26.43) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-18: before 20% (58 of 289), after 19% (23 of 124)

## Leakage
- Signals with any linked tender: 103. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 16 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-18: before 20% (58 of 289), after 19% (23 of 124). Holds.

## Organisations
- 275 organisations in the signals, 191 found as buyers in the corpus (58 exact name, 11 by name inside name, 16 by key words, 106 by national id); 84 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-02: COMMUNE DE CARNAC, Délibération n°2024-044 - Projets d'équipements sportifs du Ménec - Lancement du concours Maîtrise d'Oeuvre. [source](https://data.megalis.bretagne.bzh/OpenData/215600347/Deliberation/2024/604192/66684ec88d7d1714008c3c6407df38f34ec8b9a72b56004aff28c09b97e93eb8.pdf)  
  **Predicted** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days. Window closes 2025-04-02.  
  **Happened** 2024-05-03, 31 days later: COMMUNE DE CARNAC, Concours restreint de maîtrise d'oeuvre pour la rénovation-extension du bâtiment tribunes du complexe sportif du Ménec. [boamp:24-52145](https://www.boamp.fr/pages/avis/?q=idweb:24-52145)
- **Saw** 2024-07-04: SYNDICAT MIXTE DE TRAITEMENT DE TRI DE RECYCLAGE D'ELIMINATION DES DECHETS OUEST D'ARMOR, TRANSPORT ET TRAITEMENT DASRI - LANCEMENT CONSULTATION. [source](https://data.megalis.bretagne.bzh/OpenData/252203161/Deliberation/2024/674135/94756fbc4ba5cf2c938d1612aa6e6eb2932b0c3d3f08b68873853f4037ed58f2.pdf)  
  **Predicted** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days. Window closes 2025-07-04.  
  **Happened** 2024-09-24, 82 days later: SMITRED OUEST D'ARMOR, Transport et traitement des DASRI
Lot 1 : DASRI banalisables
Lot 2 : DASRI exclus de la banalisation. [ted:572486-2024](https://ted.europa.eu/en/notice/-/detail/572486-2024)
- **Saw** 2024-12-30: CA GOLFE DU MORBIHAN - VANNES AGGLOMERATION, 25- Fourniture, installation et maintenance dun système de contrôle daccès en déchèteries de Golfe du Morbihan - Vannes agglomération - Marché N° 2024-151 - Lancement du marché. [source](https://data.megalis.bretagne.bzh/OpenData/200067932/Deliberation/2024/777044/082f5ce61090aeca0b778980cb6c6778db3a6b0428f9b31d1783976d605096a3.pdf)  
  **Predicted** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days. Window closes 2025-12-30.  
  **Happened** 2025-01-08, 9 days later: GMVA 56, Fourniture, installation et maintenance d'un système de contrôle d'accès en déchèteries de Golfe du Morbihan - Vannes agglomération. [ted:9580-2025](https://ted.europa.eu/en/notice/-/detail/9580-2025)
- **Saw** 2025-04-01: CA GOLFE DU MORBIHAN - VANNES AGGLOMERATION, 9	Prestations dinspections télévisuelles, dessais détanchéité, dessais de compactage, de prestations de contrôle des branchements et de réseaux dassainissement  lancement du marché. [source](https://data.megalis.bretagne.bzh/OpenData/200067932/Deliberation/2025/832471/e6b56f7e323b49b20ce6ee6279d316fa6bd8112a6f58309f0265b67997697991.pdf)  
  **Predicted** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days. Window closes 2026-04-01.  
  **Happened** 2025-09-10, 162 days later: GMVA56, Prestations d'inspections télévisuelles, d'essais d'étanchéité, d'essais de compactage, de contrôles des branchements et de contrôle à la fumée des réseaux d'eaux d'assainissement. [ted:592051-2025](https://ted.europa.eu/en/notice/-/detail/592051-2025)
- **Saw** 2025-09-29: SM EAU DU PAYS DE SAINT-MALO, NOUVELLE USINE DE PLERGUER 2 - VALIDATION PROJET ET LANCEMENT CONSULTATION. [source](https://data.megalis.bretagne.bzh/OpenData/253502918/Deliberation/2025/938508/763bf919823c451430d43293df5f94da24b12d0d4d99477c62497f82107c3746.pdf)  
  **Predicted** If a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object (BOAMP or TED) within 365 days. Window closes 2026-09-29.  
  **Happened** 2025-10-02, 3 days later: EAU DU PAYS DE SAINT MALO (SMPEPCE), Construction de l'Usine de potabilisation de Beaufort II à Plerguer (35) - 24 000 m3/j. [ted:643870-2025](https://ted.europa.eu/en/notice/-/detail/643870-2025)

Signals with no tender (false alarms): 2024-12-13 SEM ENERGIES 22; 2024-03-13 COMMUNE DE GOUEZEC; 2025-02-27 COMMUNE DE CHANTEPIE.
Tenders with no signal (misses): [boamp:26-115451](https://www.boamp.fr/pages/avis/?q=idweb:26-115451) 2026-11-27; [ted:820600-2026](https://ted.europa.eu/en/notice/-/detail/820600-2026) 2026-11-26; [ted:821240-2026](https://ted.europa.eu/en/notice/-/detail/821240-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-boamp-bretagne.jsonl (46971 tenders). Thresholds: lab/bench.py, top of file.
