# PARTIAL: ITA: codes of prefix IR (shape AA9999999) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of ITA, prefix IR (shape AA9999999)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: the code is not in tenders before the signal (11 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 0.92 to 1.23) over a baseline of 94%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (29% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-09-11: before 70% (7 of 10), after 30% (3 of 10))

| | |
|---|---|
| Signals | 20 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 10 of 20 (95% interval 30% to 70%) |
| Baseline 1: same organisations, random days | 94% (organisation level; after the signal: 100%; n=20) |
| Baseline 2: matched organisations without the signal | 90% (45 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.07 (95% interval 0.92 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.11 (95% interval 0.93 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 19 codes ever seen in a notice |
| Lead time (signal to tender) | median 49.0 days; middle half 21.0 to 161.5; 70% at least 30 days ahead (n=10) |
| Real tenders in scope | 510; caught 11 (2.2%); missed 499 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 20 | 40% (8) | 2.2% (11 of 510) | 1.16 |
| balanced | 365 | 20 | 50% (10) | 2.2% (11 of 510) | 1.07 |
| wide | 730 | 19 | 63% (12) | 2.8% (14 of 510) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 30% to 70% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 11 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 0.92 to 1.23) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 29% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-11: before 70% (7 of 10), after 30% (3 of 10)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 29%.
- Hits inside 7 days: 1 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 20.
- Codes seen in any notice: 19; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2023-09-11: before 70% (7 of 10), after 30% (3 of 10). Does not hold.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-07: Istituto Nazionale di Fisica Nucleare, Atto GE n. 13454 del 17.03.2023 (IR0000002). [source](https://ted.europa.eu/en/notice/-/detail/211531-2023)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2024-04-06.  
  **Happened** 2023-05-12, 35 days later: Istituto Nazionale di Fisica Nucleare, Atto G.E. n. 13486 del 31.03.2023 gara a procedura aperta per la fornitura di 50 strutture meccaniche per i moduli di base delle linee di rivelazione del progetto KM3NET4RR. [ted:281664-2023](https://ted.europa.eu/en/notice/-/detail/281664-2023)
- **Saw** 2023-04-07: Politecnico di Milano, Fornitura di Criostato a ciclo chiuso per microscopia ottica dotato di elettromagnete (IR0000016). [source](https://ted.europa.eu/en/notice/-/detail/207437-2023)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2024-04-06.  
  **Happened** 2023-10-20, 196 days later: Istituto Nazionale di Ottica del C.N.R., Fornitura di UN APPARATO LASER “FRONT-END” AD ALTO CONTRASTO E POTENZIAMENTO SISTEMA (HIGH REP-RATE FRONT-END AND SYSTEM UPGRADE) NELL’AMBITO DEL PIANO NAZIONALE RIPRESA E RESILIENZA (PNRR). [ted:634497-2023](https://ted.europa.eu/en/notice/-/detail/634497-2023)
- **Saw** 2023-05-30: Consiglio Nazionale delle Ricerche Istituto di Genetica e Biofisica, AFFIDAMENTO DELLA FORNITURA DI STRUMENTAZIONI SCIENTIFICHE (IR0000031). [source](https://ted.europa.eu/en/notice/-/detail/322270-2023)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2024-05-29.  
  **Happened** 2023-06-16, 17 days later: Istituto di Genetica e Biofisica del C.N.R., Fornitura di attrezzature da laboratorio nell’ambito del Piano Nazionale Ripresa e Resilienza (PNRR). [ted:361031-2023](https://ted.europa.eu/en/notice/-/detail/361031-2023)
- **Saw** 2023-08-08: INAF - Osservatorio Astronomico di Cagliari, Acquisizione e implementazione di un cluster di calcolo (cluster FRB) e di un “motore di correlazione” per analisi dei dati del radiotelescopio CHORD (IR0000026). [source](https://ted.europa.eu/en/notice/-/detail/482655-2023)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2024-08-07.  
  **Happened** 2023-12-13, 127 days later: INAF - Osservatorio Astronomico di Cagliari, Fornitura di componenti per la realizzazione di un real-time compute system per il radiotelescopio CHORD. [ted:753601-2023](https://ted.europa.eu/en/notice/-/detail/753601-2023)
- **Saw** 2023-11-08: Consiglio Nazionale delle Ricerche - Istituto di Bioimmagini e Fisiologia Molecolare, Avviso di indagine esplorativa di mercato per l'acquisizione del "Potenziamento del sistema integrato di metabolomica piattaforma ISBE-ELIXIR-IT" (IR0000010). [source](https://ted.europa.eu/en/notice/-/detail/677262-2023)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2024-11-07.  
  **Happened** 2023-11-10, 2 days later: Università degli Studi di Milano - Bicocca, Fornitura di un microscopio a due fotoni (Lotto 1) e della relativa  fonte laser (Lotto 2). [ted:684152-2023](https://ted.europa.eu/en/notice/-/detail/684152-2023)

Signals with no tender (false alarms): 2023-03-03 Università del Salento (IR0000003); 2023-10-04 ISTITUTO NAZIONALE DI OCEANOGRAFIA E DI GEOFISICA SPERIMENTALE - OGS (IR0000037); 2024-03-18 ISTITUTO NAZIONALE DI OCEANOGRAFIA E DI GEOFISICA SPERIMENTALE - OGS (IR0000020).
Tenders with no signal (misses): [ted:793476-2026](https://ted.europa.eu/en/notice/-/detail/793476-2026) 2026-11-16; [ted:795430-2026](https://ted.europa.eu/en/notice/-/detail/795430-2026) 2026-11-16; [ted:796335-2026](https://ted.europa.eu/en/notice/-/detail/796335-2026) 2026-11-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
