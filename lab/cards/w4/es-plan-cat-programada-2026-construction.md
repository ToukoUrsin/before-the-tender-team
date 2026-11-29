# PARTIAL: Spain (Catalonia): planned works contracts of the Generalitat for 2026

**Idea.** The Catalan government publishes each year the list of contracts its departments and public bodies plan to tender, with the planned quarter; the tenders then appear on the Catalan procurement platform.
**Rule.** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Contractació programada de la Generalitat de Catalunya i el seu sector públic (open data, Socrata dataset u9d7-egbx)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (98 of 213 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.98 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (34% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2026-02-20: before 12% (112 of 918), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 918 in the file, 918 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 112 of 918 (95% interval 10% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 97%; n=912) |
| Baseline 2: matched organisations without the signal | 94% (288 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 0.99 (95% interval 0.98 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.01 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 98 of 213 codes ever seen in a notice |
| Lead time (signal to tender) | median 66.5 days; middle half 34.8 to 125.2; 79% at least 30 days ahead (n=112) |
| Real tenders in scope | 4994; caught 101 (2.0%); missed 4893 |
| Of those in Viran's dataset | 23 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 918 | 7.6% (70) | 1.2% (62 of 4994) | 0.99 |
| balanced | 180 | 918 | 12% (112) | 2.0% (101 of 4994) | 0.99 |
| wide | 270 | 918 | 15% (138) | 2.7% (133 of 4994) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 918 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 14% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 98 of 213 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.98 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 34% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.5 days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-20: before 12% (112 of 918), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 213. Tender on or before the signal (and none after): 72. Same procedure as the signal: 0. Share not ahead: 34%.
- Hits inside 7 days: 3 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 213; already in a notice on or before the signal date: 98; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-02-20: before 12% (112 of 918), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 81 organisations in the signals, 78 found as buyers in the corpus (72 exact name, 0 by name inside name, 6 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-20: Infraestructures de la Generalitat de Catalunya, SAU, Execució de les obres Condicionament del pas de Comiols a la L-512 del PK 1+250 al 7+460 (Vall-Llebrera). Artesa de Segre . Clau: A L-02134.1.F1. | Obres | Obert | VEC 17,731,000 € (CATPLAN2026-7MWJ-39ZEKQZG). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-7mwj-39ze_kqzg')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-04-27, 66 days later: Infraestructures de la Generalitat de Catalunya, SAU, Execució de les obres. Condicionament del pas de Comiols a l’L-512 del PK 1+250 al 7+460 (Vall-llebrera). Artesa de Segre. Clau: AL-02134.1.F1. [pscp:704b9da4-e8c6-4174-ac93-004607ef0805_0](https://contractaciopublica.cat/ca/detall-publicacio/704b9da4-e8c6-4174-ac93-004607ef0805/300867126)
- **Saw** 2026-02-20: Forestal Catalana, SA, PPP Sant LLorenç de Munt: Camí Turó de la Baga | Obres | Obert | VEC 60,000 € (CATPLAN2026-XX98YM3BYF7G). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-xx98.ym3b_yf7g')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-03-26, 34 days later: Forestal Catalana, SA, PPP Sant Llorenç de Munt: Camí Turó de la Baga. [pscp:600013d7-e1f2-48e5-9aeb-2e256017be02](https://contractaciopublica.cat/ca/detall-publicacio/600013d7-e1f2-48e5-9aeb-2e256017be02/300747236)
- **Saw** 2026-02-20: Departament d'Interior i Seguretat Pública, Obres d’ampliació del Parc del GROS al Complex Central de Bombers de Bellaterra DGPEIS | Obres | Obert | VEC 176,145 € (CATPLAN2026-8SWEAEZRN9D2). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-8swe~aezr_n9d2')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-06-25, 125 days later: Departament d'Interior i Seguretat Pública, Obres d'ampliació del Parc del GROS, al CCBB de la DGPEIS. [pscp:3c07f358-262d-4471-a59d-682fae3c7cc2](https://contractaciopublica.cat/ca/detall-publicacio/3c07f358-262d-4471-a59d-682fae3c7cc2/300876734)
- **Saw** 2026-02-20: Departament de Drets Socials i Inclusió, Obres per la substitució de màquines de climatització a diverses residències per a gent gran de la Conca de Barberà a Montblanc (Lot 2) | Obres | Obert | VEC 179,562 € (CATPLAN2026-GJXGJPGM582M). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-gjxg~jpgm.582m')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-03-10, 18 days later: Departament de Drets Socials i Inclusió, Obres per la substitució de màquines de climatització en la residència de gent gran Jaume I a L'Espluga de Francolí (Lot 1) i en la residència de gent gran de la Conca de Barberà a Montblanc (Lot 2) (BE-2026-118). [pscp:0e384c72-1bfb-4500-aa0a-237687bf65dc_973116](https://contractaciopublica.cat/ca/detall-publicacio/0e384c72-1bfb-4500-aa0a-237687bf65dc/300895540)
- **Saw** 2026-02-20: Agència de l'Habitatge de Catalunya, Construcció de balcons, terrasses i instal.lacions, fase 26 BADIA del Vallès. Manxa 7 | Obres | Obert | VEC 1,123,494 € (CATPLAN2026-FYA75NIFU7WX). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-fya7_5nif_u7wx')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-07-17, 147 days later: Agència de l'Habitatge de Catalunya, AHC-2027-2 Construcció de balcons, terrasses i instal·lacions BADIA. [pscp:cd021169-156d-4d3c-8e33-d331e869a3d2_1084639](https://contractaciopublica.cat/ca/detall-publicacio/cd021169-156d-4d3c-8e33-d331e869a3d2/300923732)

Signals with no tender (false alarms): 2026-02-20 Actius de Muntanya, SA (CATPLAN2026-U629844Y4TR9); 2026-02-20 Departament d'Educació i Formació Professional (CATPLAN2026-9XAU-SHTXPVKI); 2026-02-20 Infraestructures de la Generalitat de Catalunya, SAU (CATPLAN2026-MA5GW7CK-7XJY).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:825323-2026](https://ted.europa.eu/en/notice/-/detail/825323-2026) 2026-11-27; [ted:826086-2026](https://ted.europa.eu/en/notice/-/detail/826086-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4pe-es-cat-pscp.jsonl (16021 tenders). Thresholds: lab/bench.py, top of file.
