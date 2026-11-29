# PARTIAL: Italy: 2023 flood reconstruction intervention codes (commissioner ordinances), then a competitive procedure quoting the code

**Idea.** The government commissioner for the May 2023 floods finances each public repair job (roads, river defences, schools) under a code like ER-URVI-000030 listed in an ordinance; municipalities and river agencies quote the code when they buy the works.
**Rule.** If the flood reconstruction commissioner lists an intervention code in a financing ordinance, expect a competitive procedure quoting that code within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Commissario straordinario alla ricostruzione nei territori colpiti dall'alluvione (commissari.gov.it): ordinances and the special reconstruction plan table

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (1.1%, 95% interval 0.9% to 1.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 3916 in the file, 3916 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.1%: 45 of 3916 (95% interval 0.9% to 1.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 17 of 661 codes ever seen in a notice |
| Lead time (signal to tender) | median 239.0 days; middle half 196.0 to 252.0; 100% at least 30 days ahead (n=45) |
| Real tenders in scope | 55338; caught 56 (0.1%); missed 55282 |
| Of those in Viran's dataset | 412 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3916 | 0.2% (8) | 0.0% (10 of 55338) | n/a |
| balanced | 270 | 3916 | 1.1% (45) | 0.1% (56 of 55338) | n/a |
| wide | 365 | 3916 | 1.8% (71) | 0.1% (83 of 55338) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 3916 scoreable signals (need 30)
- FAIL **hit rate**: 1.1%, 95% interval 0.9% to 1.5% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 115 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 3916 of 3916 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 239.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-30: before 0.5% (15 of 2970), after 3.2% (30 of 946)

## Leakage
- Signals with any linked tender: 115. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 3916. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 661; already in a notice on or before the signal date: 17; only ever in awards, direct awards or prior notices (no call): 546.

## Out of time
- cut 2024-06-30: before 0.5% (15 of 2970), after 3.2% (30 of 946). Holds.

## Organisations
- 266 organisations in the signals, 159 found as buyers in the corpus (127 exact name, 19 by name inside name, 13 by key words, 0 by national id); 107 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-11: ARSTPC - UT RA, Flood reconstruction commissioner (Emilia-Romagna, Toscana, Marche): intervention ER-URID-000274, difesa idraulica, RAVENNA, RAVENNA; INTERVENTO DI RIPRISTINO  OFFICIOSITÀ DELL'ALVEO E RICOSTRUZIONE PIANI  GOLENALI. FIUME  MONTONE. Commissioner contribution EUR 0.0. Financed by ordinance no. 8. (ER-URID-000274). [source](https://commissari.gov.it/media/mqefmb3v/firma-digitale-ordinanza-n-8-2023-soggetto-attuatore.pdf)  
  **Predicted** If the flood reconstruction commissioner lists an intervention code in a financing ordinance, expect a competitive procedure quoting that code within 365 days. Window closes 2024-07-07.  
  **Happened** 2024-06-06, 239 days later: AGENZIA REGIONALE PER LA SICUREZZA TERRITORIALE E LA PROTEZIONE CIVILE, A860 O.C. 8/2023 - ER-URID-000274- T.R. 18503 - EVENTO DI PIENA DEL 16/17 MAGGIO 2023 INTERVENTO DI RIPRISTINO DELL'OFFICIOSITÀ DELL'ALVEO E RICOSTRUZIONE PIANI GOLENALI. FIUME MONTONE, CUP F68H23000490001. [anac:B1F97249D9](https://dettaglio-cig.anticorruzione.it/cig/B1F97249D9)
- **Saw** 2023-11-16: ARSTPC - UT RA, Flood reconstruction commissioner (Emilia-Romagna, Toscana, Marche): intervention ER-URID-000311, difesa idraulica, FAENZA, RAVENNA; INTERVENTI URGENTI DI RIPRISTINO DEI CORPI ARGINALI DESTRO E SINISTRO DEL FIUME LAMONE INTERESSATI DA SORMONTI DIFFUSI E RIMESSA IN QUOTA DELLE SOMMITÀ ARGINALI. FIUME (ER-URID-000311). [source](https://commissari.gov.it/media/room4ego/ordinanza-rete-idraulica-bis-emilia-romagna-completa_firmato.pdf)  
  **Predicted** If the flood reconstruction commissioner lists an intervention code in a financing ordinance, expect a competitive procedure quoting that code within 365 days. Window closes 2024-08-12.  
  **Happened** 2024-05-30, 196 days later: AGENZIA REGIONALE PER LA SICUREZZA TERRITORIALE E LA PROTEZIONE CIVILE, A861 - O.C. 15/2023 - INTEGRAZIONE ORDINANZA 8/2023- COD. ER-URID-000311 - COD. T.R. 18656 - COMUNE FAENZA – LOCALITA' FORMELLINO – INTERVENTI URGENTI DI RIPRISTINO DEI CORPI ARGINALI DESTRO E SINISTRO DEL FIUME LAMONE INTERESSATI DA SORMONTI DIFFUSI E RIMESSA IN QUOTA DELLE SOMMITA' ARGINALI – FIUME LAMONE CUP: F28H24000030001. [anac:B1E6A91F2B](https://dettaglio-cig.anticorruzione.it/cig/B1E6A91F2B)
- **Saw** 2024-10-01: COMUNE DI CINGOLI, Flood reconstruction commissioner (Emilia-Romagna, Toscana, Marche): intervention MA-UBIS-000131, infrastrutture viarie, CINGOLI, MACERATA; POSIZIONAMENTO CESTONATE PER RIPRISTINO FRANA A VALLE A SEGUITO DI CADUTA ALBERO; GABBIONATE E DRENAGGI PER FRANA A MONTE. Commissioner contribution EUR 650000. (MA-UBIS-000131). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf)  
  **Predicted** If the flood reconstruction commissioner lists an intervention code in a financing ordinance, expect a competitive procedure quoting that code within 365 days. Window closes 2025-06-28.  
  **Happened** 2025-06-10, 252 days later: COMUNE DI CINGOLI, RIPRISTINO DEL DISSESTO IDROGEOLOGICO STRADA COMUNALE 117 - CUP: J69J23000460001 FINANZIATO DALL'UNIONE EUROPEA – NEXTGENERATIONEU, PNRR MISURA M2C4I2.1A ID: MA-UBIS-000131. [anac:B730FAB7B4](https://dettaglio-cig.anticorruzione.it/cig/B730FAB7B4)
- **Saw** 2024-10-01: COMUNE DI RIOLO TERME, Flood reconstruction commissioner (Emilia-Romagna, Toscana, Marche): intervention ER-UBIS-000362, infrastrutture viarie, RIOLO TERME, RAVENNA; PROGETTAZIONE E REALIZZAZIONE DI NUOVA FONDAZIONE, NOLEGGIO PONTE BAILEY CON RISCATTO. Commissioner contribution EUR 500000.0. Financed by ordinance no. 33. (ER-UBIS-000362). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf)  
  **Predicted** If the flood reconstruction commissioner lists an intervention code in a financing ordinance, expect a competitive procedure quoting that code within 365 days. Window closes 2025-06-28.  
  **Happened** 2025-01-27, 118 days later: COMUNE DI RIOLO TERME, COMUNE DI RIOLO TERME SERVIZIO DI INGEGNERIA ED ARCHITETTURA -PROGETTAZIONE ESECUTIVA E DIREZIONE LAVORI NUOVO PONTE PEDONALE VIA SENIO ASEGUITO DI CROLLO PER ALLUVIONE - ER-UBIS-000362 - CUP G71B24000050001. [anac:B55CBEC549](https://dettaglio-cig.anticorruzione.it/cig/B55CBEC549)
- **Saw** 2024-10-01: COMUNE DI CINGOLI, Flood reconstruction commissioner (Emilia-Romagna, Toscana, Marche): intervention MA-UBIS-000137, infrastrutture viarie, CINGOLI, MACERATA; PALIFICATA CON GABBIONI PER CONTENERE IL MOVIMENTO FRANOSO A VALLE; RIPROFILATURA SEDE STRADALE. Commissioner contribution EUR 350000.0. Financed by ordinance n (MA-UBIS-000137). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf)  
  **Predicted** If the flood reconstruction commissioner lists an intervention code in a financing ordinance, expect a competitive procedure quoting that code within 365 days. Window closes 2025-06-28.  
  **Happened** 2025-06-18, 260 days later: COMUNE DI CINGOLI, INTERVENTI DI RIPRISTINO DEL DISSESTO IDROGEOLOGICO STRADA COMUNALE SALTREGNA -ID: MA-UBIS-000137 FINANZIATI DALL'UNIONE EUROPEA – NEXTGENERATION EU - PNRR MISSIONE 2(M2) INVESTIMENTO 2.1A MISURA M2C4-I2.1A. [anac:B74FA0A278](https://dettaglio-cig.anticorruzione.it/cig/B74FA0A278)

Signals with no tender (false alarms): 2023-10-11 CONSORZIO DELLA BONIFICA RENANA (ER-URID-000001); 2023-11-12 COMUNE DI FORLÌ (ER-URVI-000995); 2023-12-07 ACER RAVENNA (ER-ERSA-000174).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-flood.jsonl (915 tenders). Thresholds: lab/bench.py, top of file.
