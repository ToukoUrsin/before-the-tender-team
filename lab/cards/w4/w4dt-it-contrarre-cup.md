# DEAD: Italy: decision to contract quoting the project code (CUP), then the tender with that code

**Idea.** The decision to contract for a public work quotes the project code CUP; the tender code issued next carries the same CUP.
**Rule.** If a decision to contract quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 60 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: DEAD.** not ahead of the tender: 57% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 1777 in the file, 1722 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 288 of 1722 (95% interval 15% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 75% (organisation level; after the signal: 76%; n=1722) |
| Baseline 2: matched organisations without the signal | 60% (181 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 1.00 (95% interval 0.97 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.26 (95% interval 1.20 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1130 of 1560 codes ever seen in a notice |
| Lead time (signal to tender) | median 12.0 days; middle half 5.0 to 25.0; 20% at least 30 days ahead (n=288) |
| Real tenders in scope | 4937; caught 281 (5.7%); missed 4656 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1746 | 14% (239) | 4.7% (230 of 4937) | 1.05 |
| balanced | 60 | 1722 | 17% (288) | 5.7% (281 of 4937) | 1.00 |
| wide | 120 | 1674 | 22% (362) | 7.3% (362 of 4937) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1722 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 15% to 19% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 752 of 1126 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.97 to 1.04) over a baseline of 75%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1769 of 1777 dates are estimates; scored 7 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 57% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 12.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-31: before 16% (198 of 1206), after 17% (90 of 516)

## Leakage
- Signals with any linked tender: 1126. Tender on or before the signal (and none after): 641. Same procedure as the signal: 0. Share not ahead: 57%.
- Hits inside 7 days: 89 (31%). Signals dated by an archive copy or an estimate: 1769. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1560; already in a notice on or before the signal date: 1130; only ever in awards, direct awards or prior notices (no call): 434.

## Out of time
- cut 2025-03-31: before 16% (198 of 1206), after 17% (90 of 516). Holds.

## Organisations
- 93 organisations in the signals, 93 found as buyers in the corpus (42 exact name, 0 by name inside name, 0 by key words, 51 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-12: COMUNE DI FORMIGINE, APPALTO DEI LAVORI PER INTERVENTO DI RIQUALIFICAZIONE DEL PARCO DELLO SPORT DI FORMIGINE (INTERVENTO SU IMPIANTO TENNIS). DETERMINA A CONTRARRE. CUP E19H20000020004 (E19H20000020004). [source](https://www.opendata.maggioli.cloud/dataset/28d1a72e-60cd-435e-a4ae-2448809fe27e/resource/5324fe28-952f-4a03-b860-a0687efc7fec/download/comune-di-formigine-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 60 days. Window closes 2023-07-11.  
  **Happened** 2023-05-24, 12 days later: UNIONE DEI COMUNI DEL DISTRETTO CERAMICO, LAVORI PER INTERVENTO DI RIQUALIFICAZIONE DEL PARCO DELLO SPORT DI FORMIGINE. [anac:9826981941](https://dettaglio-cig.anticorruzione.it/cig/9826981941)
- **Saw** 2023-08-09: COMUNE DI SCANDIANO, P.N.R.R. M.5 – C.2 – INVESTIMENTO 2.1 PROGETTI DI “RIGENERAZIONE URBANA”. RISTRUTTURAZIONE EDILIZIA E RIFUNZIONALIZZAZIONE DEL CAPANNONE NORD EX DEPOSITO MILITARE IN VIA DIAZ 18 A SCANDIANO AL FINE DI OSPITARE SERVIZI PUBBLICI E/O DI INTERESSE PUBBLICO IN AMBITO SOCIO CULTURALE ED EDUCATIVO PER LA R (I63D21000540001). [source](https://www.opendata.maggioli.cloud/dataset/29cb750b-72b6-4276-be85-c531aeb998af/resource/2eb99b59-17de-4ea4-8e94-0b107d76046c/download/comune-di-scandiano-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a decision to contract quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 60 days. Window closes 2023-10-08.  
  **Happened** 2023-08-14, 5 days later: COMUNE DI SCANDIANO, PROCEDURA NEGOZIATA AI SENSI DELL'ART. 1, COMMA 2, LETTERA B) DELLA LEGGE 120/2020, COME MODIFICATA DAL D.L. 77/2021 CONVERTITO, CON MODIFICAZIONI, NELLA LEGGE 29 LUGLIO 2021, N. 108, PER L'AFFIDAMENTO DEI LAVORI 'RISTRUTTURAZIONE EDILIZIA E RIFUNZIONALIZZAZIONE DEL CAPANNONE NORD EX DEPOSITO MILITARE IN VIA DIAZ 18 A SCANDIANO AL FINE DI OSPITARE SERVIZI PUBBLICI E/O DI INTERESSE PUBBLICO IN AMBITO SOCIO CULTURALE ED EDUCATIVO PER LA RIDUZIONE DI FENOMENI DI MARGINALIZZAZIONE E DEGRADO SOCIALE - (1 STRALCIO). - APPALTO FINANZIATO CON RISORSE DEL PNRR ALLA M 5 - C 2 INVESTIMENTO 2.1 INVESTIMEN. [anac:A00410E024](https://dettaglio-cig.anticorruzione.it/cig/A00410E024)
- **Saw** 2025-03-06: COMUNE DI MASCALUCIA, PIANO NAZIONALE DI RIPRESA E RESILIENZA MISSIONE 4: ISTRUZIONE E RICERCA Componente 1 – Potenziamento dell’offerta dei servizi di istruzione: dagli asili nido alle Università Investimento 1.2: Piano di estensione del tempo pieno e mense finanziato dall’Unione europea – Next Generation EU “Progetto d (J65E24000190006). [source](https://www.opendata.maggioli.cloud/dataset/62d05a35-a6ce-4b16-a102-95a32d873e8b/resource/08256fe9-a1b5-4467-afd4-3364f196bd15/download/comune-di-mascalucia-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a decision to contract quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 60 days. Window closes 2025-05-05.  
  **Happened** 2025-03-31, 25 days later: COMUNE DI MASCALUCIA, PIANO NAZIONALE DI RIPRESA E RESILIENZA MISSIONE 4 ISTRUZIONE E RICERCA COMPONENTE 1 POTENZIAMENTO OFFERTA DEI SERVIZI DI ISTRUZIONE DAGLI ASILI NIDO ALLE UNIVERSITÀ INVESTIMENTO 1 2 PIANO DI ESTENSIONE DEL TEMPO PIENO E MENSE FINANZIATO DA UNIONE EUROPEA NEXT GENERATION EU PROGETTO DI REALIZZAZIONE MENSA AL PLESSO CENTRALE DELL'ICS LEONARDO DA VINCI | PIANO NAZIONALE DI RIPRESA E RESILIENZA MISSIONE 4: ISTRUZIONE E RICERCA COMPONENTE 1 – POTENZIAMENTO DELL'OFFERTA DEI SERVIZI DI ISTRUZIONE: DAGLI ASILI NIDO ALLE UNIVERSITÀ INVESTIMENTO 1.2: PIANO DI ESTENSIONE DEL TEMPO PIENO E MENSE FINANZIA. [anac:B646B299E0](https://dettaglio-cig.anticorruzione.it/cig/B646B299E0)
- **Saw** 2025-04-02: COMUNE DI COMACCHIO, RICHIESTA ALLA CENTRALE UNICA DI COMMITTENZA DI INDIZIONE DELLA GARA RELATIVA ALLA PROCEDURA APERTA AI SENSI DELL’ART. 71, DEL D.LGS. N. 36/2023, INERENTE L’APPALTO PER L'ESECUZIONE DEI LAVORI DI: “MESSA IN SICUREZZA, A CAUSA DI ELEVATO RISCHIO IDROGEOLOGICO, DELLE SPONDE DEL CANALE LOMBARDO IN COMU (D58H22001360001). [source](https://www.opendata.maggioli.cloud/dataset/c7671890-0292-4e06-aa74-fe36c6a5cf09/resource/8ff0041c-b206-468c-a95c-e2cb3a106efb/download/comune-di-comacchio-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 60 days. Window closes 2025-06-01.  
  **Happened** 2025-05-16, 44 days later: COMUNE DI COMACCHIO, PROCEDURA APERTA PER L'APPALTO DEI LAVORI DI MESSA IN SICUREZZA, A CAUSA DI ELEVATO RISCHIO IDROGEOLOGICO, DELLE SPONDE DEL CANALE LOMBARDO IN COMUNE DI COMACCHIO - RIF. D.M. DELL'INTERNO DEL 25/07/2022 - MISURA M2C4I.2.2, ART. 1, COMMA 139 E SS. L.N. 145/2018 | LAVORI DI MESSA IN SICUREZZA DELLE SPONDE DEL CANALE LOMBARDO. [anac:B6DEFFC834](https://dettaglio-cig.anticorruzione.it/cig/B6DEFFC834)
- **Saw** 2026-05-20: COMUNE DI CHIAVARI, LAVORI DI MANUTENZIONE STRAORDINARIA ALLA PAVIMENTAZIONE STRADALE IN CONGLOMERATO BITUMINOSO DI ALCUNE VIE CITTADINE - 2026. CUP J27H26000190004. APPROVAZIONE PROGETTO ESECUTIVO E DETERMINA A CONTRARRE. (J27H26000190004). [source](https://www.opendata.maggioli.cloud/dataset/548856b4-da02-494f-a5f7-687f219634ce/resource/d48df374-b116-4ebb-825e-bc43e78a985e/download/open-data-comune-di-chiavari-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract quotes a CUP project code, expect a competitive procedure quoting that exact CUP in the national contract register (ANAC) within 60 days. Window closes 2026-07-19.  
  **Happened** 2026-05-22, 2 days later: COMUNE DI CHIAVARI, LAVORI DI MANUTENZIONE STRAORDINARIA ALLA PAVIMENTAZIONE STRADALE IN CONGLOMERATO BITUMINOSO DI ALCUNE VIE CITTADINE - 2026. [anac:BBC462A3C2](https://dettaglio-cig.anticorruzione.it/cig/BBC462A3C2)

Signals with no tender (false alarms): 2023-03-06 COMUNE DI VALMADRERA (G65E22000030006); 2024-02-20 COMUNE DI CAROVIGNO (B91F22003680006); 2025-12-12 COMUNE DI ORISTANO (F17E20000150001).
Tenders with no signal (misses): [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30; [ted:750443-2026](https://ted.europa.eu/en/notice/-/detail/750443-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
