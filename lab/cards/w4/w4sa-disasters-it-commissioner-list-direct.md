# PROVEN: Italy, May 2023 floods: the Commissioner funds a named repair, a direct award follows

**Idea.** Most flood repairs are never tendered openly: the funded list tells a supplier which body will hand out which job, months before the direct award.
**Rule.** If the flood Commissioner's ordinance lists a funded intervention, expect a direct award (affidamento diretto or urgency procedure) from the implementing body quoting the code or its project code within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ordinances of the Extraordinary Commissioner for reconstruction after the May 2023 floods (Emilia-Romagna, Toscana, Marche): annexes listing every funded intervention

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3796 in the file, 3796 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 1183 of 3796 (95% interval 30% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 94%; n=3680) |
| Baseline 2: matched organisations without the signal | 96% (574 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.98 (95% interval 0.97 to 0.99) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 90 of 2084 codes ever seen in a notice |
| Lead time (signal to tender) | median 147.0 days; middle half 74.0 to 238.0; 90% at least 30 days ahead (n=1183) |
| Real tenders in scope | 73215; caught 1539 (2.1%); missed 71676 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3796 | 18% (696) | 1.0% (743 of 73215) | 1.03 |
| balanced | 365 | 3796 | 31% (1183) | 2.1% (1539 of 73215) | 1.02 |
| wide | 540 | 3796 | 41% (1556) | 2.8% (2072 of 73215) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3796 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 30% to 33% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 89 of 1948 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.03) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3796 of 3796 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 147.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-21: before 30% (816 of 2677), after 33% (367 of 1119)

## Leakage
- Signals with any linked tender: 1948. Tender on or before the signal (and none after): 60. Same procedure as the signal: 0. Share not ahead: 3.1%.
- Hits inside 7 days: 3 (0.3%). Signals dated by an archive copy or an estimate: 3796. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2084; already in a notice on or before the signal date: 90; only ever in awards, direct awards or prior notices (no call): 136.

## Out of time
- cut 2023-12-21: before 30% (816 of 2677), after 33% (367 of 1119). Holds.

## Organisations
- 422 organisations in the signals, 394 found as buyers in the corpus (283 exact name, 92 by name inside name, 19 by key words, 0 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-12: AGENZIA REGIONALE PER LA SICUREZZA TERRITORIALE E LA PROTEZIONE CIVILE, Ravenna varie RA da 44.27078, 12.102277   -    a    44.396337, 12.200243 PIENA CORSI D'ACQUA occlusione argine e corrosione golene Intervento di ripristino  officiosità dell'alveo e ricostruzione piani  golenali. Fiume   Ronco (ER-URID-000273). [source](https://commissari.gov.it/media/mqefmb3v/firma-digitale-ordinanza-n-8-2023-soggetto-attuatore.pdf#page=23)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention, expect a direct award (affidamento diretto or urgency procedure) from the implementing body quoting the code or its project code within 365 days. Window closes 2024-10-11.  
  **Happened** 2024-06-06, 238 days later: AGENZIA REGIONALE PER LA SICUREZZA TERRITORIALE E LA PROTEZIONE CIVILE, A859 O.C. 8/2023 - ER-URID-000273- T.R. 18502 EVENTO DI PIENA DEL 16/17 MAGGIO 2023 - INTERVENTO DI RIPRISTINO DELL'OFFICIOSITÀ DELL'ALVEO E RICOSTRUZIONE PIANI GOLENALI - FIUME RONCO CUP: F68H23000500001 . [anac:B1FF32CC2C](https://dettaglio-cig.anticorruzione.it/cig/B1FF32CC2C)
- **Saw** 2023-11-14: COMUNE DI CASTELDELCI, CASTELDELCI CAISANTINO RN PIENA COLLEGAMENTI VIARI Danneggiamento dei piloni di appoggio del ponte, con scalzamento al piede della struttura fondale; netta riduzione della sezione dell'alveo per ripetiti episodi di sovralluvionamento e crescita di vegetazione spontanea nell'alveo (ER-URVI-001507). [source](https://commissari.gov.it/media/pprniyj0/ordinanza-rete-viaria-13-2023-firmata.pdf#page=45)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention, expect a direct award (affidamento diretto or urgency procedure) from the implementing body quoting the code or its project code within 365 days. Window closes 2024-11-13.  
  **Happened** 2024-04-09, 147 days later: COMUNE DI CASTELDELCI, INCARICO PROFESSIONALE PER REDAZIONE PROGETTO FATTIBILITÃ TECNICO-ECONOMICA E PROGETTO ESECUTIVO, CALCOLI STRUTTURALI, RELAZIONE GEOLOGICA, DIREZIONE LAVORI, CONATIBILITAÂ, COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED IN FASE DI ESECUZIONE AI SENSI D.LGS 81/08 PER CONSOLIDAMENTO DEL PONTE DI CAISANTINO PESCAIA E RIPRISTINO DELL'OFFICIOSITÃ IDRAULICA DEL FOSSO DI LAMACCI. [anac:B1234ACD4F](https://dettaglio-cig.anticorruzione.it/cig/B1234ACD4F)
- **Saw** 2023-11-14: Comune di Castel d'Aiano, Castel d'Aiano Via Corgnola - Frazione Labante BO FRANA COLLEGAMENTI VIARI Frana a monte in Via Corgnola (strada vicinale) e riduzione della viabilità sulla stessa via (attualmente ancora parzialmente interrotta) Rimozione completa del materiale franato, già in parte eseguita dai (ER-URVI-000136). [source](https://commissari.gov.it/media/pprniyj0/ordinanza-rete-viaria-13-2023-firmata.pdf#page=17)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention, expect a direct award (affidamento diretto or urgency procedure) from the implementing body quoting the code or its project code within 365 days. Window closes 2024-11-13.  
  **Happened** 2024-09-17, 308 days later: COMUNE DI CASTEL D'AIANO, ORDINANZA 13/2023_AFFIDAMENTO DIRETTO LAVORI DI RIPRISTINO URGENTE DELLA VIABILITÀ' IN VIA CORGNOLA CAUSATE DALL'EMERGENZA MALTEMPO DI MAGGIO 2023.. [anac:B30C0E72A8](https://dettaglio-cig.anticorruzione.it/cig/B30C0E72A8)
- **Saw** 2024-09-23: Comune di Cingoli, Cingoli FRANA MC ripristino dissesti idrogeologici palificata con gabbioni per contenere il movimento franoso a valle; riprofilatura sede stradale palificata con gabbioni per contenere il movimento franoso a valle; riprofilatura sede stradale (MA-UBIS-000136). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf#page=41)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention, expect a direct award (affidamento diretto or urgency procedure) from the implementing body quoting the code or its project code within 365 days. Window closes 2025-09-23.  
  **Happened** 2024-12-06, 74 days later: COMUNE DI CINGOLI, RIPRISTINO DISSESTO IDROGEOLOGICO STRADA COMUNALE CIRCONVALLAZIONE CINGOLI- PROGETTAZIONE, DIREZIONE LAVORI E COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE. [anac:B4A8428608](https://dettaglio-cig.anticorruzione.it/cig/B4A8428608)
- **Saw** 2024-09-23: Provincia di Ascoli Piceno, Roccafluvione SP 89 Valfluvione al km 3+600 AP FRANA versante di valle della SP89 al km 3+600 Frana del versante di valle della SP 89, con successivo restringimento della carreggiata posizionamento di new jersey e istituzione senso unico alternato (MA-UBIS-000205). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf#page=44)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention, expect a direct award (affidamento diretto or urgency procedure) from the implementing body quoting the code or its project code within 365 days. Window closes 2025-09-23.  
  **Happened** 2024-10-22, 29 days later: AMMINISTRAZIONE PROVINCIALE, SERVIZI DI PROGETTAZIONE, COORDINAMENTO SICUREZZA IN FASE DI PROGETTAZIONE, RELAZIONE GEOLOGICA, INDAGINI GEOLOGICHE, SISMICHE, DI LABORATORIO SP 89 KM 3+600. [anac:B3EBC197E0](https://dettaglio-cig.anticorruzione.it/cig/B3EBC197E0)

Signals with no tender (false alarms): 2023-10-12 Consorzio della Bonifica Renana (ER-URID-000011); 2023-11-14 COMUNE DI RONCOFREDDO (ER-URVI-000890); 2023-12-21 ACER RAVENNA per conto del Comune di Alfonsine (ER-ERSA-000131).
Tenders with no signal (misses): [anac:B94C961B32](https://dettaglio-cig.anticorruzione.it/cig/B94C961B32) 2026-10-30; [anac:B950AD7059](https://dettaglio-cig.anticorruzione.it/cig/B950AD7059) 2026-10-30; [anac:BCDCC9B7DE](https://dettaglio-cig.anticorruzione.it/cig/BCDCC9B7DE) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-10-30; plus lab/corpus_extra/w4sa-disasters-it-anac.jsonl (383584 tenders). Thresholds: lab/bench.py, top of file.
