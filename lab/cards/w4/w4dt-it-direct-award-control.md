# PARTIAL: Italy: direct award decisions (control group)

**Idea.** Control: a decision that awards directly should NOT be followed by a competition for the same object.
**Rule.** If a decision to contract awards directly (affidamento diretto), expect a competitive procedure of the same body with the same object words within 60 days (control: it should not happen).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Maggioli open-data portal: registers of officers' decisions (Provvedimenti dei dirigenti) of 103 Italian municipalities and provinces

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (0.8%, 95% interval 0.6% to 1.0% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.49 (95% interval 0.93 to 2.38) over a baseline of 0.5%; need 1.5 with the lower end above 1.2); fails: lead time (median 27.0 days (need 30)); fails: holds after the cut date (cut 2025-08-04: before 0.9% (38 of 4023), after 0.3% (5 of 1725))

| | |
|---|---|
| Signals | 6000 in the file, 5748 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 0.8%: 43 of 5748 (95% interval 0.6% to 1.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 0.8%; n=5748) |
| Baseline 2: matched organisations without the signal | 0.1% (196 control organisations) |
| Same organisations, same length of time just before the signal | 1.1% |
| Lift over random days | 1.49 (95% interval 0.93 to 2.38) |
| Lift over matched organisations | 6.49 (95% interval 2.88 to 14.63) |
| Lead time (signal to tender) | median 27.0 days; middle half 11.5 to 40.5; 33% at least 30 days ahead (n=43) |
| Real tenders in scope | 4909; caught 46 (0.9%); missed 4863 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 5834 | 0.5% (30) | 0.6% (31 of 4909) | 1.66 |
| balanced | 60 | 5748 | 0.8% (43) | 0.9% (46 of 4909) | 1.49 |
| wide | 120 | 5522 | 1.2% (68) | 1.6% (77 of 4909) | 1.43 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5748 scoreable signals (need 30)
- FAIL **hit rate**: 0.8%, 95% interval 0.6% to 1.0% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.49 (95% interval 0.93 to 2.38) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.49 (95% interval 2.88 to 14.63) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5979 of 6000 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 27.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-08-04: before 0.9% (38 of 4023), after 0.3% (5 of 1725)

## Leakage
- Signals with any linked tender: 87. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (14%). Signals dated by an archive copy or an estimate: 5979. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-04: before 0.9% (38 of 4023), after 0.3% (5 of 1725). Does not hold.

## Organisations
- 96 organisations in the signals, 96 found as buyers in the corpus (46 exact name, 0 by name inside name, 0 by key words, 50 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-26: COMUNE DI ORBASSANO, FORNITURA RACCORDI PER COPRI-TERMOSIFONI PROTETTIVI DELLE SCUOLE COMUNALI DELL’INFANZIA. DETERMINAZIONE A CONTRARRE E CONTESTUALE AFFIDAMENTO DIRETTO, AI SENSI DELL’ART. 36 C. 2 LETTERA A) DEL D.LGS 50/2016 E S.M.I.– CIG: Z7F3AC925F. [source](https://www.opendata.maggioli.cloud/dataset/fbf18071-fdaf-4c97-8efe-54e71e6795b1/resource/924078ce-1276-46a8-acab-cc41dcf53103/download/comune-orbassano-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract awards directly (affidamento diretto), expect a competitive procedure of the same body with the same object words within 60 days (control: it should not happen). Window closes 2023-06-25.  
  **Happened** 2023-05-23, 27 days later: Comune di Orbassano, FORNITURA A NOLEGGIO DI UNA STRUTTURA PREFABBRICATA TEMPORANEA AD USO SCUOLA DELL’INFANZIA (MATERNA) DA COLLOCARE NEL PARCHEGGIO COMUNALE POSTO IN PIAZZA DONATORI DI SANGUE, LUNGO VIA SACCO E VANZETTI. [ted:306357-2023](https://ted.europa.eu/en/notice/-/detail/306357-2023)
- **Saw** 2024-07-02: PROVINCIA DI FOGGIA, FORNITURA DI CONGLOMERATO BITUMINOSO A FREDDO SFUSO PER RIPARAZIONI STRADALI. AI SENSI DELL’ART. 50, COMMA 1, LETT.A), DEL D.LGS. N. 36/2023 DETERMINAZIONE A CONTRARRE E IMPEGNO DI SPESA. [source](https://www.opendata.maggioli.cloud/dataset/197e56ac-ed8f-4e34-9e27-cc29555ec2d4/resource/a3f2645f-0ad0-4900-a513-9d30921e6057/download/provincia-di-foggia-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a decision to contract awards directly (affidamento diretto), expect a competitive procedure of the same body with the same object words within 60 days (control: it should not happen). Window closes 2024-08-31.  
  **Happened** 2024-07-08, 6 days later: PROVINCIA DI FOGGIA, FORNITURA CONGLOMERATO BITUMINOSO A FREDDO SFUSO FRANCO DEPOSITO ZONA MONTI DAUNI SETTENTRIONALI. [anac:B25D234362](https://dettaglio-cig.anticorruzione.it/cig/B25D234362)
- **Saw** 2024-07-29: COMUNE DI COLOGNO MONZESE, DETERMINA A CONTRARRE PER AFFIDAMENTO DIRETTO, AI SENSI DELL’ART. 50 COMMA 1 LETTERA B) DEL D.LGS N° 36/2023 PER SERVIZIO DI MANUTENZIONE DELLA SEGNALETICA STRADALE ORIZZONTALE E VERTICALE LUGLIO/DICEMBRE 2024 - CIG: B289CD5E5C. [source](https://www.opendata.maggioli.cloud/dataset/f9662466-9b76-48c8-a1a8-445fb056764e/resource/dfca492a-e0b6-4239-8a21-6f0ab3b87659/download/comune-di-cologno-monzese-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract awards directly (affidamento diretto), expect a competitive procedure of the same body with the same object words within 60 days (control: it should not happen). Window closes 2024-09-27.  
  **Happened** 2024-08-08, 10 days later: COMUNE DI COLOGNO MONZESE, LAVORI DI MANUTENZIONE STRAORDINARIA DELLA SEGNALETICA STRADALE VERTICALE E ORIZZONTALE | MANUTENZIONE SEGNALETICA. [anac:B2BFD6DA9C](https://dettaglio-cig.anticorruzione.it/cig/B2BFD6DA9C)
- **Saw** 2024-10-10: COMUNE DI FLERO, PRELIEVO E ANALISI TERRENI NELL’AMBITO DEI LAVORI DI MESSA IN SICUREZZA RISCHIO IDROGEOLOGICO VASI CAMPESANA E PAINA – DETERMINA A CONTRARRE E AFFIDAMENTO – MICRO-B SRL EX PNRR – MISSIONE 2 COMPONENTE 4 INVESTIMENTO 2.2 MEDIE OPERE CUP I61B22000360001 CIG B348C380E8. [source](https://www.opendata.maggioli.cloud/dataset/0a309344-a3cd-4790-971b-566b8fab1340/resource/0a07d6a4-bfbd-4a4d-843b-09c90b49a33a/download/portale-open-data-comune-di-flero-provvedimenti-dei-dirigenti.csv)  
  **Predicted** If a decision to contract awards directly (affidamento diretto), expect a competitive procedure of the same body with the same object words within 60 days (control: it should not happen). Window closes 2024-12-09.  
  **Happened** 2024-11-19, 40 days later: COMUNE DI FLERO, AFFIDAMENTO DEI LAVORI DI MESSA IN SICUREZZA DEL TERRITORIO COMUNALE DAL RISCHIO IDROGEOLOGICO CAUSATO DAGLI ALLAGAMENTI DEL VASO PAINA E DEL VASO CAMPESANA - CUP I61B22000360001. [anac:B45004FE13](https://dettaglio-cig.anticorruzione.it/cig/B45004FE13)
- **Saw** 2026-04-02: CITTA' METROPOLITANA DI CATANIA, DETERMINA A CONTRARRE PER L’AFFIDAMENTO DIRETTO, AI SENSI DELL’ART. 50, COMMA 1, LETT. B) DEL D.LGS. 36/2023, PER LA FORNITURA DI MATERIALE VARIO NECESSARIO ALL’ALLESTIMENTO FIERISTICO DEL “CENTRO FIERISTICO LE CIMINIERE” NELL’AMBITO DEL PROGETTO “LA CITTÀ DELL’INCLUSIONE – SPAZI, LINGUAGGI E COMUNI. [source](https://www.opendata.maggioli.cloud/dataset/6e1d00bb-832f-49a1-bc5a-9da2569af843/resource/f2e42808-3038-4421-9867-b49198e9df92/download/citt-metropolitana-di-catania-provvedimenti-dirigenti-amministrativi.csv)  
  **Predicted** If a decision to contract awards directly (affidamento diretto), expect a competitive procedure of the same body with the same object words within 60 days (control: it should not happen). Window closes 2026-06-01.  
  **Happened** 2026-05-26, 54 days later: CITTA' METROPOLITANA DI CATANIA, CENTRO FIERISTICO LE CIMINIERE - RIPRISTINO URGENTE IMPIANTO RILEVAZIONE INCENDI PADIGLIONE F1. [anac:BBCB7141BF](https://dettaglio-cig.anticorruzione.it/cig/BBCB7141BF)

Signals with no tender (false alarms): 2023-01-09 COMUNE DI VILLA CARCINA; 2024-04-01 COMUNE DI BESANA IN BRIANZA; 2025-06-23 COMUNE DI MENTANA.
Tenders with no signal (misses): [anac:BD95676121](https://dettaglio-cig.anticorruzione.it/cig/BD95676121) 2026-10-30; [anac:BD9394D0D1](https://dettaglio-cig.anticorruzione.it/cig/BD9394D0D1) 2026-10-30; [anac:BD923EAAB1](https://dettaglio-cig.anticorruzione.it/cig/BD923EAAB1) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/w4dt-it-anac-sample.jsonl (41406 tenders). Thresholds: lab/bench.py, top of file.
