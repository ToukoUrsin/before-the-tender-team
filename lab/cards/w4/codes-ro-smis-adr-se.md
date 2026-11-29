# PARTIAL: Romania: Health Programme project list of the South-East regional development agency

**Idea.** The South-East regional agency posts dated PDF lists of its Health Programme projects with SMIS codes; the later tender quotes the code.
**Rule.** If a project appears with its SMIS code on the South-East regional agency list of Health Programme projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADR Sud-Est, list of projects financed by the Health Programme 2021-2027 (14 dated PDFs)

**Verdict: PARTIAL.** fails: enough signals (22 scoreable signals (need 30)); fails: the code is not in tenders before the signal (4 of 15 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.80 to 1.25) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2024-12-12: before 19% (3 of 16), after 50% (3 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 48 in the file, 22 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 6 of 22 (95% interval 13% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=8) |
| Baseline 2: matched organisations without the signal | 100% (40 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.80 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.80 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 15 codes ever seen in a notice |
| Lead time (signal to tender) | median 73.0 days; middle half 58.0 to 109.0; 83% at least 30 days ahead (n=6) |
| Real tenders in scope | 364; caught 37 (10%); missed 327 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 29 | 28% (8) | 9.1% (33 of 364) | 1.00 |
| balanced | 540 | 22 | 27% (6) | 10% (37 of 364) | 1.00 |
| wide | 730 | 14 | 29% (4) | 12% (45 of 364) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 22 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 13% to 48% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 4 of 15 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.80 to 1.25) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 73.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-12: before 19% (3 of 16), after 50% (3 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 20%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 15; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-12: before 19% (3 of 16), after 50% (3 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 8 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-21: MUNICIPIUL MANGALIA, Health Programme project in the South-East region, cod SMIS 323083 (SMIS 323083). [source](https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_21.10.2024.pdf)  
  **Predicted** If a project appears with its SMIS code on the South-East regional agency list of Health Programme projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-04-14.  
  **Happened** 2024-12-18, 58 days later: MUNICIPIUL MANGALIA, Dotare ambulatoriu cu echipamente medicale în cadrul proiectului „Extindere și dotare ambulatoriu, Spital Municipal Mangalia”, Cod SMIS: 323083. [seap:CN1076466](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100188104)
- **Saw** 2024-10-21: Consiliul Judetean Buzau, Health Programme project in the South-East region, cod SMIS 322918 (SMIS 322918). [source](https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_21.10.2024.pdf)  
  **Predicted** If a project appears with its SMIS code on the South-East regional agency list of Health Programme projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-04-14.  
  **Happened** 2024-12-18, 58 days later: Consiliul Judetean Buzau, Reluarea achiziției publice de dotări în cadrul proiectului "Dotarea Ambulatoriului de Specialitate Integrat Spitalului Județean de Urgență Buzău" pentru produsele ramase neatribuite in cadrul Lotului 7 –Diverse aparate și produse medicale, respectiv lot 7.2 si lot 7.3. COD SMIS 322918, proiect etap. [seap:CN1076450](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100188082)
- **Saw** 2024-10-21: PRIMARIA MUNICIPIULUI RAMNICU SARAT, Health Programme project in the South-East region, cod SMIS 323240 (SMIS 323240). [source](https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_21.10.2024.pdf)  
  **Predicted** If a project appears with its SMIS code on the South-East regional agency list of Health Programme projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-04-14.  
  **Happened** 2025-01-17, 88 days later: PRIMARIA MUNICIPIULUI RAMNICU SARAT, Achiziție echipamente medicale - etapa II pentru proiectul „Dotarea Ambulatoriului Integrat din cadrul Spitalului Municipal Râmnicu Sărat” - Cod SMIS 323240. [seap:CN1077127](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100189878)
- **Saw** 2024-12-30: SPITALUL CLINIC JUDETEAN DE URGENTA SF. APOSTOL ANDREI, Health Programme project in the South-East region, cod SMIS 327722 (SMIS 327722). [source](https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_30.12.2024.pdf)  
  **Predicted** If a project appears with its SMIS code on the South-East regional agency list of Health Programme projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-06-23.  
  **Happened** 2025-04-25, 116 days later: SPITALUL CLINIC JUDETEAN DE URGENTA SF. APOSTOL ANDREI, Contract Furnizare, Instalare si Punere in Functiune  “Sistem de realizare a preparatelor citogenetice convenționale și moleculare”. [ted:267110-2025](https://ted.europa.eu/en/notice/-/detail/267110-2025)
- **Saw** 2025-04-04: Municipiul Galati, Health Programme project in the South-East region, cod SMIS 328337 (SMIS 328337). [source](https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_04.04.2025.pdf)  
  **Predicted** If a project appears with its SMIS code on the South-East regional agency list of Health Programme projects, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 540 days. Window closes 2026-09-26.  
  **Happened** 2025-05-02, 28 days later: Municipiul Galati, Achiziția de echipamente medicale în cadrul proiectului „Performanță și calitate prin dotarea compartimentului de microbiologie din cadrul Laboratorului de analize medicale al Spitalului Clinic de Obstetrică Ginecologie ”Buna Vestire” Galați”, SMIS 328337 – 3 loturi. [seap:CN1080719](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100195059)

Signals with no tender (false alarms): 2024-10-21 Beneficiary named in the list row (South-East region) (SMIS 322816); 2024-10-21 Beneficiary named in the list row (South-East region) (SMIS 323427); 2024-10-21 Beneficiary named in the list row (South-East region) (SMIS 327317).
Tenders with no signal (misses): [ted:816853-2026](https://ted.europa.eu/en/notice/-/detail/816853-2026) 2026-11-24; [ted:809744-2026](https://ted.europa.eu/en/notice/-/detail/809744-2026) 2026-11-20; [ted:806149-2026](https://ted.europa.eu/en/notice/-/detail/806149-2026) 2026-11-19.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, East part 5", "n_signals": 48, "hit_rate": 0.167, "median_lead_days": 130, "baseline": null, "verdict": "PARTIAL", "text": "48 codes, 11 with a competition notice, 8 pairs"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4ca-ro-smis.jsonl (9665 tenders). Thresholds: lab/bench.py, top of file.
