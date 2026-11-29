# DEAD: Italy: decision to contract quoting the tender code (CIG), then the tender

**Idea.** The decision to contract quotes the tender code CIG; the same code appears on the tender.
**Rule.** If a decision to contract quotes a CIG code, expect a competitive procedure with that exact code in the national contract register (ANAC) within 60 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: DEAD.** not ahead of the tender: 87% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 3063 in the file, 2986 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.5%: 74 of 2986 (95% interval 2.0% to 3.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 79% (organisation level; after the signal: 78%; n=2986) |
| Baseline 2: matched organisations without the signal | 58% (187 control organisations) |
| Same organisations, same length of time just before the signal | 81% |
| Lift over random days | 0.99 (95% interval 0.96 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.35 (95% interval 1.31 to 1.40) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 965 of 1109 codes ever seen in a notice |
| Lead time (signal to tender) | median 8.0 days; middle half 4.2 to 22.0; 19% at least 30 days ahead (n=74) |
| Real tenders in scope | 4819; caught 58 (1.2%); missed 4761 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3018 | 2.0% (61) | 1.1% (52 of 4819) | 1.01 |
| balanced | 60 | 2986 | 2.5% (74) | 1.2% (58 of 4819) | 0.99 |
| wide | 120 | 2917 | 2.7% (78) | 1.3% (62 of 4819) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2986 scoreable signals (need 30)
- FAIL **hit rate**: 2.5%, 95% interval 2.0% to 3.1% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 523 of 598 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.96 to 1.01) over a baseline of 79%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3052 of 3063 dates are estimates; scored 7 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 87% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-27: before 3.4% (72 of 2091), after 0.2% (2 of 895)

## Leakage
- Signals with any linked tender: 598. Tender on or before the signal (and none after): 520. Same procedure as the signal: 0. Share not ahead: 87%.
- Hits inside 7 days: 29 (39%). Signals dated by an archive copy or an estimate: 3052. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1109; already in a notice on or before the signal date: 965; only ever in awards, direct awards or prior notices (no call): 511.

## Out of time
- cut 2025-01-27: before 3.4% (72 of 2091), after 0.2% (2 of 895). Does not hold.

## Organisations
- 90 organisations in the signals, 90 found as buyers in the corpus (41 exact name, 0 by name inside name, 0 by key words, 49 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-24: COMUNE DI MILAZZO, DETERMINA A CONTRARRE PER L'AFFIDAMENTO MEDIANTE ACCORDO QUADRO EX ART. 54 DEL D.LGS.VO N. 50/2016 E SS.MM.II. DEI LAVORI DI MANUTENZIONE DEGLI IMMOBILI COMUNALI. APPROVAZIONE PERIZIA ED ATTI DI GARA. CIG 9705940B0F. (9705940B0F). [source](https://www.opendata.maggioli.cloud/dataset/9fb9318c-9e24-4ab7-9e6f-9c1da38aa5b1/resource/cf096894-2e91-4bf6-a52a-aa56800e2604/download/comune-di-milazzo-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a decision to contract quotes a CIG code, expect a competitive procedure with that exact code in the national contract register (ANAC) within 60 days. Window closes 2023-05-23.  
  **Happened** 2023-03-28, 4 days later: COMUNE DI MILAZZO, LAVORI DI MANUTENZIONE DEGLI IMMOBILI COMUNALI - ACCORDO QUADRO EX ART. 54 DEL CODICE DEI CONTRATTI. . [anac:9705940B0F](https://dettaglio-cig.anticorruzione.it/cig/9705940B0F)
- **Saw** 2023-05-16: COMUNE DI ARZIGNANO, AFFIDAMENTO DEL SERVIZIO DI TRASPORTO SCOLASTICO PER GLI ANNI SCOLASTICI 2023/2024 - 2024/2025 – 2025/2026 – DETERMINAZIONE A CONTRATTARE ED APPROVAZIONE DOCUMENTAZIONE DI GARA CIG 97070005CE - CIG 9708272F7B - CIG 97083049E5 - CIG 9708599D55 - CIG 97086252CD - CIG 9708638D84. (97086252CD). [source](https://www.opendata.maggioli.cloud/dataset/6910cd52-a93f-4e10-8e7b-5a8bd038e566/resource/f1aaf6c0-8e0a-40f0-8af7-e411fb0f581c/download/comune-di-arzignano-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a decision to contract quotes a CIG code, expect a competitive procedure with that exact code in the national contract register (ANAC) within 60 days. Window closes 2023-07-15.  
  **Happened** 2023-06-16, 31 days later: AMMINISTRAZIONE COMUNALE DI ARZIGNANO, APPALTO SERVIZIO DI TRASPORTO SCOLASTICO - PERIODO SETTEMBRE 2023 - GIUGNO 2026 | LOTTO 5. [anac:97086252CD](https://dettaglio-cig.anticorruzione.it/cig/97086252CD)
- **Saw** 2023-07-11: COMUNE DI MENTANA, INTERVENTO FINANZIATO DALL'UNIONE EUROPEA – NEXT_GENERATION_EU. LAVORI DI RIQUALIFICAZIONE DEL CENTRO STORICO DI MENTANA - VIA III NOVEMBRE E ZONE LIMITROFE - C.U.P.: J33D21002010001 - (PNRR, M5-C2-INV.2.1). DETERMINAZIONE A CONTRARRE E APPROVAZIONE DEGLI ATTI RELATIVI ALLA PROCEDURA DI AFFIDAMENTO  (99226161C3). [source](https://www.opendata.maggioli.cloud/dataset/4ffdebe7-7a31-4434-a26a-3c686784c4f5/resource/cceb85ff-fe25-49c2-b249-6b48a92c0bf8/download/comune-di-mentana-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract quotes a CIG code, expect a competitive procedure with that exact code in the national contract register (ANAC) within 60 days. Window closes 2023-09-09.  
  **Happened** 2023-07-13, 2 days later: CUC-IX COMUNITA' MONTANA DEL LAZIO, LAVORI DI RIQUALIFICAZIONE NEL CENTRO STORICO DI MENTANA - VIA TRE NOVEMBRE E ZONE LIMITROFE. [anac:99226161C3](https://dettaglio-cig.anticorruzione.it/cig/99226161C3)
- **Saw** 2023-10-23: COMUNE DI CASTELFRANCO PIANDISCO , DETERMINA A CONTRARRE AI SENSI DELL’ART. 17 COMMA 1 DEL D.LGS. N. 36/2023, PER LA PROCEDURA EX ART. 50 COMMA 1 LETT. E D.LGS. 36/2023, PER L’INDIVIDUAZIONE DI FIGURE PROFESSIONALI DA AFFIANCARE ALL’EQUIPE MULTIDISCIPLINARE IN RIFERIMENTO AL PNRR MISSIONE 5 - COMPONENTE 2 - INVESTIMENTO 1 - SOSTEGNO  (A00D7CA3F6). [source](https://www.opendata.maggioli.cloud/dataset/72a67c7c-48cc-471f-9d16-024638755935/resource/754e9ca2-5efd-4c14-b7c4-195d20a1acae/download/comune-di-castelfranco-piandisco-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract quotes a CIG code, expect a competitive procedure with that exact code in the national contract register (ANAC) within 60 days. Window closes 2023-12-22.  
  **Happened** 2023-11-14, 22 days later: UNIONE DEI COMUNI DEL PRATOMAGNO, AFFIDAMENTO DI SERVIZI ASSISTENZA SOCIALE  | AFFIDAMENTO DI SERVIZI ASSISTENZA SOCIALE. [anac:A00D7CA3F6](https://dettaglio-cig.anticorruzione.it/cig/A00D7CA3F6)
- **Saw** 2023-12-19: COMUNE DI ANDRIA, DECISIONE A CONTRARRE AI SENSI DEGLI ARTT. 17, COMMA 1, 71 E 225 COMMA 8 DEL D.LGS. N. 36/2023 - PROPOSTA ID-322 DENOMINATA “A.C.Q.U.A." - ABITAZIONI SOSTENIBILI, CUCITURE E QUALITA’ URBANA, AREE VERDI PER ANDRIA CENTRALE”, CUP: B81B21000800001 - CIG: A03C108240 (A03C108240). [source](https://www.opendata.maggioli.cloud/dataset/ff7cd702-cdda-4a4c-acdd-292bb5c616da/resource/5564c9b7-ccc2-4357-a6ed-04d802460174/download/comune-di-andria-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract quotes a CIG code, expect a competitive procedure with that exact code in the national contract register (ANAC) within 60 days. Window closes 2024-02-17.  
  **Happened** 2023-12-27, 8 days later: CITTA' DI ANDRIA – Servizio Pianificazione Urbanistica e Controllo del Territorio, PROGRAMMA “A.C.Q.U.A., ABITAZIONI SOSTENIBILI, CUCITURE E QUALITA’ URBANA, AREE VERDI PER ANDRIA CENTRALE” – PROPOSTA ID-322. [ted:790788-2023](https://ted.europa.eu/en/notice/-/detail/790788-2023)

Signals with no tender (false alarms): 2023-10-16 COMUNE DI VALMADRERA (A018324B52); 2023-05-16 COMUNE DI COLOGNO MONZESE (ZBC3B0830C); 2025-10-10 COMUNE DI ARZIGNANO (B7B7A57F1D).
Tenders with no signal (misses): [anac:BD95676121](https://dettaglio-cig.anticorruzione.it/cig/BD95676121) 2026-10-30; [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
