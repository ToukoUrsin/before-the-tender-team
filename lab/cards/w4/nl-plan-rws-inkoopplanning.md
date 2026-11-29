# PROVEN: Netherlands: Rijkswaterstaat purchase plan lines (inkoopplanning), all domains

**Idea.** Rijkswaterstaat publishes its purchase plan (inkoopplanning) as a spreadsheet a few times a year; every line has a case number (Zaak ID), and the later TED notice starts its title with the same number.
**Rule.** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Rijkswaterstaat inkoopplanning (Excel per edition on open.rijkswaterstaat.nl)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 349 in the file, 300 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 80 of 300 (95% interval 22% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=300) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 20 of 105 codes ever seen in a notice |
| Lead time (signal to tender) | median 164.0 days; middle half 81.8 to 236.2; 90% at least 30 days ahead (n=80) |
| Real tenders in scope | 899; caught 129 (14%); missed 770 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 300 | 14% (42) | 7.0% (63 of 899) | 1.00 |
| balanced | 365 | 300 | 27% (80) | 14% (129 of 899) | 1.00 |
| wide | 540 | 181 | 33% (59) | 15% (139 of 899) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 300 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 22% to 32% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 99 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 164.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-19: before 28% (63 of 224), after 22% (17 of 76)

## Leakage
- Signals with any linked tender: 99. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 1 (1.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 105; already in a notice on or before the signal date: 20; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2025-06-19: before 28% (63 of 224), after 22% (17 of 76). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-08: Rijkswaterstaat, MN VOUNA | VOUNA Basisonderhoudscontract MN AVWZ | Vastonderhoud civiel nat | omvang 35 mio – 60 mio | Concurrentie gerichte dialoog Light | planning Q2 2024 | Waarschijnlijk (marge 2-6 maanden) (31186094). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2023/inkoopplanning-rijkswaterstaat-december/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2024-12-07.  
  **Happened** 2024-05-16, 160 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31186094: Basis Onderhoud Contract (BOC) Midden-Nederland A-Vaarwegen Zuid voor het standaard verzorgend onderhoud en calamiteiten voor het Amsterdam-Rijnkanaal. [ted:289500-2024](https://ted.europa.eu/en/notice/-/detail/289500-2024)
- **Saw** 2023-12-08: Rijkswaterstaat, VTS sensoren | Basis informatie | omvang 5mio - 15mio | Openbare procedure Europese aanbesteding | planning 2023 Q4 | Zeker (31180393). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2023/inkoopplanning-rijkswaterstaat-december/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2024-12-07.  
  **Happened** 2024-01-04, 27 days later: Rijkswaterstaat Centrale Informatievoorziening, 31180393 Radar systems Wadden Sea and Wijk bij Duurstede. [ted:6277-2024](https://ted.europa.eu/en/notice/-/detail/6277-2024)
- **Saw** 2025-03-20: Rijkswaterstaat, Satellietcommunicatie op schepen | Scheepvaartmanagement | omvang ntb | Openbare procedure Europese aanbesteding | planning 2025 Q1 | Redelijk zeker (31206638). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-maart/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2026-03-20.  
  **Happened** 2025-06-06, 78 days later: Rijkswaterstaat Centrale Informatievoorziening, Satellietcommunicatie op schepen - Rijkswaterstaat - 31206638. [ted:368165-2025](https://ted.europa.eu/en/notice/-/detail/368165-2025)
- **Saw** 2025-03-20: Rijkswaterstaat, n.t.b. | Landelijke uitbesteding VTH 2026 | omvang 1,5 mio – 3 mio | planning 2025-jun | Zeker (geen afwijking verwacht) (31206908). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-maart/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2026-03-20.  
  **Happened** 2026-01-16, 302 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31206908: Landelijke uitbesteding Vergunningverlening. [ted:33796-2026](https://ted.europa.eu/en/notice/-/detail/33796-2026)
- **Saw** 2025-06-19: Rijkswaterstaat, NN PPO HLD Baggeren | Onderhoudsbaggeren HLD 2026-2029 | Onderhoudsbaggerwerk/Overige baggerwerken | omvang 5mio – 15mio | Niet-openbare procedure Europese aanbesteding | planning Q4 2025 | Redelijk zeker (marge < 2 maanden) (31209844). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-juni-2025/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2026-06-19.  
  **Happened** 2026-02-10, 236 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31209844: Raamovereenkomst baggeren Noord-Nederland 2026-2029. [ted:96001-2026](https://ted.europa.eu/en/notice/-/detail/96001-2026)

Signals with no tender (false alarms): 2023-12-08 Rijkswaterstaat (31190136); 2023-12-08 Rijkswaterstaat (31167034); 2025-06-19 Rijkswaterstaat (31208305).
Tenders with no signal (misses): [ted:821451-2026](https://ted.europa.eu/en/notice/-/detail/821451-2026) 2026-11-26; [ted:821521-2026](https://ted.europa.eu/en/notice/-/detail/821521-2026) 2026-11-26; [ted:811045-2026](https://ted.europa.eu/en/notice/-/detail/811045-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pe-nl-rws-ted.jsonl (2769 tenders). Thresholds: lab/bench.py, top of file.
