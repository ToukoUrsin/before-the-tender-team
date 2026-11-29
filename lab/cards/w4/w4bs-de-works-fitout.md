# PARTIAL: Germany: first works call for a planned named building -> fit-out supply calls

**Idea.** Once the first works lot of a planned building is out, the furniture, kitchen, AV, lab and medical equipment calls follow one to two years later.
**Rule.** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service): works calls (CPV 45) naming a building that had a planning-service call before

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.64 (95% interval 1.02 to 2.63) over a baseline of 12%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1036 in the file, 534 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 99 of 534 (95% interval 15% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 19%; n=199) |
| Baseline 2: matched organisations without the signal | 0.1% (576 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 1.64 (95% interval 1.02 to 2.63) |
| Lift over matched organisations | 110.56 (95% interval 13.92 to 877.78) |
| Lead time (signal to tender) | median 301.0 days; middle half 148.5 to 506.5; 91% at least 30 days ahead (n=99) |
| Real tenders in scope | 18021; caught 341 (1.9%); missed 17680 |
| Of those in Viran's dataset | 82 in scope, 4 caught |

## What to tune: how long we wait for the fit-out call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 803 | 10% (84) | 1.1% (189 of 18021) | 1.62 |
| balanced | 730 | 534 | 19% (99) | 1.9% (341 of 18021) | 1.64 |
| wide | 1095 | 291 | 26% (76) | 2.4% (426 of 18021) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 534 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 15% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.64 (95% interval 1.02 to 2.63) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 110.56 (95% interval 13.92 to 877.78) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 301.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-22: before 20% (73 of 374), after 16% (26 of 160)

## Leakage
- Signals with any linked tender: 208. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0.5%.
- Hits inside 7 days: 5 (5.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 487.

## Out of time
- cut 2024-04-22: before 20% (73 of 374), after 16% (26 of 160). Holds.

## Organisations
- 760 organisations in the signals, 760 found as buyers in the corpus (760 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-06: Bezirksverband Oldenburg, Umbau,Sanierung und Erweiterung des Kreisaltenheimes Wildeshausen - Haus D (Anbau für den Hausmeister). [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18894972)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months. Window closes 2024-11-05.  
  **Happened** 2024-03-24, 504 days later: Bezirksverband Oldenburg, Umbau, Sanierung und Erweiterung des Kreisaltenheimes Wildeshausen. [bkms:21808058](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=21808058)
- **Saw** 2022-12-21: Rennbahngemeinde Hoppegarten, Rohbau (Massivbau) für Neubau Feuerwehrgerätehaus FFW Hoppegarten / Ortswehr Hönow. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19173904)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months. Window closes 2024-12-20.  
  **Happened** 2024-09-11, 630 days later: Rennbahngemeinde Hoppegarten, Los 22 - Wäschereitechnik Feuerwehr - Gerätehaus FFW Hoppegarten/ Ortswehr Hönow. [bkms:22702752](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22702752)
- **Saw** 2024-08-27: SBH | Schulbau Hamburg, GaLa-Bau, Wesperloh 19. [source](https://ted.europa.eu/en/notice/-/detail/513363-2024)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months. Window closes 2026-08-27.  
  **Happened** 2025-01-17, 143 days later: SBH | Schulbau Hamburg, Küche - Wesperloh 19. [ted:32906-2025](https://ted.europa.eu/en/notice/-/detail/32906-2025)
- **Saw** 2024-09-11: Stadt Nürnberg Hochbauamt, Pommernstr. 10 - Neubau Schulzentrum Südwest / 2.BA - B4.3002 Lüftung II - PHR+GGB. [source](https://ted.europa.eu/en/notice/-/detail/544427-2024)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months. Window closes 2026-09-11.  
  **Happened** 2024-10-14, 33 days later: Stadt Nürnberg Hochbauamt, Pommernstr. 10 - Neubau Schulzentrum Südwest / 2.BA - B4.2000 Heizung - SSG, PHR, GGB. [ted:619770-2024](https://ted.europa.eu/en/notice/-/detail/619770-2024)
- **Saw** 2024-10-17: Stadt Großalmerode - Der Magistrat, Rohbauarbeiten. [source](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22881632)  
  **Predicted** If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months. Window closes 2026-10-17.  
  **Happened** 2025-08-14, 301 days later: Stadt Großalmerode - der Magistrat, Erweiterung der KiTa Pusteblume Rommerode - Montieren von Möbeln samt Lieferung. [bkms:24277820](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=24277820)

Signals with no tender (false alarms): 2023-07-05 Samtgemeinde Bevensen-Ebstorf; 2022-06-18 Bau- und Liegenschaftsbetrieb NRW Duisburg; 2023-11-30 SBH | Schulbau Hamburg.
Tenders with no signal (misses): [ted:824593-2026](https://ted.europa.eu/en/notice/-/detail/824593-2026) 2026-11-27; [ted:824738-2026](https://ted.europa.eu/en/notice/-/detail/824738-2026) 2026-11-27; [ted:824822-2026](https://ted.europa.eu/en/notice/-/detail/824822-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4bs-de-national-works-supply.jsonl (322916 tenders). Thresholds: lab/bench.py, top of file.
