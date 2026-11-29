# PROVEN: Norway: Doffin planning notices (prior information and market consultation), matched to a later competition notice by buyer and three title words

**Idea.** A Norwegian buyer publishes an advisory notice or invites suppliers to a market dialogue on Doffin; some weeks or months later the same buyer publishes the competition, and its notice carries three of the planning notice's distinctive title words.
**Rule.** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin, Norway's national notice portal (all notice types, EU-level and national)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3906 in the file, 2749 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 623 of 2749 (95% interval 21% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 23%; n=2747) |
| Baseline 2: matched organisations without the signal | 0% (333 control organisations) |
| Same organisations, same length of time just before the signal | 3.2% |
| Lift over random days | 8.68 (95% interval 6.84 to 11.02) |
| Lift over matched organisations | 1247.00 (95% interval 77.95 to 19949.55) |
| Lead time (signal to tender) | median 90.0 days; middle half 51.0 to 162.5; 91% at least 30 days ahead (n=623) |
| Real tenders in scope | 57129; caught 1122 (2.0%); missed 56007 |
| Of those in Viran's dataset | 940 in scope, 27 caught |

## What to tune: how long we wait for the competition notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3347 | 18% (611) | 1.5% (864 of 57129) | 9.37 |
| balanced | 365 | 2749 | 23% (623) | 2.0% (1122 of 57129) | 8.68 |
| wide | 540 | 2282 | 24% (549) | 2.1% (1217 of 57129) | 6.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2749 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 21% to 24% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.68 (95% interval 6.84 to 11.02) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1247.00 (95% interval 77.95 to 19949.55) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-18: before 22% (433 of 1926), after 23% (190 of 823)

## Leakage
- Signals with any linked tender: 891. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-18: before 22% (433 of 1926), after 23% (190 of 823). Holds.

## Organisations
- 515 organisations in the signals, 515 found as buyers in the corpus (170 exact name, 0 by name inside name, 0 by key words, 345 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-27: Statens innkjøpssenter v/DFØ, Cybersecurity and Data Protection Training and Awareness - Request for Information | advisory notice | also on TED (DOFFIN:2024-109796). [source](https://doffin.no/notices/2024-109796)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2025-06-27.  
  **Happened** 2025-02-24, 242 days later: DIREKTORATET FOR FORVALTNING OG ØKONOMISTYRING, Information security and data protection training and awareness. [doffin:2025-102722](https://doffin.no/notices/2025-102722)
- **Saw** 2024-08-09: Trondheim kommune, Markedsdialog - kjøretøymontert vegbanesensor til måling av “værsituasjonen” på veg | advisory notice | also on TED (DOFFIN:2024-111461). [source](https://doffin.no/notices/2024-111461)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2025-08-09.  
  **Happened** 2024-09-10, 32 days later: Trondheim kommune, Anskaffelse av kjøretøymontert vegbanesensor til måling av “værsituasjonen” på veg. [doffin:2024-112787](https://doffin.no/notices/2024-112787)
- **Saw** 2024-12-02: Troms fylkeskommune, RFI Miljø i rammeavtale grunnundersøkelser og laboratorietjenester Troms fylkeskommune | advisory notice | also on TED (DOFFIN:2024-117275). [source](https://doffin.no/notices/2024-117275)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2025-12-02.  
  **Happened** 2025-01-22, 51 days later: Troms fylkeskommune, Geo- og miljøtekniske grunnundersøkelser og rådgivning. [doffin:2025-100903](https://doffin.no/notices/2025-100903)
- **Saw** 2025-01-22: SYKEHUSINNKJØP HF, Blodtomhet: Utstyrsavhengig forbruksmateriell til foretakene i Helse Nord | advisory notice | also on TED (DOFFIN:2025-100894). [source](https://doffin.no/notices/2025-100894)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-07-03, 162 days later: SYKEHUSINNKJØP HF, Arbeids- og hvile EKG til foretakene i Helse Nord RHF. [doffin:2025-110568](https://doffin.no/notices/2025-110568)
- **Saw** 2025-10-24: Troms fylkeskommune, Brød og bakevarer til Troms fylkeskommune - RFI | advisory notice | also on TED (DOFFIN:2025-115328). [source](https://doffin.no/notices/2025-115328)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Window closes 2026-10-24.  
  **Happened** 2026-01-22, 90 days later: Troms fylkeskommune, Ferske brød og bakevarer til Troms fylkeskommune. [doffin:2026-101604](https://doffin.no/notices/2026-101604)

Signals with no tender (false alarms): 2023-01-03 Bærum kommune (DOFFIN:2023-600335); 2024-02-06 SYKEHUSINNKJØP HF (DOFFIN:2024-101629); 2025-01-14 SYKEHUSINNKJØP HF (DOFFIN:2025-100442).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/no-doffin-notices.jsonl (64946 tenders). Thresholds: lab/bench.py, top of file.
