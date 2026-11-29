# PARTIAL: Germany: council paper awards the contract (control: the tender should already be out)

**Idea.** Control group. An award paper (Auftragsvergabe, Zuschlag, Vergabe von ...) comes after the tender, so a tender after it should be rare and a tender before it common.
**Rule.** If a council paper of a German public body awards a contract for a named object (title words Auftragsvergabe, Zuschlag, Vergabe von), a competition notice of the same body naming that object within 365 days AFTER the paper would be a surprise.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 40 public bodies (Dresden left out of this file)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.52 (95% interval 0.98 to 2.38) over a baseline of 11%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 352 in the file, 255 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 42 of 255 (95% interval 12% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 16%; n=255) |
| Baseline 2: matched organisations without the signal | 1.6% (160 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.52 (95% interval 0.98 to 2.38) |
| Lift over matched organisations | 9.44 (95% interval 3.63 to 24.57) |
| Lead time (signal to tender) | median 113.0 days; middle half 30.0 to 202.2; 74% at least 30 days ahead (n=42) |
| Real tenders in scope | 18681; caught 127 (0.7%); missed 18554 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 309 | 7.4% (23) | 0.3% (49 of 18681) | 1.43 |
| balanced | 365 | 255 | 16% (42) | 0.7% (127 of 18681) | 1.52 |
| wide | 540 | 226 | 19% (44) | 0.8% (144 of 18681) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 255 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 12% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.52 (95% interval 0.98 to 2.38) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.44 (95% interval 3.63 to 24.57) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-10: before 17% (31 of 181), after 15% (11 of 74)

## Leakage
- Signals with any linked tender: 60. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-10: before 17% (31 of 181), after 15% (11 of 74). Holds.

## Organisations
- 39 organisations in the signals, 39 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-15: Gemeinde Steinhagen, Beauftragung des Architekturbüros für den Neubau der Grundschule Brockhagen (STEINHAGEN:VL-373-2020/2025). [source](https://ratsinfo.steinhagen.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfbvvhP19TYNP0nmNu93Gbw)  
  **Predicted** If a council paper of a German public body awards a contract for a named object (title words Auftragsvergabe, Zuschlag, Vergabe von), a competition notice of the same body naming that object within 365 days AFTER the paper would be a surprise. Window closes 2023-06-15.  
  **Happened** 2022-07-12, 27 days later: Gemeinde Steinhagen, Planung Technische Gebäudeausrüstung TGA nach § 55 HOAI Grundschule Brockhagen. [ted:376757-2022](https://ted.europa.eu/en/notice/-/detail/376757-2022)
- **Saw** 2022-11-21: Stadt Lahr, Bau- und Gartenbetriebe Lahr: Umbau und Ausbau auf dem Betriebsgelände - Vergabe von Architektenleistungen (LAHR:244/2022). [source](https://lahr.ratsinfomanagement.net/vorgang/?__=UGhVM0hpd2NXNFdFcExjZdE5g4ILzawGeiGLhalaDTg)  
  **Predicted** If a council paper of a German public body awards a contract for a named object (title words Auftragsvergabe, Zuschlag, Vergabe von), a competition notice of the same body naming that object within 365 days AFTER the paper would be a surprise. Window closes 2023-11-21.  
  **Happened** 2023-03-01, 100 days later: Stadt Lahr, Planungsleistung Haustechnik - Neukonzeption Betriebsgelände Bau- und Gartenbetrieb Lahr, Fachplanung für technische Gebäudeausrüstung (§§ 53 - 56 HOAI). [ted:126309-2023](https://ted.europa.eu/en/notice/-/detail/126309-2023)
- **Saw** 2023-07-04: Stadt Bad Kreuznach, Vergabe Fluchttreppe Kleistschule (BAD-KREUZNACH:23/321). [source](https://bad-kreuznach-stadt.gremien.info/oparl/paper/232906100395)  
  **Predicted** If a council paper of a German public body awards a contract for a named object (title words Auftragsvergabe, Zuschlag, Vergabe von), a competition notice of the same body naming that object within 365 days AFTER the paper would be a surprise. Window closes 2024-07-03.  
  **Happened** 2023-07-16, 12 days later: Stadtverwaltung Bad Kreuznach, Kleistschule, Hofgartenstr. 70, Alu - Türelemente. [bkms:20386578](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20386578)
- **Saw** 2023-10-24: Stadt Bad Münstereifel, Aufwertung des eifelbads zur zentralen Kurmittelabgabestelle hier: Vergabe eines Planungsauftrags (BAD-MUENSTEREIFEL:1175-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZQb6z09BbphJhLsrVwKX_Xk)  
  **Predicted** If a council paper of a German public body awards a contract for a named object (title words Auftragsvergabe, Zuschlag, Vergabe von), a competition notice of the same body naming that object within 365 days AFTER the paper would be a surprise. Window closes 2024-10-23.  
  **Happened** 2024-07-10, 260 days later: Stadt Bad Münstereifel, Rückbau, Schadstoffsanierung und Baugrube -  Außenbecken eifelbad. [bkms:22378824](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22378824)
- **Saw** 2025-09-03: Wissenschaftsstadt Darmstadt, Grundsatzbeschluss über die Beauftragung des Immobilienmanagements mit der Gesamtsanierung und Erweiterung der Käthe-Kollwitz-Schule in Darmstadt auf eine Vierzügigkeit zur Deckung des Bedarfs (DARMSTADT:2025/0236). [source](https://darmstadt.gremien.info/oparl/paper/20251508100236)  
  **Predicted** If a council paper of a German public body awards a contract for a named object (title words Auftragsvergabe, Zuschlag, Vergabe von), a competition notice of the same body naming that object within 365 days AFTER the paper would be a surprise. Window closes 2026-09-03.  
  **Happened** 2026-03-19, 197 days later: Wissenschaftsstadt Darmstadt - Der Magistrat, vertreten durch: Immobilienmanagement Darmstadt (IDA), Erweiterung und Gesamtsanierung der Käthe-Kollwitz-Schule - Freianlagen. [ted:192182-2026](https://ted.europa.eu/en/notice/-/detail/192182-2026)

Signals with no tender (false alarms): 2024-06-05 Stadt Bad Kreuznach (BAD-KREUZNACH:24/171); 2023-07-12 Stadt Freiburg im Breisgau (FREIBURG:G-23/077); 2024-12-04 Kreis Euskirchen (KREIS-EUSKIRCHEN:V 635/2024).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27; [ted:825486-2026](https://ted.europa.eu/en/notice/-/detail/825486-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.
