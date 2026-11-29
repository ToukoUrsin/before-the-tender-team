# PARTIAL: France (Brittany): council approves the programme or final design of a project

**Idea.** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days.
**Rule.** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Mégalis Bretagne open data, SCDL "Délibérations" (data.gouv.fr dataset 60645c94e2bfd21cdc16c0be), licence ouverte

**Verdict: PARTIAL.** fails: hit rate (9.5%, 95% interval 6.7% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.81 (95% interval 1.01 to 3.24) over a baseline of 5.2%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 505 in the file, 305 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.5%: 29 of 305 (95% interval 6.7% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.2% (organisation level; after the signal: 9.5%; n=305) |
| Baseline 2: matched organisations without the signal | 0.4% (354 control organisations) |
| Same organisations, same length of time just before the signal | 8.5% |
| Lift over random days | 1.81 (95% interval 1.01 to 3.24) |
| Lift over matched organisations | 17.35 (95% interval 3.73 to 80.77) |
| Lead time (signal to tender) | median 52.0 days; middle half 26.0 to 129.0; 69% at least 30 days ahead (n=29) |
| Real tenders in scope | 4198; caught 57 (1.4%); missed 4141 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 360 | 8.3% (30) | 1.1% (45 of 4198) | 3.36 |
| balanced | 365 | 305 | 9.5% (29) | 1.4% (57 of 4198) | 1.81 |
| wide | 540 | 262 | 9.2% (24) | 1.5% (61 of 4198) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 305 scoreable signals (need 30)
- FAIL **hit rate**: 9.5%, 95% interval 6.7% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.81 (95% interval 1.01 to 3.24) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.35 (95% interval 3.73 to 80.77) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 7.9% (17 of 214), after 13% (12 of 91)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (6.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-28: before 7.9% (17 of 214), after 13% (12 of 91). Holds.

## Organisations
- 261 organisations in the signals, 186 found as buyers in the corpus (66 exact name, 11 by name inside name, 10 by key words, 99 by national id); 75 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-16: COMMUNAUTE D'AGGLOMERATION DE MORLAIX COMMUNAUTE, Concours de maîtrise duvre pour la réhabilitation et lextension du rez-de-chaussée du 17 rue de Paris à Morlaix en vue dun Ti Ar Vro (Maison de la langue et de la culture Bretonne). [source](https://data.megalis.bretagne.bzh/OpenData/242900835/Deliberation/2023/513779/95783383970064b1a28a6ef381a89e11657427c31ad78b8f35404ff63768d1d9.pdf)  
  **Predicted** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days. Window closes 2024-11-15.  
  **Happened** 2023-12-12, 26 days later: Morlaix Communauté, Maîtrise d'oeuvre pour la réhabilitation et l'extension du bâtiment sis au 17, rue de Paris à Morlaix en vue d'une maison de la culture et de la langue bretonnes. [boamp:23-172663](https://www.boamp.fr/pages/avis/?q=idweb:23-172663)
- **Saw** 2024-02-05: LORIENT AGGLOMERATION, MODERNISATION DU PARC DES EXPOSITIONS APPROBATION DU PROGRAMME. [source](https://data.megalis.bretagne.bzh/OpenData/200042174/Deliberation/2024/564643/468b44c8f0ee63efe3d3030476d6e9c09017796c94f5b1c616fd9678405005ed.pdf)  
  **Predicted** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days. Window closes 2025-02-04.  
  **Happened** 2024-03-28, 52 days later: LORIENT AGGLOMERATION, Maîtrise d'œuvre pour la modernisation du Parc des Expositions à Lanester - phase candidature. [boamp:24-36174](https://www.boamp.fr/pages/avis/?q=idweb:24-36174)
- **Saw** 2025-02-03: LORIENT AGGLOMERATION, COMMUNE DE LARMOR PLAGE PORT DE KERNEVEL AMENAGEMENT DU BASSIN D HONNEUR VALIDATION DU PROGRAMME. [source](https://data.megalis.bretagne.bzh/OpenData/200042174/Deliberation/2025/792357/284fee0d4d23184bf4a76272472a0a186068523683a5c1f931e713de6bee8369.pdf)  
  **Predicted** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days. Window closes 2026-02-03.  
  **Happened** 2025-02-14, 11 days later: LORIENT AGGLOMERATION, Réaménagement du Bassin d?Honneur ? Port du Kernevel (Larmor-Plage 56). [boamp:25-17742](https://www.boamp.fr/pages/avis/?q=idweb:25-17742)
- **Saw** 2025-07-11: MONTFORT COMMUNAUTE, Réhabilitation dune friche commerciale en bureaux et recyclerie   Approbation de lAvant-Projet Définitif (APD) et fixation du forfait définitif de rémunération de la maîtrise duvre. [source](https://data.megalis.bretagne.bzh/OpenData/243500550/Deliberation/2025/907844/9debcca77ffd79bae64fab320cd6792859061bce024e076cea989b37b518524d.pdf)  
  **Predicted** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days. Window closes 2026-07-11.  
  **Happened** 2026-02-12, 216 days later: MONTFORT COMMUNAUTE, Réhabilitation d'une friche commerciale en bureaux et recyclerie à Montfort-Sur-Meu. [boamp:26-15170](https://www.boamp.fr/pages/avis/?q=idweb:26-15170)
- **Saw** 2025-10-17: COMMUNE DE CAMPENEAC, DEL_2025_071_Approbation de la phase APD du projet de construction dun Club house à destination de lassociation sportive A.CA.. [source](https://data.megalis.bretagne.bzh/OpenData/215600321/Deliberation/2025/952209/c8180000866b75dd1afb8354754a8210a8f24f2aa1e06f35d167346ec814d842.pdf)  
  **Predicted** If a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project (BOAMP or TED) within 365 days. Window closes 2026-10-17.  
  **Happened** 2026-02-23, 129 days later: COMMUNE DE CAMPENEAC, Construction d’un club-house. [boamp:26-18692](https://www.boamp.fr/pages/avis/?q=idweb:26-18692)

Signals with no tender (false alarms): 2023-05-17 SYNDICAT SCOLAIRE DU PAYS DE JOSSELIN; 2024-02-23 COMMUNE DE LE MENE; 2024-12-20 COMMUNE DE COMBOURG.
Tenders with no signal (misses): [ted:824931-2026](https://ted.europa.eu/en/notice/-/detail/824931-2026) 2026-11-27; [boamp:26-115407](https://www.boamp.fr/pages/avis/?q=idweb:26-115407) 2026-11-27; [boamp:26-115473](https://www.boamp.fr/pages/avis/?q=idweb:26-115473) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4dt-frnl-boamp-bretagne.jsonl (46971 tenders). Thresholds: lab/bench.py, top of file.
