# PARTIAL: Italy: project code to buy buses, trains, fire vehicles or ambulances -> vehicle tender lot under a non-direct procedure quoting the code (hold-out: codes of 2024 to April 2025)

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. HOLD-OUT FILE (codes of 2024 to April 2025). Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (30 of 86 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.08 (95% interval 0.94 to 1.26) over a baseline of 57%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (28% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 344 in the file, 317 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 48 of 317 (95% interval 12% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 57% (organisation level; after the signal: 62%; n=234) |
| Baseline 2: matched organisations without the signal | 49% (286 control organisations) |
| Same organisations, same length of time just before the signal | 58% |
| Lift over random days | 1.08 (95% interval 0.94 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.26 (95% interval 1.07 to 1.49) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 38 of 217 codes ever seen in a notice |
| Lead time (signal to tender) | median 112.0 days; middle half 45.5 to 242.5; 83% at least 30 days ahead (n=48) |
| Real tenders in scope | 2527; caught 40 (1.6%); missed 2487 |
| Of those in Viran's dataset | 24 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 344 | 14% (49) | 1.4% (34 of 2527) | 1.11 |
| balanced | 540 | 317 | 15% (48) | 1.6% (40 of 2527) | 1.08 |
| wide | 1095 | 0 | n/a (0) | 1.8% (46 of 2527) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 317 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 12% to 20% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 30 of 86 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.08 (95% interval 0.94 to 1.26) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 332 of 344 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 28% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-15: before 14% (44 of 304), after 31% (4 of 13)

## Leakage
- Signals with any linked tender: 86. Tender on or before the signal (and none after): 24. Same procedure as the signal: 0. Share not ahead: 28%.
- Hits inside 7 days: 3 (6.2%). Signals dated by an archive copy or an estimate: 344. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 217; already in a notice on or before the signal date: 38; only ever in awards, direct awards or prior notices (no call): 131.

## Out of time
- cut 2025-02-15: before 14% (44 of 304), after 31% (4 of 13). Holds.

## Organisations
- 188 organisations in the signals, 171 found as buyers in the corpus (14 exact name, 65 by name inside name, 3 by key words, 89 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-14: AZIENDA REGIONALE EMERGENZA SANITARIA- ARES 118, AZIENDA REGIONALE PER L'EMERGENZA SANITARIA ARES 118 - DOTAZIONI STRUMENTALI E TECNOLOGICHE*VIA PORTUENSE 240*ELETTROMEDICALI E TECNOLOGIE PER REALIZZAZIONE AMBULANZA CONNESSA [ambulance] (J84E24000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J84E24000010001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-10-09, 238 days later: AZIENDA REGIONALE PER L EMERGENZA SANITARIA ARES 118, AUTOMEDICHE. [anac:B353D58BF2:J84E24000010001](https://dettaglio-cig.anticorruzione.it/cig/B353D58BF2)
- **Saw** 2024-02-14: SOCIETÀ UNICA ABRUZZESE DI TRASPORTO TUA S.P.A., SOCIETÀ UNICA ABRUZZESE DI TRASPORTO TUA S.P.A.*VIA SAN LUIGI ORIONE N. 4*N. 5 AUTOBUS INTERURBANI LUNGHI (12 METRI) CNG [bus] (B20F24000010005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B20F24000010005)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-02-21, 7 days later: SOCIETA' UNICA ABRUZZESE DI TRASPORTO S.P.A. UNIPERSONALE, GARA N. 334/TUA/2024 LOTTO 1 N. 5 AUTOBUS INTERURBANI LUNGHI (12 METRI) CNG. [anac:B0738B9EDE:B20F24000010005](https://dettaglio-cig.anticorruzione.it/cig/B0738B9EDE)
- **Saw** 2024-03-15: soggetto privato (holder name masked in OpenCUP), ACQUISTO 2 LOCOMOTIVE PER RECUPERO TRENI*COMUNE DI ROMA*ACQUISTO 2 LOCOMOTIVE PER RECUPERO TRENI [train] (G80F24000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G80F24000000001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-09-06.  
  **Happened** 2025-02-13, 335 days later: COTRAL S.P.A., SEFAP25001_PROCEDURA APERTA PER L'AFFIDAMENTO, IN NOME E PER CONTO DI COTRAL S.P.A., DELL'APPALTO DI FORNITURA DI LOCOMOTORI FERROVIARI A TRAZIONE DIESEL/ELETTRICI PER MANOVRA E SOCCORSO. [anac:B599567FAA:G80F24000000001](https://dettaglio-cig.anticorruzione.it/cig/B599567FAA)
- **Saw** 2024-12-15: COMUNE DI TARANTO - TA -, KYMA MOBILITA' SPA - SOCIETA' PARTECIPATA GESTORE DEL TRASPORTO PUBBLICO LOCALE*RETE VIARIA DEL COMUNE DI TARANTO*AUTOBUS ELETTRICI E DISPOSITIVI DI RICARICA PER IL RINNOVO DEL PARCO MEZZI DEL TPL [bus] (E50I24000010002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E50I24000010002)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2026-06-08.  
  **Happened** 2025-04-03, 109 days later: COMUNE DI TARANTO, FORNITURE PER IL RINNOVO SERVIZI TPL URBANO DEL COMUNE DI TARANTO CON ACQUISTO DI N. 6 MEZZI ELETTRICI E N. 3 INFRASTRUTTURE DI RICARICA.PR PUGLIA FESR-FSE + 2021-2027. OBIETTIVO SPECIFICO RSO2.8. ASSE PRIORITARIO III MOBILITÃÃÃÃÂ  URBANA SOSTENIBILE AZIONE 3.1 SUB AZIONE 3.1.1. [anac:B652398CEC:E50I24000010002](https://dettaglio-cig.anticorruzione.it/cig/B652398CEC)
- **Saw** 2025-02-15: COMUNE DI CAPRIATI A VOLTURNO - CASERTA -, ACQUISTO SCUOLABUS ECOLOGICI*VIA CROCE*SCUOLABUS [bus] (G39I24001950009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G39I24001950009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-03-25, 38 days later: AGENZIA CAMPANA PER LA MOBILITA , LE INFRASTRUTTURE E LE RETI ACAMIR, LOTTO 3 FORNITURA DI ALMENO N. 20 (VENTI) SCUOLABUS . [anac:B62D0806AF:G39I24001950009](https://dettaglio-cig.anticorruzione.it/cig/B62D0806AF)

Signals with no tender (false alarms): 2024-02-14 SOCIETÀ UNICA ABRUZZESE DI TRASPORTO TUA S.P.A. (B10A24000000005); 2024-11-15 soggetto privato (holder name masked in OpenCUP) (D90B23000010007); 2024-11-15 REGIONE AUTONOMA DELLA SICILIA (G60F23000000001).
Tenders with no signal (misses): [ted:681941-2026](https://ted.europa.eu/en/notice/-/detail/681941-2026) 2026-10-05; [ted:682319-2026](https://ted.europa.eu/en/notice/-/detail/682319-2026) 2026-10-05; [ted:682508-2026](https://ted.europa.eu/en/notice/-/detail/682508-2026) 2026-10-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-02 to 2026-10-05; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets-holdout.jsonl (332 tenders). Thresholds: lab/bench.py, top of file.
