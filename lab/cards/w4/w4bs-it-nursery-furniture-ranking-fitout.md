# PARTIAL: Italy: nursery on the ministry's furniture-grant ranking list -> furniture supply lot quoting the same project code (CUP)

**Idea.** In February 2026 the ministry opened two calls for furniture for the nurseries and preschools built with recovery-plan money. The ranking lists give the project code of each funded municipality. The furniture is then bought as a supply lot that quotes that code.
**Rule.** If the ministry's furniture-grant ranking shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days, any procedure.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Education and Merit, PNRR unit (Futura): ranking lists of funded school building projects, PDF annexes of the approval decrees

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2026-04-09: before 46% (306 of 666), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 666 in the file, 666 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 306 of 666 (95% interval 42% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 72%; n=641) |
| Baseline 2: matched organisations without the signal | 31% (283 control organisations) |
| Same organisations, same length of time just before the signal | 58% |
| Lift over random days | 3.05 (95% interval 2.63 to 3.54) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.32 (95% interval 2.04 to 2.63) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 357 codes ever seen in a notice |
| Lead time (signal to tender) | median 90.5 days; middle half 71.0 to 117.0; 97% at least 30 days ahead (n=306) |
| Real tenders in scope | 1654; caught 449 (27%); missed 1205 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 666 | 23% (153) | 13% (219 of 1654) | 3.04 |
| balanced | 150 | 666 | 46% (306) | 27% (449 of 1654) | 3.05 |
| wide | 170 | 666 | 52% (345) | 31% (517 of 1654) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 666 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 42% to 50% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 357 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.05 (95% interval 2.63 to 3.54) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.5 days (need 30)
- FAIL **holds after the cut date**: cut 2026-04-09: before 46% (306 of 666), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 357. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 666. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 357; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-04-09: before 46% (306 of 666), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 650 organisations in the signals, 625 found as buyers in the corpus (414 exact name, 7 by name inside name, 6 by key words, 198 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: COMUNE DI CASTIGLIONE MESSER RAIMONDO, [furniture] nursery furniture grant (POC): Comune di Castiglione Messer Raimondo; no type given; status AMMESSO; Graduatoria avviso 3 February 2026 n. 22871 (I34D26000480007:FITOUT). [source](https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_POC_signed.pdf)  
  **Predicted** If the ministry's furniture-grant ranking shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days, any procedure. Window closes 2026-09-06.  
  **Happened** 2026-07-08, 90 days later: COMUNE DI CASTIGLIONE MESSER RAIMONDO, FORNITURA DI ARREDI DIDATTICI INNOVATIVI PER IL NUOVO ASILO NIDO. [anac:BC5122AC80](https://dettaglio-cig.anticorruzione.it/cig/BC5122AC80)
- **Saw** 2026-04-09: COMUNE DI ALMENNO SAN BARTOLOMEO, [furniture] nursery furniture grant (POC): Comune di Almenno San Bartolomeo; no type given; status AMMESSO; Graduatoria avviso 3 February 2026 n. 22871 (E14D26000500007:FITOUT). [source](https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_POC_signed.pdf)  
  **Predicted** If the ministry's furniture-grant ranking shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days, any procedure. Window closes 2026-09-06.  
  **Happened** 2026-06-19, 71 days later: COMUNE DI ALMENNO SAN BARTOLOMEO, FORNITURA DI ARREDI DIDATTICI INNOVATIVI PER ESTERNI LA FASCIA 0-6 ANNI PRESSO NUOVO POLO PER L'INFANZIA. [anac:BC1778BD85](https://dettaglio-cig.anticorruzione.it/cig/BC1778BD85)
- **Saw** 2026-04-09: COMUNE DI MONTE SAN SAVINO, [furniture] nursery furniture grant (POC): Comune di Monte San Savino; no type given; status RISERVA; Graduatoria avviso 3 February 2026 n. 22871 (E64D26000190007:FITOUT). [source](https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_POC_signed.pdf)  
  **Predicted** If the ministry's furniture-grant ranking shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days, any procedure. Window closes 2026-09-06.  
  **Happened** 2026-08-04, 117 days later: COMUNE DI MONTE SAN SAVINO, FORNITURA DI ARREDI DIDATTICI INNOVATIVI PER NIDO D'INFANZIA - ANNO 2026 - PROGRAMMA OPERATIVO COMPLEMENTARE AL PROGRAMMA OPERATIVO NAZIONALE PER LA SCUOLA 2014. [anac:BC9BB267DC](https://dettaglio-cig.anticorruzione.it/cig/BC9BB267DC)
- **Saw** 2026-04-09: COMUNITA' COLLINARE 'VIGNE E VINI', [furniture] nursery furniture grant (POC): Comune di Calamandrana; no type given; status AMMESSO; Graduatoria avviso 3 February 2026 n. 22871 (D24D26000240007:FITOUT). [source](https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_POC_signed.pdf)  
  **Predicted** If the ministry's furniture-grant ranking shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days, any procedure. Window closes 2026-09-06.  
  **Happened** 2026-06-01, 53 days later: COMUNITA' COLLINARE 'VIGNE E VINI', AFFIDAMENTO DELLA FORNITURA DI ARREDI DIDATTICI INNOVATIVI PER RAFFORZARE L'OFFERTA EDUCATIVA NELLA FASCIA DI ETÀ DA ZERO A SEI ANNI. [anac:BBE0F633A6](https://dettaglio-cig.anticorruzione.it/cig/BBE0F633A6)
- **Saw** 2026-04-09: AMMINISTRAZIONE COMUNALE DI FIORANO AL SERIO, [furniture] nursery furniture grant (POC): Comune di Fiorano Al Serio; no type given; status AMMESSO; Graduatoria avviso 3 February 2026 n. 22871 (B54D26000860007:FITOUT). [source](https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_POC_signed.pdf)  
  **Predicted** If the ministry's furniture-grant ranking shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days, any procedure. Window closes 2026-09-06.  
  **Happened** 2026-08-26, 139 days later: AMMINISTRAZIONE COMUNALE DI FIORANO AL SERIO, FORNITURA DI ARREDI DIDATTICI INNOVATIVI PER L'ASILO NIDO COMUNALE SITO IN VIA G. SORA N. 19. [anac:BCC6619E42](https://dettaglio-cig.anticorruzione.it/cig/BCC6619E42)

Signals with no tender (false alarms): 2026-04-09 COMUNE DI MELISSA (B14D25003340007:FITOUT); 2026-04-09 COMUNE DI SERIATE (E44D26000370007:FITOUT); 2026-04-09 COMUNE DI NUORO (H14D25002450007:FITOUT).
Tenders with no signal (misses): [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:671664-2026](https://ted.europa.eu/en/notice/-/detail/671664-2026) 2026-09-30; [ted:673594-2026](https://ted.europa.eu/en/notice/-/detail/673594-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-fitout-lots.jsonl (172164 tenders). Thresholds: lab/bench.py, top of file.
