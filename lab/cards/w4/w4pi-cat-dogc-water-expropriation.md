# PARTIAL: Catalonia: land occupation dates set for a water agency project

**Idea.** Before the water agency can build, it must publish the project and the list of affected land in the regional gazette, then publish the approval; the works tender for the same project follows.
**Rule.** If the DOGC publishes the dates for the occupation records (actes prèvies a l'ocupació) of a Catalan Water Agency project (project key printed), expect its works tender for the same project within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Diari Oficial de la Generalitat de Catalunya (DOGC), daily summaries from the gazette's own summary service

**Verdict: PARTIAL.** fails: hit rate (7.5%, 95% interval 3.0% to 18% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 9.00 (95% interval 0.50 to 163.13) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 9.00 (95% interval 0.50 to 163.13) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 64 in the file, 53 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.5%: 4 of 53 (95% interval 3.0% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 7.5%; n=53) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 9.00 (95% interval 0.50 to 163.13) |
| Lift over matched organisations | 9.00 (95% interval 0.50 to 163.13) |
| Lead time (signal to tender) | median 134.5 days; middle half 79.2 to 189.5; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 110; caught 5 (4.5%); missed 105 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 62 | 4.8% (3) | 2.7% (3 of 110) | 7.00 |
| balanced | 365 | 53 | 7.5% (4) | 4.5% (5 of 110) | 9.00 |
| wide | 730 | 45 | 6.7% (3) | 5.5% (6 of 110) | 7.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 53 scoreable signals (need 30)
- FAIL **hit rate**: 7.5%, 95% interval 3.0% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 9.00 (95% interval 0.50 to 163.13) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 9.00 (95% interval 0.50 to 163.13) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 134.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-08: before 5.4% (2 of 37), after 12% (2 of 16)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-08: before 5.4% (2 of 37), after 12% (2 of 16). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-17: Agència Catalana de l'Aigua, EDICTE de 13 de març de 2023, pel qual es dona publicitat a la Resolució de 22 de febrer de 2023 del director de l'Agència Catalana de l'Aigua, que assenyala el lloc, el dia i l'hora per a la redacció de les actes prèvies a l'ocupació de les finques afectades per l'execució del Projecte constructiu  (LAB.00707/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=955126&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the dates for the occupation records (actes prèvies a l'ocupació) of a Catalan Water Agency project (project key printed), expect its works tender for the same project within 365 days. Window closes 2024-03-16.  
  **Happened** 2023-06-02, 77 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE D'AMPLIACIÓ I MILLORA DEL SISTEMA D'AUSCULTACIÓ DE LA PRESA DE SANT PONÇ. TM CLARIANA DE CARDENER EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA - FINANÇAT PER LA UE - NEXT GENERATION EU. [pscp:ACA:CTN2300246](https://contractaciopublica.cat/ca/detall-publicacio/961c8c7c-18ed-482b-9ee2-30d3fc0ff4ab/200103794)
- **Saw** 2024-03-25: Agència Catalana de l'Aigua, EDICTE d'11 de març de 2024, pel qual es dona publicitat a la Resolució de 5 de març de 2024, del director de l'Agència Catalana de l'Aigua, que assenyala el lloc, el dia i l'hora per a la redacció d'actes prèvies a l'ocupació de les finques afectades per l'execució del Projecte d'implantació del pl (LAB.00705/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=981737&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the dates for the occupation records (actes prèvies a l'ocupació) of a Catalan Water Agency project (project key printed), expect its works tender for the same project within 365 days. Window closes 2025-03-25.  
  **Happened** 2024-09-30, 189 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES D'IMPLANTACIÓ DEL PLA D'EMERGÈNCIES A LA PRESA DE FOIX AL TM DE CASTELLET I LA GORNAL I CUBELLES. [pscp:ACA:CTN2400345](https://contractaciopublica.cat/ca/detall-publicacio/7c2faba2-35bf-48d7-8bab-2b51c640dd82/300276113)
- **Saw** 2024-04-29: Agència Catalana de l'Aigua, EDICTE de 17 d'abril de 2024, pel qual es dona publicitat a la Resolució de 15 d'abril de 2024, del director de l'Agència Catalana de l'Aigua, que assenyala el lloc, el dia i l'hora per a la redacció d'actes prèvies a l'ocupació de les finques afectades per l'execució del Projecte constructiu de la  (LAB.00715/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=984467&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the dates for the occupation records (actes prèvies a l'ocupació) of a Catalan Water Agency project (project key printed), expect its works tender for the same project within 365 days. Window closes 2025-04-29.  
  **Happened** 2024-11-06, 191 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE LA NOVA ESTACIÓ D'AFORAMENT EA058 AL RIU BRUGENT AL TM DE LA RIBA I VILAVERD EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA-FINANÇAT PER LA UE-NEXT GENERATION EU. [pscp:ACA:CTN2400359](https://contractaciopublica.cat/ca/detall-publicacio/5b351a00-075d-45c3-a772-e0b33548b726/300386702)
- **Saw** 2025-05-05: Agència Catalana de l'Aigua, Edicte de 16 d'abril de 2025, pel qual es dona publicitat a la Resolució de 9 d'abril de 2025, del director de l'Agència Catalana de l'Aigua, que assenyala el lloc, el dia i l'hora per a la redacció d'actes prèvies a l'ocupació de les finques afectades per l'execució del Projecte constructiu de la n (LAB.00716/01). [source](https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=1013118&type=01&language=ca_ES)  
  **Predicted** If the DOGC publishes the dates for the occupation records (actes prèvies a l'ocupació) of a Catalan Water Agency project (project key printed), expect its works tender for the same project within 365 days. Window closes 2026-05-05.  
  **Happened** 2025-07-24, 80 days later: Agència Catalana de l'Aigua, EXECUCIÓ DE LES OBRES DE LA NOVA ESTACIÓ D’AFORAMENT EA114 AL RIU FLUVIÀ AL TM DE SANT MIQUEL DE FLUVIÀ, SANT MORI I GARRIGÀS - EN EL MARC DEL PLA DE RECUPERACIÓ, TRANSFORMACIÓ I RESILIÈNCIA - FINANÇAT PER LA UE - NEXT GENERATION EU. [pscp:ACA:CTN2500232](https://contractaciopublica.cat/ca/detall-publicacio/220a9d95-6f62-4691-9af6-5866f1bced42/300522758)

Signals with no tender (false alarms): 2021-05-31 Agència Catalana de l'Aigua (LME.00064/01); 2023-05-09 Agència Catalana de l'Aigua (LME.00065/01); 2024-04-02 Agència Catalana de l'Aigua (LSA.00164/02).
Tenders with no signal (misses): [pscp:ACA:CTN2600179](https://contractaciopublica.cat/ca/detall-publicacio/b6f426ef-d0ad-4b29-9d52-eca760c19899/300853922) 2026-08-03; [pscp:ACA:CTN2600123](https://contractaciopublica.cat/ca/detall-publicacio/024549ec-c7cf-437e-99ea-3311ff17e4bb/300843038) 2026-07-23; [pscp:ACA:CTN2600217](https://contractaciopublica.cat/ca/detall-publicacio/7f74a692-6e0c-4eb0-9993-4fe357c05666/300843055) 2026-07-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-05-25 to 2026-11-16; plus lab/corpus_extra/w4pi-cat-aca-tenders.jsonl (873 tenders). Thresholds: lab/bench.py, top of file.
