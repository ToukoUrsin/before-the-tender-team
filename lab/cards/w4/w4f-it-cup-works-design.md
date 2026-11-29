# PARTIAL: Italy: project code (CUP) registered for a works project of EUR 2.16m to 5.404m (design-services tender expected) (all codes to 2026-11-14)

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (219 of 1925 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.31 (95% interval 2.21 to 2.40) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (10% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 11961 in the file, 5968 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 880 of 5968 (95% interval 14% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 77%; n=5446) |
| Baseline 2: matched organisations without the signal | 53% (733 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 2.31 (95% interval 2.21 to 2.40) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.45 (95% interval 1.41 to 1.50) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 577 of 3753 codes ever seen in a notice |
| Lead time (signal to tender) | median 230.0 days; middle half 85.0 to 378.0; 88% at least 30 days ahead (n=880) |
| Real tenders in scope | 33398; caught 1189 (3.6%); missed 32209 |
| Of those in Viran's dataset | 262 in scope, 0 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 5968 | 13% (786) | 3.3% (1012 of 30584) | 2.20 |
| balanced | 40000.0 | 5968 | 15% (880) | 3.6% (1189 of 33398) | 2.31 |
| wide | 0.0 | 5968 | 15% (896) | 3.5% (1248 of 35164) | 2.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5968 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 16% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 219 of 1925 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.31 (95% interval 2.21 to 2.40) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 11961 of 11961 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 10% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 230.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-22: before 15% (656 of 4252), after 13% (224 of 1716)

## Leakage
- Signals with any linked tender: 1925. Tender on or before the signal (and none after): 194. Same procedure as the signal: 0. Share not ahead: 10%.
- Hits inside 7 days: 14 (1.6%). Signals dated by an archive copy or an estimate: 11961. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3753; already in a notice on or before the signal date: 577; only ever in awards, direct awards or prior notices (no call): 1828.

## Out of time
- cut 2025-01-22: before 15% (656 of 4252), after 13% (224 of 1716). Holds.

## Organisations
- 11205 organisations in the signals, 10124 found as buyers in the corpus (1643 exact name, 2636 by name inside name, 274 by key words, 5571 by national id); 1081 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-19: UNIVERSITA' DEGLI STUDI DEL MOLISE, REALIZZAZIONE SPAZI PER SERVIZIO MENSA UNIVERSITARIA E AMPLIAMENTO SPAZI BIBLIOTECA STUDENTI ANCHE CON AREE ATTREZZATE PER PERSONE CON DISABILITÀ FISICHE ED INTELLETTIVO-RELAZIONALI*VIA DE SANCTIS, 1*REALIZZAZIONE SPAZI  [OPERE, IMPIANTI ED ATTREZZATURE PER ATTIVITA' PRODUTTIVE, E LA RICERCA E L'IMP (H39D24000020002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H39D24000020002)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-09-10.  
  **Happened** 2025-04-01, 378 days later: UNIVERSITA DEGLI STUDI DEL MOLISE, LAVORI DI POTENZIAMENTO E RIORGANIZZAZIONE DELLA STRUTTURA DEDICATA ALLA RISTORAZIONE COLLETTIVA A SERVIZIO DEL CAMPUS VAZZIERI DELL'UNIVERSITÀ DEGLI STUDI DEL MOLISE. [anac:B611E4B507:H39D24000020002](https://dettaglio-cig.anticorruzione.it/cig/B611E4B507)
- **Saw** 2024-04-30: MINISTERO DELLA CULTURA, CASTELLO ESTENSE (FE)*LARGO CASTELLO 1*INTERVENTO DI RESTAURO, RIPRISTINO E MIGLIORAMENTO SISMICO DEL CASTELLO ESTENSE [INFRASTRUTTURE SOCIALI / BENI CULTURALI] (F79D24000280001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F79D24000280001)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-22.  
  **Happened** 2024-12-16, 230 days later: AMMINISTRAZIONE PROVINCIALE DI FERRARA, LAVORI DI RIPARAZIONE E MIGLIORAMENTO STRUTTURALE POST-SISMA DEL CASTELLO ESTENSE DI FERRARA. [anac:B4CBA3EC24:F79D24000280001](https://dettaglio-cig.anticorruzione.it/cig/B4CBA3EC24)
- **Saw** 2024-05-01: FIRENZE PARCHEGGI, AGGIORNAMENTO E UPGRADE MEDIANTE FORNITURA CON POSA IN OPERA PER LAMMODERNAMENTO COMPLETO SISTEMI DI ESAZIONE SKIDATA*PIAZZA ANNIGONI 4*AGGIORNAMENTO E UPGRADE MEDIANTE FORNITURA CON POSA IN OPERA PER LAMMODERNAMENTO C [INFRASTRUTTURE DI TRASPORTO / TRASPORTO URBANO] (G16F24000040005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G16F24000040005)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-23.  
  **Happened** 2024-07-25, 85 days later: FIRENZE PARCHEGGI S.P.A., SERVIZIO DI AGGIORNAMENTO E UPGRADE MEDIANTE FORNITURA CON POSA IN OPERA PER L'AMMODERNAMENTO COMPLETO SISTEMI DI ESAZIONE SKIDATA DA AFFIDARE MEDIANTE AFFIDAMENTO DIRETTO AI SENSI DEL D.LGS. 36/2023. [anac:B2975ABEA9:G16F24000040005](https://dettaglio-cig.anticorruzione.it/cig/B2975ABEA9)
- **Saw** 2024-05-01: UNIVERSITÀ DEGLI STUDI DI SALERNO, UNIVERSITÀ DEGLI STUDI DI SALERNO - CAMPUS DI BARONISSI*VIA SALVATORE ALLENDE*RISTRUTTURAZIONE EDIFICIO CORPO C - CAMPUS DI BARONISSI [INFRASTRUTTURE SOCIALI / SOCIALI E SCOLASTICHE] (D13C23003960001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D13C23003960001)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-23.  
  **Happened** 2024-05-28, 27 days later: UNIVERSITA DEGLI STUDI DI SALERNO, RISTRUTTURAZIONE EDIFICIO CORPO C - CAMPUS DI BARONISSI. [anac:B1DFA4DA2D:D13C23003960001](https://dettaglio-cig.anticorruzione.it/cig/B1DFA4DA2D)
- **Saw** 2024-05-01: COMUNE DI BRISIGHELLA - RAVENNA -, STRADA COMUNALE VIA CAVINA*VIA CAVINA*SERIE DI MOVIMENTI FRANOSI SU VIA CAVINA NEL COMUNE DI BRISIGHELLA CHE HANNO INTERESSATO QUASI TUTTA LA SEDE STRADALE. STRADA CON LIMITAZIONI DI PERCORRIBILITÀ - ALLUVIONE MAGGIO 202 [INFRASTRUTTURE DI TRASPORTO / STRADALI] (H57H24000970002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H57H24000970002)  
  **Predicted** If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-10-23.  
  **Happened** 2025-08-08, 464 days later: CONSAP CONCESSIONARIA SERVIZI ASSICURATIVI PUBBLICI S.P.A., SERVIZI DI INGEGNERIA, AVENTE AD OGGETTO LE ATTIVITÀ PROGETTAZIONE E DIREZIONE DEI LAVORI NONCHÉ DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE , AI SENSI DELL' ART. 41 D. LGS. N. 36/2023 E RE. [anac:B7F27CEAFD:H57H24000970002](https://dettaglio-cig.anticorruzione.it/cig/B7F27CEAFD)

Signals with no tender (false alarms): 2024-01-10 soggetto privato (C25H22003670005); 2024-07-06 CITTA' METROPOLITANA DI BOLOGNA (C57H24001110001); 2025-01-18 COMUNE DI SASSANO - SALERNO - (J71J25000080001).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824816-2026](https://ted.europa.eu/en/notice/-/detail/824816-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/it-cup-works-design.json (same rule, codes generated 2024-01-01..2025-04-30)", "text": "PROVEN   it-cup-works-design                              n=5762   hit=0.1404  random=0.3306  lift=2.29  lead=231.0  caught=0.029"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-11-27; plus lab/corpus_extra/w4f-it-anac-cig-cup.jsonl (92227 tenders). Thresholds: lab/bench.py, top of file.
