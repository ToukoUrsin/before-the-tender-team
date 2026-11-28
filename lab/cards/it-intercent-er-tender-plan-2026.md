# DEAD: Italy: Intercent-ER tender plan 2026 (Emilia-Romagna regional purchasing body)

**Idea.** A regional purchasing body publishes each planned tender with its planned quarter; the contract notice follows.
**Rule.** If the Intercent-ER plan lists a tender as planned, expect a TED contract notice from Intercent-ER naming that object within 250 days of the plan.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Intercent-ER Programmazione gare 2026, March 2026 version (PDF)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.67 to 1.48, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 74 in the file, 74 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 29 of 74 (95% interval 29% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 39%; n=74) |
| Baseline 2: matched organisations without the signal | 15% (5 control organisations) |
| Same organisations, same length of time just before the signal | 54% |
| Lift over random days | 1.00 (95% interval 0.67 to 1.48) |
| Lift over matched organisations | 2.61 (95% interval 1.42 to 4.79) |
| Lead time (signal to tender) | median 91.0 days; middle half 51.0 to 193.0; 97% at least 30 days ahead (n=29) |
| Real tenders in scope | 26; caught 22 (85%); missed 4 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 150 | 74 | 23% (17) | 42% (11 of 26) | 0.76 |
| balanced | 220 | 74 | 39% (29) | 85% (22 of 26) | 1.00 |
| wide | 365 | 0 | n/a (0) | 85% (22 of 26) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 74 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 29% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.67 to 1.48) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.61 (95% interval 1.42 to 4.79) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 74 of 74 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 91.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-04-20: before 39% (29 of 74), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 74. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-20: before 39% (29 of 74), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-20: Intercent-ER, Servizi di assistenza tecnica e controlli al Programma Regionale FSE+ 2021-2027 | Id IC 853 | GARE SU DELEGA | planned I Trim 2026. [source](https://web.archive.org/web/20260420070259/https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/ic-programmazione-2026_20260312.pdf/@@download/file)  
  **Predicted** If the Intercent-ER plan lists a tender as planned, expect a TED contract notice from Intercent-ER naming that object within 250 days of the plan. Window closes 2026-11-26.  
  **Happened** 2026-07-20, 91 days later: INTERCENT-ER AGENZIA REGIONALE DI SVILUPPO DEI MERCATI TELEMATICI, Procedura aperta per l’affidamento di servizi di assistenza tecnica per la manutenzione correttiva del sistema regionale di accreditamento per la formazione professionale. [ted:498630-2026](https://ted.europa.eu/en/notice/-/detail/498630-2026)
- **Saw** 2026-04-20: Intercent-ER, Polizza RCT e Polizza Fauna Selvatica - 2026 | Id IC 798 | GARE SU DELEGA | planned I Trim 2026. [source](https://web.archive.org/web/20260420070259/https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/ic-programmazione-2026_20260312.pdf/@@download/file)  
  **Predicted** If the Intercent-ER plan lists a tender as planned, expect a TED contract notice from Intercent-ER naming that object within 250 days of the plan. Window closes 2026-11-26.  
  **Happened** 2026-06-10, 51 days later: INTERCENT-ER AGENZIA REGIONALE DI SVILUPPO DEI MERCATI TELEMATICI, SERVIZI DI CONTROLLO DELLA FAUNA SELVATICA (CINGHIALI) PER IL CONTENIMENTO DELLA PESTE SUINA AFRICANA NEI TERRITORI DELL’EMILIA-ROMAGNA. [ted:398723-2026](https://ted.europa.eu/en/notice/-/detail/398723-2026)
- **Saw** 2026-04-20: Intercent-ER, Servizio analisi di laboratorio per la DG Agricoltura (2026) | Id IC 863 | GARE SU DELEGA | planned II Trim 2026. [source](https://web.archive.org/web/20260420070259/https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/ic-programmazione-2026_20260312.pdf/@@download/file)  
  **Predicted** If the Intercent-ER plan lists a tender as planned, expect a TED contract notice from Intercent-ER naming that object within 250 days of the plan. Window closes 2026-11-26.  
  **Happened** 2026-10-30, 193 days later: INTERCENT-ER AGENZIA REGIONALE DI SVILUPPO DEI MERCATI TELEMATICI, Servizio di esecuzione di analisi di laboratorio. [ted:755870-2026](https://ted.europa.eu/en/notice/-/detail/755870-2026)
- **Saw** 2026-04-20: Intercent-ER, Smaltimento rifiuti per i comuni alluvionati | Id IC 843 | SERVIZI DI SPESA COMUNE | planned II Trim 2026. [source](https://web.archive.org/web/20260420070259/https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/ic-programmazione-2026_20260312.pdf/@@download/file)  
  **Predicted** If the Intercent-ER plan lists a tender as planned, expect a TED contract notice from Intercent-ER naming that object within 250 days of the plan. Window closes 2026-11-26.  
  **Happened** 2026-05-20, 30 days later: INTERCENT-ER AGENZIA REGIONALE DI SVILUPPO DEI MERCATI TELEMATICI, Servizio di raccolta, trasporto e conferimento ad impianti di smaltimento dei rifiuti inerti non pericolosi, derivanti dagli eventi calamitosi dell’anno 2023 che hanno colpito i comuni di Alfonsine, B. [ted:346657-2026](https://ted.europa.eu/en/notice/-/detail/346657-2026)
- **Saw** 2026-04-20: Intercent-ER, Acquisto e noleggio PC Desktop e Notebook 12 | Id IC 823 | BENI DI SPESA COMUNE | planned I Trim 2026. [source](https://web.archive.org/web/20260420070259/https://intercenter.regione.emilia-romagna.it/agenzia/programmazione-attivita/programmazione-gare/ic-programmazione-2026_20260312.pdf/@@download/file)  
  **Predicted** If the Intercent-ER plan lists a tender as planned, expect a TED contract notice from Intercent-ER naming that object within 250 days of the plan. Window closes 2026-11-26.  
  **Happened** 2026-11-16, 210 days later: INTERCENT-ER AGENZIA REGIONALE DI SVILUPPO DEI MERCATI TELEMATICI, Servizio integrato di lava-noleggio a ridotto impatto ambientale per l’Azienda USL della Romagna e l’IRCCS/IRST 2. [ted:793834-2026](https://ted.europa.eu/en/notice/-/detail/793834-2026)

Signals with no tender (false alarms): 2026-04-20 Intercent-ER; 2026-04-20 Intercent-ER; 2026-04-20 Intercent-ER.
Tenders with no signal (misses): [ted:446618-2026](https://ted.europa.eu/en/notice/-/detail/446618-2026) 2026-06-30; [ted:421169-2026](https://ted.europa.eu/en/notice/-/detail/421169-2026) 2026-06-19; [ted:423768-2026](https://ted.europa.eu/en/notice/-/detail/423768-2026) 2026-06-19.

## Earlier claim
- {"where": "signals/proof/cpb-calendars.md; signals_summary.csv row cpb-calendars", "n_signals": 58, "hit_rate": 0.52, "median_lead_days": 97, "baseline": null, "verdict": "PROVEN", "text": "of 58 rows due by Q3 2026, 30 (52%) were shown as published in the 21 Oct 2026 update of the plan itself, median 97 days after the document date; 19 pushed to Q4, 9 dropped; only 10 pairs were checked on TED"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
