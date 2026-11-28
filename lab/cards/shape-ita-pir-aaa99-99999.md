# PARTIAL: ITA: codes of prefix PIR (shape AAA99_99999) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of ITA, prefix PIR (shape AAA99_99999)

**Verdict: PARTIAL.** fails: enough signals (13 scoreable signals (need 30)); fails: the code is not in tenders before the signal (6 of 12 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 0.78 to 1.36) over a baseline of 89%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (17% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2021-06-22: before 78% (7 of 9), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 13 in the file, 13 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 10 of 13 (95% interval 50% to 92%) |
| Baseline 1: same organisations, random days | 89% (organisation level; after the signal: 92%; n=13) |
| Baseline 2: matched organisations without the signal | 66% (54 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.03 (95% interval 0.78 to 1.36) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.37 (95% interval 0.90 to 2.10) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 13 codes ever seen in a notice |
| Lead time (signal to tender) | median 155.0 days; middle half 78.5 to 275.5; 80% at least 30 days ahead (n=10) |
| Real tenders in scope | 479; caught 19 (4.0%); missed 460 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 13 | 46% (6) | 1.9% (9 of 479) | 0.94 |
| balanced | 365 | 13 | 77% (10) | 4.0% (19 of 479) | 1.03 |
| wide | 730 | 13 | 77% (10) | 4.8% (23 of 479) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 13 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 50% to 92% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 6 of 12 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 0.78 to 1.36) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 17% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 155.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-22: before 78% (7 of 9), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 12. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 17%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 13.
- Codes seen in any notice: 13; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2021-06-22: before 78% (7 of 9), after 75% (3 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-12: INGV — Istituto nazionale di geofisica e vulcanologia, Fornitura di un sistema di sondaggio ionosferico, come intervento di ampliamento e potenziamento della strumentazione scientifica dell’Osservatorio ionosferico di Lampedusa. (PIR01_00030). [source](https://ted.europa.eu/en/notice/-/detail/72901-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-02-12.  
  **Happened** 2021-02-19, 7 days later: INGV — Istituto nazionale di geofisica e vulcanologia, Fornitura di attrezzature informatiche per il potenziamento del data center di EMSO a Portopalo (SR). [ted:84984-2021](https://ted.europa.eu/en/notice/-/detail/84984-2021)
- **Saw** 2021-06-11: Università della Calabria, Fornitura della stazione sperimentale Microtomo-2 — CIG: 83732933F9 (PIR01_00008). [source](https://ted.europa.eu/en/notice/-/detail/292261-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-06-11.  
  **Happened** 2022-04-15, 308 days later: UNIVERSITA' DELLA CALABRIA, Fornitura in opera di attrezzature scientifiche denominate SOFTX per il laboratorio “sorgente TBS” dell’infrastruttura STAR dell’Università della Calabria. [ted:199538-2022](https://ted.europa.eu/en/notice/-/detail/199538-2022)
- **Saw** 2021-07-09: Consiglio nazionale delle ricerche — dipartimento Scienze del sistema terra e tecnologie per l’ambiente, Fornitura ed installazione di strumenti meteorologici CPV 38120000-2 nell’ambito del progetto PIR01_00019 - PRO-ICOS_ MED (PIR01_00019). [source](https://ted.europa.eu/en/notice/-/detail/346181-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-07-09.  
  **Happened** 2022-03-28, 262 days later: CONSIGLIO NAZIONALE DELLE RICERCHE-Dipartimento Scienze del Sistema Terra e Tecnologie per l’Ambiente, PROCEDURA APERTA ASP AD OGGETTO STRUMENTI E APPARECCHIATURE PER TOPOGRAFIA, IDROGRAFIA, OCEANOGRAFIA E IDROLOGIA. [ted:160046-2022](https://ted.europa.eu/en/notice/-/detail/160046-2022)
- **Saw** 2021-07-30: Istituto nazionale di fisica nucleare, Atto GE n. 12687 del 29.1.2021 (PIR01_00021). [source](https://ted.europa.eu/en/notice/-/detail/386809-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-07-30.  
  **Happened** 2021-10-11, 73 days later: Istituto Nazionale di Fisica Nucleare, Atto G.E. n. 12879 del 23.07.2021 – Fornitura delle componenti meccaniche e  ed elettro-ottiche per il progetto PACK, previsto dal PON R&I 2014-2020, suddiviso in cinque Lotti - CUP: I11G18000190001. [ted:513045-2021](https://ted.europa.eu/en/notice/-/detail/513045-2021)
- **Saw** 2021-08-20: ISTITUTO NAZIONALE DI OCEANOGRAFIA E DI GEOFISICA SPERIMENTALE - OGS, FORNITURA DI UN VEICOLO SUBACQUEO AUTONOMO (AUV) ED ACCESSORI FINANZIATO NELL’AMBITO DEL PON RICERCA E INNOVAZIONE 2014-2020 (PIR01_00018). [source](https://ted.europa.eu/en/notice/-/detail/423220-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-08-20.  
  **Happened** 2022-01-21, 154 days later: INGV - ISTITUTO NAZIONALE DI GEOFISICA E VULCANOLOGIA, Acquisto di n°1 sistema integrato meda/modulo sottomarino. [ted:32326-2022](https://ted.europa.eu/en/notice/-/detail/32326-2022)

Signals with no tender (false alarms): 2021-03-09 Università degli studi di Napoli Federico II (PIR01_00011); 2021-05-11 Area di ricerca scientifica e tecnologica di Trieste — Area Science Park (PIR01_00032); 2021-07-23 Dipartimento scienze umane e sociali, patrimonio culturale del Consiglio nazionale delle Ricerche (PIR01_00022).
Tenders with no signal (misses): [ted:819682-2026](https://ted.europa.eu/en/notice/-/detail/819682-2026) 2026-11-25; [ted:813716-2026](https://ted.europa.eu/en/notice/-/detail/813716-2026) 2026-11-23; [ted:796335-2026](https://ted.europa.eu/en/notice/-/detail/796335-2026) 2026-11-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
