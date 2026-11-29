# PROVEN: Norway: Doffin planning notices (prior information and market consultation), matched to a later competition notice by buyer and three object words of the title

**Idea.** A Norwegian buyer publishes an advisory notice or invites suppliers to a market dialogue on Doffin; some weeks or months later the same buyer publishes the competition, and its notice carries three of the words that name the purchase in the planning notice's title.
**Rule.** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin, Norway's national notice portal (all notice types, EU-level and national)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2690 in the file, 1903 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 832 of 1903 (95% interval 42% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 44%; n=1903) |
| Baseline 2: matched organisations without the signal | 0.0% (316 control organisations) |
| Same organisations, same length of time just before the signal | 7.9% |
| Lift over random days | 6.55 (95% interval 5.49 to 7.80) |
| Lift over matched organisations | 1189.29 (95% interval 114.24 to 12380.52) |
| Lead time (signal to tender) | median 92.0 days; middle half 50.0 to 165.0; 90% at least 30 days ahead (n=832) |
| Real tenders in scope | 55854; caught 1504 (2.7%); missed 54350 |
| Of those in Viran's dataset | 931 in scope, 40 caught |

## What to tune: how long we wait for the competition notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2319 | 35% (805) | 2.1% (1152 of 55854) | 7.06 |
| balanced | 365 | 1903 | 44% (832) | 2.7% (1504 of 55854) | 6.55 |
| wide | 540 | 1585 | 46% (735) | 2.9% (1638 of 55854) | 5.66 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1903 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 42% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.55 (95% interval 5.49 to 7.80) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1189.29 (95% interval 114.24 to 12380.52) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 92.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-18: before 43% (578 of 1334), after 45% (254 of 569)

## Leakage
- Signals with any linked tender: 1157. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-18: before 43% (578 of 1334), after 45% (254 of 569). Holds.

## Organisations
- 448 organisations in the signals, 448 found as buyers in the corpus (146 exact name, 0 by name inside name, 0 by key words, 302 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-07: SYKEHUSINNKJØP HF, Rådgivnings- og flyttetjenester Vestre Viken HF | advisory notice | also on TED (DOFFIN:2023-699839). [source](https://doffin.no/notices/2023-699839)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2024-02-07.  
  **Happened** 2023-03-10, 31 days later: SYKEHUSINNKJØP HF, Rådgivnings- og flyttetjenester Vestre Viken HF. [doffin:2023-656670](https://doffin.no/notices/2023-656670)
- **Saw** 2024-04-15: Viken Vest Innkjøpssamarbeid (VVI), RFI - (2023-6368) Institusjonssenger, madrasser, personløftere og hjelpemidler m.m., rammeavtale | advisory notice | also on TED (DOFFIN:2024-105303). [source](https://doffin.no/notices/2024-105303)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2025-04-15.  
  **Happened** 2024-12-16, 245 days later: Viken Vest Innkjøpssamarbeid (VVI), (2023-6368) Institusjonssenger, madrasser, personløftere og hjelpemidler m.m., rammeavtale. [doffin:2024-118006](https://doffin.no/notices/2024-118006)
- **Saw** 2024-06-03: Telemark fylkeskommune, Forhåndskunngjøring: formerkebil til Telemark fylkeskommune | pre-announcement | also on TED (DOFFIN:2024-108220). [source](https://doffin.no/notices/2024-108220)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2025-06-03.  
  **Happened** 2024-11-15, 165 days later: Telemark fylkeskommune, Formerkebil. [doffin:2024-116466](https://doffin.no/notices/2024-116466)
- **Saw** 2024-11-13: ARBEIDSTILSYNET, Kjøp av lisenser, skytjenester og andre tjenester med bistand til forvaltning av disse | advisory notice | also on TED (DOFFIN:2024-116260). [source](https://doffin.no/notices/2024-116260)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2025-11-13.  
  **Happened** 2025-02-13, 92 days later: ARBEIDSTILSYNET, Rammeavtale for bistand med anskaffelse og forvaltning av lisenser, skyplattformer og skytjenester. [doffin:2025-102105](https://doffin.no/notices/2025-102105)
- **Saw** 2025-10-02: Viken Vest Innkjøpssamarbeid (VVI), Markedsundersøkelse/RFI - (2025-8483) Ny timeregisteringsløsning med tilhørende moduler | advisory notice | national notice only (DOFFIN:2025-114137). [source](https://doffin.no/notices/2025-114137)  
  **Predicted** If a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days. Window closes 2026-10-02.  
  **Happened** 2025-11-21, 50 days later: Viken Vest Innkjøpssamarbeid (VVI), (2025-8483) Ny timeregisteringsløsning med tilhørende moduler. [doffin:2025-117658](https://doffin.no/notices/2025-117658)

Signals with no tender (false alarms): 2023-01-03 Bærum kommune (DOFFIN:2023-600335); 2024-01-23 Oslo kommune v/ Byrådsavsdelingen for sosiale tjenester (DOFFIN:2024-100948); 2025-01-06 Ringsaker kommune (DOFFIN:2025-100059).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118464](https://doffin.no/notices/2026-118464) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/no-doffin-notices.jsonl (64946 tenders). Thresholds: lab/bench.py, top of file.
