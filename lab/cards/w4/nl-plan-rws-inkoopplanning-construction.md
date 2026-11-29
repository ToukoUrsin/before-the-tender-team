# PROVEN: Netherlands: Rijkswaterstaat purchase plan lines, civil works (GWW werken)

**Idea.** Rijkswaterstaat publishes its purchase plan (inkoopplanning) as a spreadsheet a few times a year; every line has a case number (Zaak ID), and the later TED notice starts its title with the same number.
**Rule.** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Rijkswaterstaat inkoopplanning (Excel per edition on open.rijkswaterstaat.nl)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 143 in the file, 134 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 53 of 134 (95% interval 32% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=134) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 71 codes ever seen in a notice |
| Lead time (signal to tender) | median 202.0 days; middle half 146.0 to 264.0; 92% at least 30 days ahead (n=53) |
| Real tenders in scope | 899; caught 84 (9.3%); missed 815 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 134 | 16% (21) | 3.3% (30 of 899) | 1.00 |
| balanced | 365 | 134 | 40% (53) | 9.3% (84 of 899) | 1.00 |
| wide | 540 | 96 | 46% (44) | 10% (90 of 899) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 134 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 32% to 48% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 66 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 202.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-20: before 42% (40 of 96), after 34% (13 of 38)

## Leakage
- Signals with any linked tender: 66. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 71; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 5.

## Out of time
- cut 2025-03-20: before 42% (40 of 96), after 34% (13 of 38). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-08: Rijkswaterstaat, PPO BOO Stormvloedkeringen KT1 | MOS 2 meerjarig onderhoud Maeslant en Hartelkering | Onderhoud gebouwen en terreinen/Onderhoud technische installaties | omvang 5mio – 15mio | Niet-openbare procedure Europese aanbesteding | planning Q1 2025 | Redelijk zeker (marge < 2 maanden) (31177807). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2023/inkoopplanning-rijkswaterstaat-december/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2024-12-07.  
  **Happened** 2024-08-28, 264 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31177807: Basisonderhoudscontract (BOC) Maeslantkering en Hartelkering. [ted:517105-2024](https://ted.europa.eu/en/notice/-/detail/517105-2024)
- **Saw** 2023-12-08: Rijkswaterstaat, VR WNN/WNZ Kunstwerken A44 | VenR Kunstwerken A44 (WNN) | Overige wegenbouw | omvang 100 mio – 200 mio | Concurrentie gerichte dialoog Europese aanbest. | planning Q1 2024 | Redelijk zeker (marge < 2 maanden) (31170000). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2023/inkoopplanning-rijkswaterstaat-december/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2024-12-07.  
  **Happened** 2024-01-31, 54 days later: Rijkswaterstaat Grote Projecten en Onderhoud, 31170000: VenR Kunstwerken A44 (WNN). [ted:63667-2024](https://ted.europa.eu/en/notice/-/detail/63667-2024)
- **Saw** 2025-03-20: Rijkswaterstaat, ZD Kustlijnzorg 2024-2027 | Kustlijnzorg Contract 2 2026-2027 | Ontgraving en opspuiting | omvang 15mio – 35mio | Openbare procedure Europese aanbesteding | planning Q4 2025 | Waarschijnlijk (marge 2-6 maanden) (31205036). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-maart/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2026-03-20.  
  **Happened** 2025-10-08, 202 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31205036 voor het engineeren en uitvoeren van suppletiewerken langs de Nederlandse kust. [ted:660636-2025](https://ted.europa.eu/en/notice/-/detail/660636-2025)
- **Saw** 2025-03-20: Rijkswaterstaat, ZD A Programma Baggeren Zout 2020-2030 | Ond. Baggerwerk Eemsgeul 2025 | Onderhoudsbaggerwerk | omvang 60 mio - 100 mio | Openbare procedure Europese aanbesteding | planning Q4 2025 | Onzeker (marge > 6 maanden) (31204894). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-maart/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2026-03-20.  
  **Happened** 2026-01-28, 314 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31204894 Vaarweg onderhoud Eemsgeul. [ted:62207-2026](https://ted.europa.eu/en/notice/-/detail/62207-2026)
- **Saw** 2025-06-19: Rijkswaterstaat, NN PPO Groot onderhoud wegen 2027-2028 | GO NN 27-28 - Perceel Groningen | Wegverhardingsconstructies | omvang 35 mio – 60 mio | Niet-openbare procedure Europese aanbesteding | planning Q4 2025 | Redelijk zeker (marge < 2 maanden) (31209863). [source](https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-juni-2025/)  
  **Predicted** If a purchase appears in Rijkswaterstaat's published purchase plan, expect a TED contract notice from Rijkswaterstaat quoting the same case number (Zaak ID) within 365 days of the edition. Window closes 2026-06-19.  
  **Happened** 2025-11-12, 146 days later: Rijkswaterstaat Programma's, Projecten en Onderhoud, 31199925 Groot Onderhoud Noord-Nederland 27-28 Groningen en Friesland. [ted:749354-2025](https://ted.europa.eu/en/notice/-/detail/749354-2025)

Signals with no tender (false alarms): 2023-12-08 Rijkswaterstaat (31190136); 2023-12-08 Rijkswaterstaat (31171149); 2025-03-20 Rijkswaterstaat (31206831).
Tenders with no signal (misses): [ted:821451-2026](https://ted.europa.eu/en/notice/-/detail/821451-2026) 2026-11-26; [ted:821521-2026](https://ted.europa.eu/en/notice/-/detail/821521-2026) 2026-11-26; [ted:811045-2026](https://ted.europa.eu/en/notice/-/detail/811045-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pe-nl-rws-ted.jsonl (2769 tenders). Thresholds: lab/bench.py, top of file.
