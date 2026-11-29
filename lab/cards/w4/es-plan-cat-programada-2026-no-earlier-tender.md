# PARTIAL: Spain (Catalonia): planned contracts of the Generalitat for 2026 with no matching tender in the 14 months before

**Idea.** The Catalan government publishes each year the list of contracts its departments and public bodies plan to tender, with the planned quarter; the tenders then appear on the Catalan procurement platform.
**Rule.** If a contract is listed in the Generalitat's planned-contracts list for 2026 and the same body has published no matching tender in the 14 months before, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Contractació programada de la Generalitat de Catalunya i el seu sector públic (open data, Socrata dataset u9d7-egbx)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2026-02-20: before 12% (784 of 6731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 6731 in the file, 6731 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 784 of 6731 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 97%; n=6264) |
| Baseline 2: matched organisations without the signal | 91% (489 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.06 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 809 codes ever seen in a notice |
| Lead time (signal to tender) | median 109.0 days; middle half 53.8 to 194.2; 86% at least 30 days ahead (n=784) |
| Real tenders in scope | 6869; caught 768 (11%); missed 6101 |
| Of those in Viran's dataset | 28 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6731 | 4.9% (332) | 4.4% (303 of 6869) | 0.98 |
| balanced | 270 | 6731 | 12% (784) | 11% (768 of 6869) | 1.01 |
| wide | 280 | 6731 | 12% (809) | 12% (801 of 6869) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6731 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 12% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 809 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.02) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-20: before 12% (784 of 6731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 809. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 25 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 809; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-02-20: before 12% (784 of 6731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 187 organisations in the signals, 176 found as buyers in the corpus (163 exact name, 6 by name inside name, 7 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-20: Infraestructures de la Generalitat de Catalunya, SAU, Execució de les obres extensió de la xarxa pública de fibra òptica. | Obres | Específic de sistema dinàmic | VEC 4,959,000 € (CATPLAN2026-WSW2IHCV-8F5Y). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-wsw2~ihcv-8f5y')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026 and the same body has published no matching tender in the 14 months before, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-11-17.  
  **Happened** 2026-06-09, 109 days later: Infraestructures de la Generalitat de Catalunya, SAU, Sistema dinàmic de contractació d'obres de desplegament de la xarxa pública de fibra òptica. Clau: SDC. OB.FIBRA.21. [pscp:9863d34a-0b47-4856-04ee-2d913799e780](https://contractaciopublica.cat/ca/detall-publicacio/9863d34a-0b47-4856-04ee-2d913799e780/300800290)
- **Saw** 2026-02-20: Servei Català de la Salut (CatSalut), Equip anàlisi moviment diferents hospitals SISCAT (Fons MRR) | Subministraments | Obert | VEC 39,386 € (CATPLAN2026-PUDJ8FBYB7SJ). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-pudj~8fby_b7sj')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026 and the same body has published no matching tender in the 14 months before, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-11-17.  
  **Happened** 2026-04-14, 53 days later: Servei Català de la Salut (CatSalut), SCS-2026-440: Equip anàlisi moviment diferents hospitals SISCAT (Fons MRR). [pscp:70953d11-cb9a-4818-b931-12212e637df5](https://contractaciopublica.cat/ca/detall-publicacio/70953d11-cb9a-4818-b931-12212e637df5/300775683)
- **Saw** 2026-02-20: Consorci Hospital Clínic de Barcelona (HCB), SERVEI D'ASSESSORAMENT I SUPORT AL PROJECTE DE QUALITAT | Serveis | Obert | VEC 57,718 € (CATPLAN2026-A5DK-JEEYMCC5). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-a5dk-jeey_mcc5')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026 and the same body has published no matching tender in the 14 months before, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-11-17.  
  **Happened** 2026-09-02, 194 days later: Consorci Hospital Clínic de Barcelona (HCB), 2026-61 - Servei d’assessorament i suport al projecte de qualitat de la unitat d’hoteleria per a l’Hospital Clínic de Barcelona. [pscp:5743f681-2a51-4a10-b929-808a0796aa59](https://contractaciopublica.cat/ca/detall-publicacio/5743f681-2a51-4a10-b929-808a0796aa59/300945236)
- **Saw** 2026-02-20: Institut Català d'Oncologia (ICO), Servei de manteniment de l’aplicatiu “Silicon” per l’Institut Català d’Oncologia. | Serveis | Procediments amb negociació | VEC 139,627 € (CATPLAN2026-JPKDWNP5-C7SB). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-jpkd_wnp5-c7sb')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026 and the same body has published no matching tender in the 14 months before, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-11-17.  
  **Happened** 2026-03-13, 21 days later: Institut Català d'Oncologia (ICO), Servei de manteniment de l’aplicatiu silicon  per l’Institut Català d’Oncologia.. [pscp:f8e16f17-525b-4db1-85f7-11cae2f8c2e9](https://contractaciopublica.cat/ca/detall-publicacio/f8e16f17-525b-4db1-85f7-11cae2f8c2e9/300838964)
- **Saw** 2026-02-20: Institut Català d'Oncologia (ICO), Subministrament de llicències d’ús de software de suport a la planificació dels tractaments de radioteràpia a l’Institut Català d’Oncologia | Subministraments | Obert | VEC 200,000 € (CATPLAN2026-XZRMEQBVSUVC). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-xzrm.eqbv~suvc')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026 and the same body has published no matching tender in the 14 months before, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-11-17.  
  **Happened** 2026-10-09, 231 days later: Institut Català d'Oncologia (ICO), Subministrament de llicències de programari SaaS de suport a la planificació de tractaments de radioteràpia de l’Institut Català d’Oncologia.. [pscp:caf9aa55-320e-495e-b581-b6b643d5aff0](https://contractaciopublica.cat/ca/detall-publicacio/caf9aa55-320e-495e-b581-b6b643d5aff0/300904989)

Signals with no tender (false alarms): 2026-02-20 Actius de Muntanya, SA (CATPLAN2026-7EFANS2C-GDFW); 2026-02-20 Departament de Territori, Habitatge i Transició Ecològica (CATPLAN2026-K46VV23YMWK4); 2026-02-20 Laboratori de Referència de Catalunya, SA (CATPLAN2026-BTXSXT288GVR).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:825323-2026](https://ted.europa.eu/en/notice/-/detail/825323-2026) 2026-11-27; [ted:826086-2026](https://ted.europa.eu/en/notice/-/detail/826086-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4pe-es-cat-pscp.jsonl (16021 tenders). Thresholds: lab/bench.py, top of file.
