# PARTIAL: Spain (Catalonia): planned contracts of the Generalitat for 2026

**Idea.** The Catalan government publishes each year the list of contracts its departments and public bodies plan to tender, with the planned quarter; the tenders then appear on the Catalan procurement platform.
**Rule.** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Contractació programada de la Generalitat de Catalunya i el seu sector públic (open data, Socrata dataset u9d7-egbx)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (945 of 1754 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 96%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (31% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2026-02-20: before 11% (865 of 7676), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 7676 in the file, 7676 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 865 of 7676 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 96%; n=7385) |
| Baseline 2: matched organisations without the signal | 91% (494 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.05 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 945 of 1754 codes ever seen in a notice |
| Lead time (signal to tender) | median 69.0 days; middle half 31.0 to 115.0; 76% at least 30 days ahead (n=865) |
| Real tenders in scope | 6971; caught 865 (12%); missed 6106 |
| Of those in Viran's dataset | 28 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 7676 | 7.0% (541) | 7.1% (493 of 6971) | 0.98 |
| balanced | 180 | 7676 | 11% (865) | 12% (865 of 6971) | 1.00 |
| wide | 270 | 7676 | 15% (1168) | 18% (1275 of 6971) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7676 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 11% to 12% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 945 of 1754 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 31% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-20: before 11% (865 of 7676), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1754. Tender on or before the signal (and none after): 547. Same procedure as the signal: 0. Share not ahead: 31%.
- Hits inside 7 days: 57 (6.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1754; already in a notice on or before the signal date: 945; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-02-20: before 11% (865 of 7676), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 190 organisations in the signals, 179 found as buyers in the corpus (166 exact name, 6 by name inside name, 7 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-20: Agència de Residus de Catalunya, Gestió de la comunitat de TheSwitchers | Serveis | Obert | VEC 80,000 € (CATPLAN2026-RWH3366VKES5). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-rwh3_366v~kes5')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-04-30, 69 days later: Agència de Residus de Catalunya, Assistència tècnica gestió Comunitat TheSwitchers. [pscp:611f3485-1459-4599-bf7b-5aeb9036dd42_1014558](https://contractaciopublica.cat/ca/detall-publicacio/611f3485-1459-4599-bf7b-5aeb9036dd42/300872857)
- **Saw** 2026-02-20: Institut Català de la Salut (ICS), Subministrament agregat de material fungible pel sistema de perfusió | Subministraments | Obert | VEC 482,700 € (CATPLAN2026-9KNUBT9CPZKD). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-9knu_bt9c.pzkd')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-03-23, 31 days later: Institut Català de la Salut (ICS), 1101466954: de material fungible pel sistema de perfusió. [pscp:e0310600-0c98-4e7c-bc27-6e26df52ad62](https://contractaciopublica.cat/ca/detall-publicacio/e0310600-0c98-4e7c-bc27-6e26df52ad62/300785323)
- **Saw** 2026-02-20: Ferrocarrils de la Generalitat de Catalunya, Servei de vigilants amb gossos especialitzats per a detecció d'explosius | Serveis | Obert | VEC 76,364 € (CATPLAN2026-TQUMMIS6-K6PA). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-tqum~mis6-k6pa')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-06-15, 115 days later: Ferrocarrils de la Generalitat de Catalunya, Servei de revisió amb gossos especialitzats en detecció d'explosius a les estacions i dependències de Ferrocarrils de la Generalitat de Catalunya (ref. POS74/26). [pscp:475b2679-d61f-484d-a02f-22909514a95d](https://contractaciopublica.cat/ca/detall-publicacio/475b2679-d61f-484d-a02f-22909514a95d/300839877)
- **Saw** 2026-02-20: Centres educatius Barcelona ciutat - Consorci d'Educació de Barcelona, Servei alimentació i monitoratge Escola Parc de la Ciutadella | Serveis | Obert | VEC 1,600,000 € (CATPLAN2026-ZTBCVQSKKRKF). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-ztbc_vqsk_krkf')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-03-02, 10 days later: Centres educatius Barcelona ciutat - Consorci d'Educació de Barcelona, 08001601-2026-001_Servei d’alimentació i monitoratge del temps educatiu de migdia de l’Escola Parc de la Ciutadella. [pscp:77044a9f-4fe4-45dc-8801-277b1d59b410](https://contractaciopublica.cat/ca/detall-publicacio/77044a9f-4fe4-45dc-8801-277b1d59b410/300802866)
- **Saw** 2026-02-20: Consorci Museu Nacional d'Art de Catalunya, Embalatge, transport i correus de l'exposició Jujol | Serveis | Obert | VEC 240,000 € (CATPLAN2026-5TS6RXFB8U8G). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-5ts6~rxfb~8u8g')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-07-20, 150 days later: Consorci Museu Nacional d'Art de Catalunya, SERVEIS D’EMBALATGE/DESEMBALATGE, SUBMINISTRAMENT EMBALATGES, TRANSPORT D’OBRES I GESTIÓ DE CORREUS PER A LA PRESENTACIÓ AL MUSEU NACIONAL D’ART DE CATALUNYA DE L’EXPOSICIÓ “JUJOL. UNA ARQUITECTURA EN OBRES” (CONCENTRACIÓ I DISPERSIÓ), AMB MESURES DE CONTRACTACIÓ PÚBLICA SOCIAL I AMBIENTAL. [pscp:d53efb22-7d45-475a-afa4-0da9f9e79a0f](https://contractaciopublica.cat/ca/detall-publicacio/d53efb22-7d45-475a-afa4-0da9f9e79a0f/300873625)

Signals with no tender (false alarms): 2026-02-20 Actius de Muntanya, SA (CATPLAN2026-7EFANS2C-GDFW); 2026-02-20 Departament de Territori, Habitatge i Transició Ecològica (CATPLAN2026-3QTUDUS63CKU); 2026-02-20 Fundació Institut d'Investigació Sanitària Pere Virgili (CATPLAN2026-7553-Y69Y-V4WR).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:825323-2026](https://ted.europa.eu/en/notice/-/detail/825323-2026) 2026-11-27; [ted:826086-2026](https://ted.europa.eu/en/notice/-/detail/826086-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4pe-es-cat-pscp.jsonl (16021 tenders). Thresholds: lab/bench.py, top of file.
