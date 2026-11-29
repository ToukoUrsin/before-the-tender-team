# PARTIAL: Norway: Doffin notices of a cancelled competition or no contract concluded, matched to a new competition notice by buyer and three title words

**Idea.** A Norwegian buyer publishes on Doffin that a competition was cancelled or ended without a contract; the same buyer then publishes a new competition whose notice carries three of the cancelled title's distinctive words.
**Rule.** If a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Doffin, Norway's national notice portal (all notice types, EU-level and national)

**Verdict: PARTIAL.** fails: lead time (median 26.0 days (need 30))

| | |
|---|---|
| Signals | 1828 in the file, 1344 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 589 of 1344 (95% interval 41% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 44%; n=1342) |
| Baseline 2: matched organisations without the signal | 0.0% (297 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 4.46 (95% interval 3.75 to 5.30) |
| Lift over matched organisations | 655.00 (95% interval 82.97 to 5171.15) |
| Lead time (signal to tender) | median 26.0 days; middle half 7.0 to 82.0; 46% at least 30 days ahead (n=589) |
| Real tenders in scope | 56702; caught 1135 (2.0%); missed 55567 |
| Of those in Viran's dataset | 975 in scope, 34 caught |

## What to tune: how long we wait for the new competition notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1592 | 40% (631) | 1.6% (907 of 56702) | 5.65 |
| balanced | 365 | 1344 | 44% (589) | 2.0% (1135 of 56702) | 4.46 |
| wide | 540 | 1126 | 44% (499) | 2.1% (1199 of 56702) | 3.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1344 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 41% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.46 (95% interval 3.75 to 5.30) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 655.00 (95% interval 82.97 to 5171.15) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 26.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-11: before 42% (394 of 942), after 49% (195 of 402)

## Leakage
- Signals with any linked tender: 816. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 136 (23%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-11: before 42% (394 of 942), after 49% (195 of 402). Holds.

## Organisations
- 483 organisations in the signals, 483 found as buyers in the corpus (127 exact name, 0 by name inside name, 0 by key words, 356 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-25: Rælingen kommune, Entreprise for oppdradering Ramstadsjøen damanlegg  | cancelled or no contract concluded | national notice only (DOFFIN:2023-103161). [source](https://doffin.no/notices/2023-103161)  
  **Predicted** If a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days. Window closes 2024-12-24.  
  **Happened** 2024-01-20, 26 days later: Rælingen kommune, Entreprise for oppdradering Ramstadsjøen damanlegg (Ny kunngjøring). [doffin:2024-100824](https://doffin.no/notices/2024-100824)
- **Saw** 2024-08-20: Skyss, Drift av båtrutene mellom Bergen, Nordfjord, Sogn og Flåm | cancelled or no contract concluded | also on TED (DOFFIN:2024-111824). [source](https://doffin.no/notices/2024-111824)  
  **Predicted** If a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days. Window closes 2025-08-20.  
  **Happened** 2025-02-28, 192 days later: Skyss, QUALIFICATION - Operation of the boat routes between Bergen, Nordfjord, Sogn og Flåm.. [ted:134909-2025](https://ted.europa.eu/en/notice/-/detail/134909-2025)
- **Saw** 2024-12-18: FORSVARSMATERIELL, Rammeavtaler for installasjonstjenester og materiell til kabelanlegg og tilstøtende grensesnitt i Forsvarets IKT infrastruktur | cancelled or no contract concluded | also on TED (DOFFIN:2024-118248). [source](https://doffin.no/notices/2024-118248)  
  **Predicted** If a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days. Window closes 2025-12-18.  
  **Happened** 2024-12-20, 2 days later: FORSVARSMATERIELL, Rammeavtaler for installasjonstjenester og materiell til kabelanlegg og tilstøtende grensesnitt i Forsvarets IKT infrastruktur NY. [doffin:2024-118422](https://doffin.no/notices/2024-118422)
- **Saw** 2025-03-11: Universitetet i Stavanger, Konsulent- og opplæringstjenester for Horisont Europa og Norges forskningsråd utlysninger innenfor fremragende forskning | cancelled or no contract concluded | also on TED (DOFFIN:2025-103745). [source](https://doffin.no/notices/2025-103745)  
  **Predicted** If a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days. Window closes 2026-03-11.  
  **Happened** 2025-03-18, 7 days later: Universitetet i Stavanger, Konsulent- og opplæringstjenester for Horisont Europa og Norges forskningsråd utlysninger innenfor fremragende forskning. [doffin:2025-104142](https://doffin.no/notices/2025-104142)
- **Saw** 2025-09-13: Vestfold fylkeskommune, THOR HEYERDAHL VGS Tiltak overvann | cancelled or no contract concluded | national notice only (DOFFIN:2025-113153). [source](https://doffin.no/notices/2025-113153)  
  **Predicted** If a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days. Window closes 2026-09-13.  
  **Happened** 2025-12-04, 82 days later: Vestfold fylkeskommune, Thor Heyerdahl VGS Tiltak overvann. [doffin:2025-119024](https://doffin.no/notices/2025-119024)

Signals with no tender (false alarms): 2023-01-03 NEDRE ROMERIKE AVLØPSSELSKAP IKS (DOFFIN:2023-616203); 2023-11-01 Bergen kommune - Etat for bygg og eiendom (DOFFIN:2023-628020); 2024-09-24 Trysil kommune (DOFFIN:2024-113538).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118463](https://doffin.no/notices/2026-118463) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/no-doffin-notices.jsonl (64946 tenders). Thresholds: lab/bench.py, top of file.
