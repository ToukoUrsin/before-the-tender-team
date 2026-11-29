# PROVEN: Italy, May 2023 floods: the Commissioner funds a named repair, a competitive tender follows

**Idea.** After a flood the reconstruction commissioner publishes every funded repair with a code, the body that will buy it and the amount; the tender later quotes the code.
**Rule.** If the flood Commissioner's ordinance lists a funded intervention of EUR 1 million or more (code, project code, implementing body, amount), expect a competitive procedure (open, restricted or negotiated) from that body quoting the code or its project code within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ordinances of the Extraordinary Commissioner for reconstruction after the May 2023 floods (Emilia-Romagna, Toscana, Marche): annexes listing every funded intervention

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3796 in the file, 480 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 101 of 480 (95% interval 18% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 87%; n=472) |
| Baseline 2: matched organisations without the signal | 85% (423 control organisations) |
| Same organisations, same length of time just before the signal | 85% |
| Lift over random days | 0.94 (95% interval 0.90 to 0.99) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.97 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 90 of 2084 codes ever seen in a notice |
| Lead time (signal to tender) | median 249.0 days; middle half 185.0 to 332.0; 100% at least 30 days ahead (n=101) |
| Real tenders in scope | 12965; caught 100 (0.8%); missed 12865 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: smallest funded amount we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 5382000 | 46 | 8.7% (4) | 0.0% (5 of 12965) | 0.97 |
| balanced | 1000000 | 480 | 21% (101) | 0.8% (100 of 12965) | 0.94 |
| wide | 150000 | 2171 | 8.5% (184) | 1.3% (174 of 12965) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 480 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 25% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 367 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.94 (95% interval 0.90 to 0.99) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3796 of 3796 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 249.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 17% (42 of 244), after 25% (59 of 236)

## Leakage
- Signals with any linked tender: 367. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.5%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 3796. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2084; already in a notice on or before the signal date: 90; only ever in awards, direct awards or prior notices (no call): 1717.

## Out of time
- cut 2024-05-03: before 17% (42 of 244), after 25% (59 of 236). Holds.

## Organisations
- 422 organisations in the signals, 394 found as buyers in the corpus (283 exact name, 92 by name inside name, 19 by key words, 0 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-14: COMUNE DI RAVENNA, RAVENNA Fornace Zarattini RA ALLAGAMENTO COLLEGAMENTI VIARI Deterioramento della pavimentazione stradale in conglomerato bituminososo causata da allagamento Lavori di ripristino pavimentazione stradale in conglomerato bituminoso in alcune strade della Frazione Fornace Zarattini (ER-URVI-001310). [source](https://commissari.gov.it/media/pprniyj0/ordinanza-rete-viaria-13-2023-firmata.pdf#page=41)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention of EUR 1 million or more (code, project code, implementing body, amount), expect a competitive procedure (open, restricted or negotiated) from that body quoting the code or its project code within 540 days. Window closes 2025-05-07.  
  **Happened** 2024-10-11, 332 days later: COMUNE DI RAVENNA, PROCEDURA TELEMATICA APERTA PER L'AGGIUDICAZIONE DI UN APPALTO PUBBLICO AVENTE PER OGGETTO I LAVORI DI RIPRISTINO DELLA PAVIMENTAZIONE STRADALE IN CONGLOMERATO CEMENTIZIO IN ALCUNE STRADE DELLA FRAZIONE FORNACE ZARATTINI - CUP: C67H23001390001.. [anac:B364F70C69](https://dettaglio-cig.anticorruzione.it/cig/B364F70C69)
- **Saw** 2023-11-14: COMUNE DI PIANORO, PIANORO MACROZONA LIVERGNANO FRANA COLLEGAMENTI VIARI viabilita’ compromessa ripristino viabilità (ER-URVI-001685). [source](https://commissari.gov.it/media/pprniyj0/ordinanza-rete-viaria-13-2023-firmata.pdf#page=49)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention of EUR 1 million or more (code, project code, implementing body, amount), expect a competitive procedure (open, restricted or negotiated) from that body quoting the code or its project code within 540 days. Window closes 2025-05-07.  
  **Happened** 2025-02-17, 461 days later: CONSORZIO DELLA BONIFICA RENANA - AZIENDA AGRICOLA DUE PONTI, LAVORI DI CUI AL PROGETTO P01683-01/M - RIPRISTINO DELLA VIABILITÀ E DELLE INFRASTRUTTURE STRADALI - MACROZONA LIVERGNANO IN COMUNE DI PIANORO (BO) - I STRALCIO: VIA BORTIGNANO, VIA SADURANO, VIA SCONCOLA.(INTERVENTO FINANZIATO DALL'UNIONE EUROPEA NEXT GENERATION EU, NELL'AMBITO DEL PNRR (PIANO NAZIONALE DI RIPRESA E RESILIENZA), ALLEGATO ORDINANZA 35 DEL 25/09/2024 DEL COMMISSARIO STRAORDINARIO A. [anac:B5A5DCBDC4](https://dettaglio-cig.anticorruzione.it/cig/B5A5DCBDC4)
- **Saw** 2024-09-23: Comune di Cingoli, Cingoli Lamaticce MC FRANA ripristino dissesti idrogeologici frane a monte e a valle palificata, gabbioni e drenaggi per contenere n. 3 movimenti franosi; ripristino sede stradale (MA-UBIS-000059). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf#page=37)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention of EUR 1 million or more (code, project code, implementing body, amount), expect a competitive procedure (open, restricted or negotiated) from that body quoting the code or its project code within 540 days. Window closes 2026-03-17.  
  **Happened** 2025-05-30, 249 days later: COMUNE DI CINGOLI, RIPRISTINO DISSESTO IDROGEOLOGICO STRADA VICINALE 28 LAMATICCE - ID _MA-UBIS-000059 FINANZIATI DALL'UNIONE EUROPEA NEXTGENERATION EU - PNRR MISSIONE 2(M2) INVESTIMENTO 2.1A MISURA M2C4-I2.1A. [anac:B719C64471](https://dettaglio-cig.anticorruzione.it/cig/B719C64471)
- **Saw** 2024-09-23: Provincia di Forli-Cesena, Meldola Meldola e rocca delle caminate FC FRANA COLLEGAMENTI VIARI Cedimento della scarpata di valle SP 126 Predappio-Rocca delle Caminate- Meldola - Interventi di ripristino dei dissesti di modesta intensità e ripristino dei piani viabili (ER-UBIS-000301). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf#page=22)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention of EUR 1 million or more (code, project code, implementing body, amount), expect a competitive procedure (open, restricted or negotiated) from that body quoting the code or its project code within 540 days. Window closes 2026-03-17.  
  **Happened** 2025-03-27, 185 days later: AMMINISTRAZIONE PROVINCIALE DI FORLI -CESENA, AVVISO DI INDAGINE DI MERCATO - AI FINI DELLA SELEZIONE DI OPERATORI ECONOMICI DA INVITARE A PROCEDURA NEGOZIATA PER L'AFFIDAMENTO DEI LAVORI DI RIPRISTINO DEI DISSESTI A CAUSA DELL'ALLUVIONE DEL MAGGIO 2023 FINANZIATI MEDIANTE RISORSE PNRR – MISSIONE 4 – MISURA M2C4I2.1A. [anac:B63945D858](https://dettaglio-cig.anticorruzione.it/cig/B63945D858)
- **Saw** 2024-09-23: Consorzio della Bonifica Renana, Argenta Saiarino FE ALTRO Art. 7 co. 1 l. b) - OPERE DI DIFESA DEL SUOLO E DELLE INFRASTRUTTURE E DEGLI IMPIANTI PUBBLICI DI BONIFICA PER LA DIFESA IDRAULICA E PER IRRIGAZIONE Necessità di miglioramento e potenziamento dell'impianto per l'adeguamento alle (ER-UBIS-000098). [source](https://commissari.gov.it/media/2igirzyp/ordinanza-33-2024-ulteriori-urgenti-necessita-completa_firmato.pdf#page=14)  
  **Predicted** If the flood Commissioner's ordinance lists a funded intervention of EUR 1 million or more (code, project code, implementing body, amount), expect a competitive procedure (open, restricted or negotiated) from that body quoting the code or its project code within 540 days. Window closes 2026-03-17.  
  **Happened** 2025-02-19, 149 days later: CONSORZIO DELLA BONIFICA RENANA - AZIENDA AGRICOLA DUE PONTI, LAVORI DI CUI AL PROGETTO: MESSA IN SICUREZZA, POTENZIAMENTO E TELECONTROLLO DELL' IMPIANTO IDROVORO BASSARONE MEDIANTE INSTALLAZIONE DI NUOVE ELETTROPOMPE E RELATIVA IMPIANTISTICA ELETTROMECCANICA, COMPRENSIVA DI ADEGUAMENTO OPERE CIVILI IN COMUNE DI ARGENTA (FE) -P .1730/PS LOTTO II - PARTE ELETTRICA: RIPRISTINO IMPIANTO ELETTRICO E QUADRISTICA PER LA RIPRESA IN SICUREZZA DELL' ESERCIZIO CONTINU. [anac:B5AE01E9CA](https://dettaglio-cig.anticorruzione.it/cig/B5AE01E9CA)

Signals with no tender (false alarms): 2023-10-12 Consorzio della Bonifica Renana (ER-URID-000026); 2023-11-14 Comune di Lugo (ER-URVI-001198); 2024-09-23 Comune di Lugo, Alfonsine (ER-UBIS-000170).
Tenders with no signal (misses): [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [anac:BD96EF3677](https://dettaglio-cig.anticorruzione.it/cig/BD96EF3677) 2026-10-30; [ted:749997-2026](https://ted.europa.eu/en/notice/-/detail/749997-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-10-30; plus lab/corpus_extra/w4sa-disasters-it-anac.jsonl (383584 tenders). Thresholds: lab/bench.py, top of file.
