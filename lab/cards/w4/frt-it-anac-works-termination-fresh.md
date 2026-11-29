# PARTIAL: Italy: ANAC publishes a fresh early end of a works contract of 150,000 EUR or more on a project code (CUP)

**Idea.** An abandoned building site must be finished: when a works contract is terminated, the same project code gets a new works tender.
**Rule.** If ANAC's monthly end-of-contract file first shows an early end of a WORKS contract of at least 150,000 EUR on a project code (CUP), legally dated no more than 180 days before the file, expect a new competitive works CIG of the same buyer on the same CUP within 120 days of the file's publication.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANAC open data, dataset fine-contratto (end of contract, with reason of early end), joined to ANAC datasets cig and cup

**Verdict: PARTIAL.** fails: hit rate (5.7%, 95% interval 1.9% to 15% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.42 (95% interval 0.36 to 16.23) over a baseline of 1.8%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.37 to 132.30) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 105 in the file, 53 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.7%: 3 of 53 (95% interval 1.9% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.8% (organisation level; after the signal: 5.7%; n=53) |
| Baseline 2: matched organisations without the signal | 0% (309 control organisations) |
| Same organisations, same length of time just before the signal | 9.4% |
| Lift over random days | 2.42 (95% interval 0.36 to 16.23) |
| Lift over matched organisations | 7.00 (95% interval 0.37 to 132.30) |
| Lead time (signal to tender) | median 53.0 days; middle half 39.5 to 62.0; 67% at least 30 days ahead (n=3) |
| Real tenders in scope | 2116; caught 6 (0.3%); missed 2110 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the new works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 69 | 2.9% (2) | 0.2% (5 of 2116) | 2.32 |
| balanced | 120 | 53 | 5.7% (3) | 0.3% (6 of 2116) | 2.42 |
| wide | 180 | 51 | 5.9% (3) | 0.3% (6 of 2116) | 2.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 53 scoreable signals (need 30)
- FAIL **hit rate**: 5.7%, 95% interval 1.9% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.42 (95% interval 0.36 to 16.23) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.37 to 132.30) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 53.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-15: before 4.2% (1 of 24), after 6.9% (2 of 29)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-15: before 4.2% (1 of 24), after 6.9% (2 of 29). Holds.

## Organisations
- 97 organisations in the signals, 94 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 50 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-15: COMUNE DI DELEBIO, RISOLUZIONE CONTRATTUALE; legal end 2025-10-01; LAVORI; INTERVENTO DI RIQUALIFICAZIONE ARCHITETTONICA E FUNZIONALE DELLA PALESTRA SCOLASTICA DEL PLESSO SCOLASTICO CON SCUOLA PRIMARIA DI VIA SAN GIOVANNI BOSCO (A038602D12). [source](https://dettaglio-cig.anticorruzione.it/cig/A038602D12)  
  **Predicted** If ANAC's monthly end-of-contract file first shows an early end of a WORKS contract of at least 150,000 EUR on a project code (CUP), legally dated no more than 180 days before the file, expect a new competitive works CIG of the same buyer on the same CUP within 120 days of the file's publication. Window closes 2026-05-15.  
  **Happened** 2026-03-09, 53 days later: COMUNE DI DELEBIO, PNRR MISSIONE M4C1 INVESTIMENTO 1.3 MIN. ISTRUZIONE - INTERVENTO DI RIQUALIFICAZIONE ARCHITETTONICA E FUNZIONALE DELLA PALESTRA SCOLASTICA DEL PLESSO SCOLASTICO CON SCUOLA PRIMARIA DI VIA SAN GIOVANNI BOSCO - OPERE DI COMPLETAMENTO A SEGUITO DELLA RISOLUZIONE DEL CONTRATTO DISPOSTA CON DETERMINA N. . [anac:BABF31648F](https://dettaglio-cig.anticorruzione.it/cig/BABF31648F)
- **Saw** 2026-04-02: COMUNE DI GUBBIO, RISOLUZIONE CONTRATTUALE; legal end 2026-01-28; LAVORI; ADEGUAMENTO SISMICO ED EFFICIENTAMENTO ENERGETICO DELLA SCUOLA DELL'INFANZIA DI PADULE (98471930BC). [source](https://dettaglio-cig.anticorruzione.it/cig/98471930BC)  
  **Predicted** If ANAC's monthly end-of-contract file first shows an early end of a WORKS contract of at least 150,000 EUR on a project code (CUP), legally dated no more than 180 days before the file, expect a new competitive works CIG of the same buyer on the same CUP within 120 days of the file's publication. Window closes 2026-07-31.  
  **Happened** 2026-04-28, 26 days later: COMUNE DI GUBBIO, INTERVENTO DI ADEGUAMENTO SISMICO ED EFFICIENTAMENTO ENERGETICO DELLA SCUOLA DELL'INFANZIA PADULE. PNRR PIANO 2023. MISSIONE 4, COMPONENTE 1, INTERVENTO 3.3 - CODICE ARES 0540240169. LAVORI DI COMPLETAMENTO. CIG: . [anac:BB6F26DF48](https://dettaglio-cig.anticorruzione.it/cig/BB6F26DF48)
- **Saw** 2026-04-02: COMUNE DI ARQUATA DEL TRONTO, RISOLUZIONE CONTRATTUALE; legal end 2026-01-27; LAVORI; PROCEDURA NEGOZIATA SENZA BANDO DI CUI ALL'ART. 63 DEL D.LGS. N. 50/2016, COME DISPOSTO DALL'ART. 1, COMMA 2, LETT. B) DEL D.L. N. 76/2020, CONVERTITO CON MODIF (9412476CE7). [source](https://dettaglio-cig.anticorruzione.it/cig/9412476CE7)  
  **Predicted** If ANAC's monthly end-of-contract file first shows an early end of a WORKS contract of at least 150,000 EUR on a project code (CUP), legally dated no more than 180 days before the file, expect a new competitive works CIG of the same buyer on the same CUP within 120 days of the file's publication. Window closes 2026-07-31.  
  **Happened** 2026-06-12, 71 days later: COMUNE DI ARQUATA DEL TRONTO, PROCEDURA NEGOZIATA AI SENSI DELL'ART. 50, COMMA 1, LETT. C) DEL D.LGS. N. 36/2023, PREVIA INDAGINE DI MERCATO, PER L'AFFIDAMENTO DEI LAVORI RELATIVI ALL'INTERVENTO DENOMINATO PNRR MISURA A.3, LINEA DI INTERVENTO 1) PROGETTI DI RIGENERAZIONE URBANA DEGLI SPAZI APERTI PUBBLICI DI BORGHI, PARTI DI PAE. [anac:BBFED60670](https://dettaglio-cig.anticorruzione.it/cig/BBFED60670)

Signals with no tender (false alarms): 2026-01-15 AZIENDA REGIONALE PER L'EDILIZIA ABITATIVA (82075436BE); 2026-01-15 ISTITUTO NAZIONALE DI FISICA NUCLEARE (I.N.F.N.) (A01A0A4370); 2026-04-02 AZIENDA UNITA' SANITARIA LOCALE UMBRIA 1 (9756909803).
Tenders with no signal (misses): [ted:671815-2026](https://ted.europa.eu/en/notice/-/detail/671815-2026) 2026-09-30; [ted:673799-2026](https://ted.europa.eu/en/notice/-/detail/673799-2026) 2026-09-30; [ted:673871-2026](https://ted.europa.eu/en/notice/-/detail/673871-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-09-30; plus lab/corpus_extra/w4frt-it-anac-cig-cup-buyers.jsonl (38555 tenders). Thresholds: lab/bench.py, top of file.
