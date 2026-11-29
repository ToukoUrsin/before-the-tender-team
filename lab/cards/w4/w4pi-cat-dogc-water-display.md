# PROVEN: Catalonia: water agency project put on public display in the official gazette

**Idea.** Before the water agency can build, it must publish the project and the list of affected land in the regional gazette, then publish the approval; the works tender for the same project follows.
**Rule.** If the Catalan Water Agency puts a construction project on public display in the DOGC (project and list of affected land, project key printed), expect its works tender for the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Diari Oficial de la Generalitat de Catalunya (DOGC), daily summaries from the gazette's own summary service

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 129 in the file, 100 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 33 of 100 (95% interval 25% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 33%; n=100) |
| Baseline 2: matched organisations without the signal | 0.2% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 15.49 (95% interval 4.03 to 59.57) |
| Lift over matched organisations | 47.86 (95% interval 4.56 to 502.25) |
| Lead time (signal to tender) | median 406.0 days; middle half 321.0 to 569.0; 100% at least 30 days ahead (n=33) |
| Real tenders in scope | 118; caught 40 (34%); missed 78 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 14% (16) | 14% (17 of 118) | 4.48 |
| balanced | 730 | 100 | 33% (33) | 34% (40 of 118) | 15.49 |
| wide | 1095 | 81 | 41% (33) | 43% (51 of 118) | 67.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 100 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 25% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 15.49 (95% interval 4.03 to 59.57) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 47.86 (95% interval 4.56 to 502.25) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 406.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-03: before 27% (19 of 70), after 47% (14 of 30)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-03: before 27% (19 of 70), after 47% (14 of 30). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-31: Agència Catalana de l'Aigua, ANUNCI d'informació pública del Projecte constructiu d'ampliació i millora del sistema d'auscultació de la presa de Foix, al terme municipal de Castellet i la Gornal, i de la llista dels béns i els drets afectats per les obres, clau LAB.00709/01.P-AP22-01. (LAB.00709/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=924242&type=01&language=ca_ES)  
  **Predicted** If the Catalan Water Agency puts a construction project on public display in the DOGC (project and list of affected land, project key printed), expect its works tender for the same project within 730 days. Window closes 2024-03-30.  
  **Happened** 2023-05-11, 406 days later: Agència Catalana de l'Aigua, EXECUCIÓ  DE LES OBRES D'AMPLIACIÓ I MILLORA DEL SISTEMA D'AUSCULTACIÓ DE LA PRESA DE FOIX. TM DE CASTELLET I LA GORNAL EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA - FINANÇAT PER LA UE - NEXT GENERATION. [pscp:ACA:CTN2300206](https://contractaciopublica.cat/ca/detall-publicacio/8fd53c0b-ef7a-429f-be68-872796ef331a/200101531)
- **Saw** 2022-12-16: Agència Catalana de l'Aigua, ANUNCI d'informació pública del Projecte d'implantació del pla d'emergències a la presa de la Llosa del Cavall, als termes municipals de Navès, Lladurs, Olius i Clariana de Cardener, i de la llista dels béns i els drets afectats per les obres, clau LAB.00703/01.P-AP21-01. (LAB.00703/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=945497&type=01&language=ca_ES)  
  **Predicted** If the Catalan Water Agency puts a construction project on public display in the DOGC (project and list of affected land, project key printed), expect its works tender for the same project within 730 days. Window closes 2024-12-15.  
  **Happened** 2024-08-26, 619 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES D'IMPLANTACIÓ DEL PLA D'EMERGÈNCIES A LA PRESA DE LA LLOSA DEL CAVALL AL TM NAVÈS, LLADURS, OLIUS I CLARIANA DE CARDENER. [pscp:ACA:CTN2400351](https://contractaciopublica.cat/ca/detall-publicacio/ac6eb5c1-bb03-4d59-96c7-1845332c1994/300230406)
- **Saw** 2023-02-28: Agència Catalana de l'Aigua, ANUNCI d'informació pública del "Projecte de millora de la inundabilitat de l'estany i séquia de Sils, al terme municipal de Sils", en el marc del Pla de Recuperació, Transformació i Resiliència - finançat per la UE - Next Generation EU, i de la llista dels béns i els drets afectats per les obres, c (LME.00147/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=953334&type=01&language=ca_ES)  
  **Predicted** If the Catalan Water Agency puts a construction project on public display in the DOGC (project and list of affected land, project key printed), expect its works tender for the same project within 730 days. Window closes 2025-02-27.  
  **Happened** 2024-01-15, 321 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE MILLORA DE LA INUNDABILITAT DE L'ESTANY I SÈQUIA DE SILS. TM DE SILS EN EL MARC DEL PLA DE RECUPERACIÓ, TRA NSFORMACIÓ I RESILIÈNCIA - FINANÇAT PER LA UE - NEXT GENERATION EU. [pscp:ACA:CTN2300712](https://contractaciopublica.cat/ca/detall-publicacio/a0fe6d65-59f7-4bc2-b847-1ba98256e56b/300045370)
- **Saw** 2023-04-17: Agència Catalana de l'Aigua, ANUNCI d'informació pública del Projecte constructiu de nova estació d'aforament EA058, al riu Brugent, als termes municipals de la Riba i Vilaverd, i de la llista dels béns i els drets afectats per les obres, clau LAB.00715/01.P-AP23-01. (LAB.00715/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=957669&type=01&language=ca_ES)  
  **Predicted** If the Catalan Water Agency puts a construction project on public display in the DOGC (project and list of affected land, project key printed), expect its works tender for the same project within 730 days. Window closes 2025-04-16.  
  **Happened** 2024-11-06, 569 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE LA NOVA ESTACIÓ D'AFORAMENT EA058 AL RIU BRUGENT AL TM DE LA RIBA I VILAVERD EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA-FINANÇAT PER LA UE-NEXT GENERATION EU. [pscp:ACA:CTN2400359](https://contractaciopublica.cat/ca/detall-publicacio/5b351a00-075d-45c3-a772-e0b33548b726/300386702)
- **Saw** 2024-10-18: Agència Catalana de l'Aigua, ANUNCI d'informació pública del Projecte constructiu de millores dels col·lectors de l'estació depuradora d'aigües residuals de Cassà de la Selva, als termes municipals de Cassà de la Selva i Llagostera, i de la llista dels béns i els drets afectats per les obres (clau LSA.00062/02.P-AP24-01). (LSA.00062/02). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=997445&type=01&language=ca_ES)  
  **Predicted** If the Catalan Water Agency puts a construction project on public display in the DOGC (project and list of affected land, project key printed), expect its works tender for the same project within 730 days. Window closes 2026-10-18.  
  **Happened** 2025-06-06, 231 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE MILLORES DELS COL·LECTORS DE L'ESTACIÓ DEPURADORA D'AIGÜES RESIDUALS DE CASSÀ DE LA SELVA-LLAGOSTERA AL TM DE CASSÀ DE LA SELVA I LLAGOSTERA. [pscp:ACA:CTN2500119](https://contractaciopublica.cat/ca/detall-publicacio/79eed2e8-2756-4ac6-85be-c8ce6a168782/300498786)

Signals with no tender (false alarms): 2021-04-07 Agència Catalana de l'Aigua (LSA.00027/02); 2021-12-10 Agència Catalana de l'Aigua (LME.00065/01); 2022-11-08 Agència Catalana de l'Aigua (LSA.00157/02).
Tenders with no signal (misses): [pscp:ACA:CTN2600179](https://contractaciopublica.cat/ca/detall-publicacio/b6f426ef-d0ad-4b29-9d52-eca760c19899/300853922) 2026-08-03; [pscp:ACA:CTN2600123](https://contractaciopublica.cat/ca/detall-publicacio/024549ec-c7cf-437e-99ea-3311ff17e4bb/300843038) 2026-07-23; [pscp:ACA:CTN2600244](https://contractaciopublica.cat/ca/detall-publicacio/eb0dccb4-f644-42ae-97fd-0fe22540b05f/300838458) 2026-07-15.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-05-25 to 2026-11-16; plus lab/corpus_extra/w4pi-cat-aca-tenders.jsonl (873 tenders). Thresholds: lab/bench.py, top of file.
