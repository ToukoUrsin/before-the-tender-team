# PROVEN: Czechia: tender-administration contracts in the contract register

**Idea.** When a Czech public buyer hires someone to run a tender and the contract names the project, the main tender for that project follows from the same buyer.
**Rule.** If a Czech public buyer publishes a contract for running a tender (tender administration, tender documents, representing the buyer) that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr smluv (Czech contract register), monthly open-data dumps

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2284 in the file, 1034 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 342 of 1034 (95% interval 30% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.9% (organisation level; after the signal: 33%; n=1034) |
| Baseline 2: matched organisations without the signal | 0.6% (477 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 16.99 (95% interval 10.93 to 26.40) |
| Lift over matched organisations | 54.37 (95% interval 24.84 to 118.99) |
| Lead time (signal to tender) | median 66.0 days; middle half 29.2 to 139.0; 75% at least 30 days ahead (n=342) |
| Real tenders in scope | 163019; caught 1493 (0.9%); missed 161526 |
| Of those in Viran's dataset | 163 in scope, 0 caught |

## What to tune: how specific the project name must be (0.3 = one distinctive word, 0.6 = two, 0.9 = three or more)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 572 | 29% (165) | 0.5% (815 of 163019) | 26.04 |
| balanced | 0.6 | 1034 | 33% (342) | 0.9% (1493 of 163019) | 16.99 |
| wide | 0.3 | 1447 | 34% (489) | 1.4% (2264 of 163019) | 9.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1034 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 30% to 36% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 16.99 (95% interval 10.93 to 26.40) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 54.37 (95% interval 24.84 to 118.99) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 30% (172 of 568), after 36% (170 of 466)

## Leakage
- Signals with any linked tender: 717. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 17 (5.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 30% (172 of 568), after 36% (170 of 466). Holds.

## Organisations
- 610 organisations in the signals, 566 found as buyers in the corpus (85 exact name, 3 by name inside name, 12 by key words, 466 by national id); 44 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-28: Městská část Praha 2, Ochrana majetku na území městské části Praha 2 proti poškození sprejovými nástřiky – graffiti (RS-21986225). [source](https://smlouvy.gov.cz/smlouva/23586337)  
  **Predicted** If a Czech public buyer publishes a contract for running a tender (tender administration, tender documents, representing the buyer) that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-08-21.  
  **Happened** 2023-03-13, 13 days later: Městská část Praha 2 IČO 00063461, Ochrana majetku na území městské části Praha 2 proti poškození sprejovými nástřiky - graffiti. [czvvz:F2023-010089](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-010089)
- **Saw** 2023-04-04: Krajská správa a údržba silnic Vysočiny, příspěvková organizace, na akci Modernizace dílen cm Telč (RS-22379593). [source](https://smlouvy.gov.cz/smlouva/24000769)  
  **Predicted** If a Czech public buyer publishes a contract for running a tender (tender administration, tender documents, representing the buyer) that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2024-09-25.  
  **Happened** 2023-08-21, 139 days later: Krajská správa a údržba silnic Vysočiny, příspěvková organizace IČO 00090450, HW, Licence, Chytré úložiště. [czvvz:F2023-036946](https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&variableId=F2023-036946)
- **Saw** 2024-08-02: Svaz vodovodů a kanalizací Žďársko, Svratka - automatizovaný systém řízení na ČOV (RS-27776524). [source](https://smlouvy.gov.cz/smlouva/29690340)  
  **Predicted** If a Czech public buyer publishes a contract for running a tender (tender administration, tender documents, representing the buyer) that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-01-24.  
  **Happened** 2024-10-07, 66 days later: Svaz vodovodů a kanalizací Žďársko IČO 43383513, Automatizovaný systém řízení na ČOV - Křižanov, Bystřice nad Pernštejnem, Velká Bíteš, Nové Město na Moravě, Svratka. [czrvz:RVZ2400191015](https://nen.nipez.cz/Zadavaci_postup/N006-24-V00031625-001)
- **Saw** 2024-11-05: Město Slaný, Novostavba dílen MAKERLAB (RS-28866532). [source](https://smlouvy.gov.cz/smlouva/30853648)  
  **Predicted** If a Czech public buyer publishes a contract for running a tender (tender administration, tender documents, representing the buyer) that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-04-29.  
  **Happened** 2025-08-08, 276 days later: Město Slaný IČO 00234877, Novostavba dílen MakerLab. [czrvz:RVZ2500213366](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00026644)
- **Saw** 2024-11-19: Oblastní nemocnice Mladá Boleslav, a.s., nemocnice Středočeského kraje, Rozvoj kyber. bezp. KN - síťová infrastruktura, zálohování, záložní zdroje napájení (RS-29047780). [source](https://smlouvy.gov.cz/smlouva/31043888)  
  **Predicted** If a Czech public buyer publishes a contract for running a tender (tender administration, tender documents, representing the buyer) that names a project, expect a tender from the same buyer whose title or description holds the project words within 540 days. Window closes 2026-05-13.  
  **Happened** 2024-12-18, 29 days later: Oblastní nemocnice Mladá Boleslav, a.s., nemocnice Středočeského kraje IČO 27256456, Rozvoj kybernetické bezpečnosti Klaudiánovy nemocnice – síťová infrastruktura, zálohování, záložní zdroje napájení. [czrvz:RVZ2500091016](https://isvz.nipez.cz/opendata#RVZ2500091016)

Signals with no tender (false alarms): 2021-07-01 Město Tábor (RS-15882863); 2023-01-30 Statutární město Brno (RS-21666545); 2024-04-08 Město Jaroměř (RS-26354103).
Tenders with no signal (misses): [ted:749646-2026](https://ted.europa.eu/en/notice/-/detail/749646-2026) 2026-10-29; [ted:750074-2026](https://ted.europa.eu/en/notice/-/detail/750074-2026) 2026-10-29; [ted:750184-2026](https://ted.europa.eu/en/notice/-/detail/750184-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-03 to 2026-10-29; plus lab/corpus_extra/w4-precursors-czsk-national-ajf.jsonl (160512 tenders). Thresholds: lab/bench.py, top of file.
