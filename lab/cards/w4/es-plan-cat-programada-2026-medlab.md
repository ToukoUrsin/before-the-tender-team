# PARTIAL: Spain (Catalonia): planned medical supplies contracts of the Generalitat for 2026

**Idea.** The Catalan government publishes each year the list of contracts its departments and public bodies plan to tender, with the planned quarter; the tenders then appear on the Catalan procurement platform.
**Rule.** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Contractació programada de la Generalitat de Catalunya i el seu sector públic (open data, Socrata dataset u9d7-egbx)

**Verdict: PARTIAL.** fails: hit rate (7.9%, 95% interval 6.5% to 9.6% (lower end must reach 10%)); fails: the code is not in tenders before the signal (128 of 222 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.99 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (39% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2026-02-20: before 7.9% (93 of 1171), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 1171 in the file, 1171 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.9%: 93 of 1171 (95% interval 6.5% to 9.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 99%; n=1171) |
| Baseline 2: matched organisations without the signal | 96% (194 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 0.99 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.04 (95% interval 1.02 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 128 of 222 codes ever seen in a notice |
| Lead time (signal to tender) | median 69.0 days; middle half 35.0 to 102.0; 84% at least 30 days ahead (n=93) |
| Real tenders in scope | 3283; caught 115 (3.5%); missed 3168 |
| Of those in Viran's dataset | 21 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1171 | 5.1% (60) | 1.9% (61 of 3283) | 1.01 |
| balanced | 180 | 1171 | 7.9% (93) | 3.5% (115 of 3283) | 0.99 |
| wide | 270 | 1171 | 11% (130) | 5.2% (170 of 3283) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1171 scoreable signals (need 30)
- FAIL **hit rate**: 7.9%, 95% interval 6.5% to 9.6% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 128 of 222 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.99 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 39% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-20: before 7.9% (93 of 1171), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 222. Tender on or before the signal (and none after): 86. Same procedure as the signal: 0. Share not ahead: 39%.
- Hits inside 7 days: 5 (5.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 222; already in a notice on or before the signal date: 128; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-02-20: before 7.9% (93 of 1171), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 51 organisations in the signals, 51 found as buyers in the corpus (48 exact name, 0 by name inside name, 3 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-20: Institut Català de la Salut (ICS), Subministrament agregat de Catèters intravasculars punció venosa perifèrica curts,llargs,línia mitja,catèters umbilicals, i apòsits fixació | Subministraments | Obert | VEC 8,919,546 € (CATPLAN2026-4CEFVRDY2GM7). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-4cef~vrdy~2gm7')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-04-30, 69 days later: Institut Català de la Salut (ICS), 1101458842  catèters intravasculars punció venosa perifèrica. [pscp:bb8cfdba-1ce5-4121-bbc8-a0e584ed6902](https://contractaciopublica.cat/ca/detall-publicacio/bb8cfdba-1ce5-4121-bbc8-a0e584ed6902/300903841)
- **Saw** 2026-02-20: Institut Català de la Salut (ICS), subministrament d’endopròtesis vasculars pel servei de Cirurgia Vascular de l’Hospital Universitari de Girona Doctor Josep Trueta | Subministraments | Procediments amb negociació | VEC 229,440 € (CATPLAN2026-76UC-NCGIYTWP). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-76uc-ncgi.ytwp')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-03-27, 35 days later: Institut Català de la Salut (ICS), Acord marc pel Subministrament del material necessari per al tractament híbrid de la fibril·lació auricular persistent mitjançant la tècnica EPI-SENSE pels serveis de cirurgia cardíaca i electrofisiologia de l’Hospital Universitari de Girona Doctor Josep Trueta. [pscp:02da7a1f-a40b-439b-a169-0161d2fb8c83](https://contractaciopublica.cat/ca/detall-publicacio/02da7a1f-a40b-439b-a169-0161d2fb8c83/300776403)
- **Saw** 2026-02-20: Consorci Hospital Clínic de Barcelona (HCB), SUBMINISTRAMENT DE MEDICAMENTS EXCLUSIUS DIVERSOS GSK | Subministraments | Procediments amb negociació | VEC 6,861,304 € (CATPLAN2026-HN6XVJERV7CF). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-hn6x_vjer_v7cf')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-06-02, 102 days later: Consorci Hospital Clínic de Barcelona (HCB), 2026-88 Subministrament de medicaments exclusius diversos de Janssen Cilag SA. [pscp:d375dde6-c5c7-4b03-9208-2ed86937c18c](https://contractaciopublica.cat/ca/detall-publicacio/d375dde6-c5c7-4b03-9208-2ed86937c18c/300873460)
- **Saw** 2026-02-20: Institut Català de la Salut (ICS), Subministrament agregat de material d´higiene per a personal | Subministraments | Obert | VEC 14,678,025 € (CATPLAN2026-CVJ5-S4KSD7HW). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-cvj5-s4ks~d7hw')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-03-04, 12 days later: Institut Català de la Salut (ICS), 1101458759 material d'higiene per a personal. [pscp:9a6f31ef-0c1d-4a98-89c6-ad8f411077c2](https://contractaciopublica.cat/ca/detall-publicacio/9a6f31ef-0c1d-4a98-89c6-ad8f411077c2/300943933)
- **Saw** 2026-02-20: Consorci Corporació Sanitària Parc Taulí de Sabadell, SABONS ANTISÈPTICS I DESINFECTANTS | Subministraments | Obert | VEC 500,000 € (CATPLAN2026-US37GK4VNGYF). [source](https://analisi.transparenciacatalunya.cat/resource/u9d7-egbx.json?$select=:id,any,mes_trimestre,departament_ens,descripci_del_contracte,agrupaci,tipus_de_contracte,procediment_d_adjudicaci,import_estimat_vec&$where=:id='row-us37_gk4v~ngyf')  
  **Predicted** If a contract is listed in the Generalitat's planned-contracts list for 2026, expect a tender announcement from the same body with the same contract type and matching title words on the Catalan platform within 270 days of the list being public. Window closes 2026-08-19.  
  **Happened** 2026-07-20, 150 days later: Consorci Corporació Sanitària Parc Taulí de Sabadell, SUBMINSITRAMENTS SABONS, ANTISÈPTICS I DESINFECTANTS_26SM0109P. [pscp:ec74bc31-8840-4515-9759-c51086a8784e_0](https://contractaciopublica.cat/ca/detall-publicacio/ec74bc31-8840-4515-9759-c51086a8784e/300899779)

Signals with no tender (false alarms): 2026-02-20 Banc de Sang i Teixits (BST) (CATPLAN2026-EJ52H3T8-F23X); 2026-02-20 Ferrocarrils de la Generalitat de Catalunya (CATPLAN2026-J6HY-SUFB-FSYB); 2026-02-20 Institut Català de la Salut (ICS) (CATPLAN2026-9H2HRIQNFJZK).
Tenders with no signal (misses): [ted:825323-2026](https://ted.europa.eu/en/notice/-/detail/825323-2026) 2026-11-27; [ted:826086-2026](https://ted.europa.eu/en/notice/-/detail/826086-2026) 2026-11-27; [ted:826219-2026](https://ted.europa.eu/en/notice/-/detail/826219-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4pe-es-cat-pscp.jsonl (16021 tenders). Thresholds: lab/bench.py, top of file.
