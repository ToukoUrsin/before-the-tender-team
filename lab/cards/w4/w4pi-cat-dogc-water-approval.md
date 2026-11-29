# PROVEN: Catalonia: water agency project approved (notice in the official gazette)

**Idea.** Before the water agency can build, it must publish the project and the list of affected land in the regional gazette, then publish the approval; the works tender for the same project follows.
**Rule.** If the DOGC publishes the notice of the resolution approving a construction project of the Catalan Water Agency (project key printed), expect its works tender for the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Diari Oficial de la Generalitat de Catalunya (DOGC), daily summaries from the gazette's own summary service

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 129 in the file, 95 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 29 of 95 (95% interval 22% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 31%; n=95) |
| Baseline 2: matched organisations without the signal | 0.2% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 59.00 (95% interval 3.66 to 951.88) |
| Lift over matched organisations | 42.14 (95% interval 4.01 to 443.37) |
| Lead time (signal to tender) | median 281.0 days; middle half 201.0 to 418.0; 100% at least 30 days ahead (n=29) |
| Real tenders in scope | 118; caught 39 (33%); missed 79 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 116 | 22% (26) | 24% (28 of 118) | 20.46 |
| balanced | 730 | 95 | 31% (29) | 33% (39 of 118) | 59.00 |
| wide | 1095 | 75 | 27% (20) | 35% (41 of 118) | 41.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 95 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 22% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 59.00 (95% interval 3.66 to 951.88) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 42.14 (95% interval 4.01 to 443.37) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 281.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-17: before 21% (14 of 66), after 52% (15 of 29)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-17: before 21% (14 of 66), after 52% (15 of 29). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-09: Agència Catalana de l'Aigua, EDICTE de 2 d'agost de 2021, de notificació de la resolució d'aprovació del Projecte d'obra per a la construcció de l'ampliació de l'estació depuradora d'aigües residuals de Calafell (Baix Penedès), clau LSA.00166/01.P1. (LSA.00166/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=908473&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the notice of the resolution approving a construction project of the Catalan Water Agency (project key printed), expect its works tender for the same project within 730 days. Window closes 2023-08-09.  
  **Happened** 2021-11-19, 102 days later: Agència Catalana de l'Aigua, REDACCIÓ DEL PROJECTE I EXECUCIÓ DE LES OBRES D'AMPLIACIÓ DE L'ESTACIÓ DEPURADORA D'AIGÜES RESIDUALS DE CALAFELL. TM DE CALAFELL. [pscp:ACA:CTN2100641](https://contractaciopublica.cat/ca/detall-publicacio/ed3bd452-6248-43a7-e9a4-c6377e20cca4/94584480)
- **Saw** 2023-04-28: Agència Catalana de l'Aigua, EDICTE de 21 d'abril de 2023, de notificació de la resolució d'aprovació del Projecte d'implantació del pla d'emergències de la presa de Darnius-Boadella, als termes municipals de Darnius i Boadella i les Escaules, i de la llista dels béns i els drets afectats per les obres, clau LAB.00701/01.P-AP22 (LAB.00701/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=958779&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the notice of the resolution approving a construction project of the Catalan Water Agency (project key printed), expect its works tender for the same project within 730 days. Window closes 2025-04-27.  
  **Happened** 2024-11-04, 556 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES D'IMPLANTACIÓ DEL PLA D'EMERGÈNCIES A LA PRESA DE DARNIUS-BOADELLA AL TM DARNIUS, BOADELLA I LES ESCAULES. [pscp:ACA:CTN2400348](https://contractaciopublica.cat/ca/detall-publicacio/4c0c2383-4e53-48be-b020-4213f0c0cd0d/300288487)
- **Saw** 2023-11-22: Agència Catalana de l'Aigua, EDICTE de 14 de novembre de 2023, de notificació de la resolució d'aprovació del Projecte de millora ecològica dels hàbitats de la riera Mujal, des de la Font Salada fins a la seva confluència amb el riu Llobregat, als termes municipals de Navàs i Balsareny, en el marc del pla de recuperació, transf (LME.00160/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=972418&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the notice of the resolution approving a construction project of the Catalan Water Agency (project key printed), expect its works tender for the same project within 730 days. Window closes 2025-11-21.  
  **Happened** 2024-06-10, 201 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE MILLORA ECOLÒGICA DELS HÀBITATS DE LA RIERA DEL MUJAL, DES DE LA FONT SALADA FINS A LA SEVA CONFLUÈNCIA AMB EL RIU LLOBREGAT AL TM DE NAVÀS I BALSARENY - EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA - FINANÇAT PER LA UNIÓ EUROPEA - NEXT GENERATION EU. [pscp:ACA:CTN2400204](https://contractaciopublica.cat/ca/detall-publicacio/77a13c80-bcfa-4723-abaf-78310efab225/300167476)
- **Saw** 2024-04-29: Agència Catalana de l'Aigua, EDICTE de 22 d'abril de 2024, de notificació de la resolució d'aprovació del Projecte de condicionament i millora de l'estació d'aforament EA056 a la riera d'Arbúcies, al terme municipal de Sant Feliu de Buixalleu (clau LAB.00718/01.P-AP23-01). (LAB.00718/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=984446&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the notice of the resolution approving a construction project of the Catalan Water Agency (project key printed), expect its works tender for the same project within 730 days. Window closes 2026-04-29.  
  **Happened** 2025-02-04, 281 days later: Agència Catalana de l'Aigua, EXECUCIÓ OBRES DE CONDICIONAMENT I MILLORA DE L'EA056 A LA RIERA D'ARBÚCIES. TM DE SANT FELIU DE BUIXALLEU EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA-FINANÇAT PER LA UE-NEXT GENERATION EU. [pscp:ACA:CTN2400360](https://contractaciopublica.cat/ca/detall-publicacio/cad40acf-2d0e-4709-82f1-e6c16c396621/300366360)
- **Saw** 2024-06-05: Agència Catalana de l'Aigua, EDICTE de 29 de maig de 2024, de notificació de la resolució d'aprovació del Projecte de recuperació del sistema inferior de terrasses del Baix Ter a l'illa d'Avall, al terme municipal de Jafre (clau LME.00158/01.P-AP23-01). (LME.00158/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=987251&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the notice of the resolution approving a construction project of the Catalan Water Agency (project key printed), expect its works tender for the same project within 730 days. Window closes 2026-06-05.  
  **Happened** 2025-07-28, 418 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE RECUPERACIÓ DEL SISTEMA INFERIOR DE TERRASSES DEL BAIX TER A L’ILLA D’AVALL, AL TM DE JAFRE, COFINANÇAT PEL FONS EUROPEU DE DESENVOLUPAMENT REGIONAL (FEDER) DE LA UNIÓ EUROPEA, EN EL MARC DEL PROGRAMA DEL FEDER DE CATALUNYA 2021- 2027. [pscp:ACA:CTN2400408](https://contractaciopublica.cat/ca/detall-publicacio/880e3c9b-3a26-4818-9fa3-3c7a70930135/300548977)

Signals with no tender (false alarms): 2021-01-21 Agència Catalana de l'Aigua (LSA.00046/01); 2022-02-04 Agència Catalana de l'Aigua (LSA.01446/01); 2022-12-01 Agència Catalana de l'Aigua (LAB.00687/01).
Tenders with no signal (misses): [pscp:ACA:CTN2600123](https://contractaciopublica.cat/ca/detall-publicacio/024549ec-c7cf-437e-99ea-3311ff17e4bb/300843038) 2026-07-23; [pscp:ACA:CTN2600244](https://contractaciopublica.cat/ca/detall-publicacio/eb0dccb4-f644-42ae-97fd-0fe22540b05f/300838458) 2026-07-15; [pscp:ACA:CTN2600111](https://contractaciopublica.cat/ca/detall-publicacio/020b1a2c-ce60-45ce-8e47-7540d89267cc/300832745) 2026-07-14.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-05-25 to 2026-11-16; plus lab/corpus_extra/w4pi-cat-aca-tenders.jsonl (873 tenders). Thresholds: lab/bench.py, top of file.
