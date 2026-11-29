# PROVEN: Norway: advisory notices on Doffin not sent to TED, same object (construction)

**Idea.** A Norwegian buyer posts an advisory notice (market dialogue, request for information, draft for comment) on Doffin only; the call for the same thing follows.
**Rule.** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Doffin (Norway) public notice API, planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 262 in the file, 185 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 48 of 185 (95% interval 20% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.0% (organisation level; after the signal: 26%; n=185) |
| Baseline 2: matched organisations without the signal | 0.7% (183 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 4.20 (95% interval 2.28 to 7.71) |
| Lift over matched organisations | 28.53 (95% interval 6.27 to 129.90) |
| Lead time (signal to tender) | median 74.5 days; middle half 41.8 to 103.8; 83% at least 30 days ahead (n=48) |
| Real tenders in scope | 31167; caught 76 (0.2%); missed 31091 |
| Of those in Viran's dataset | 537 in scope, 2 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 218 | 24% (53) | 0.2% (67 of 31167) | 7.13 |
| balanced | 365 | 185 | 26% (48) | 0.2% (76 of 31167) | 4.20 |
| wide | 540 | 152 | 31% (47) | 0.3% (87 of 31167) | 2.81 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 185 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 20% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.20 (95% interval 2.28 to 7.71) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 28.53 (95% interval 6.27 to 129.90) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-07: before 27% (35 of 130), after 24% (13 of 55)

## Leakage
- Signals with any linked tender: 70. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-07: before 27% (35 of 130), after 24% (13 of 55). Holds.

## Organisations
- 114 organisations in the signals, 112 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 72 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-26: Rakkestad kommune, Elektriske installasjoner Bergenhus skole (2024-109691). [source](https://doffin.no/notices/2024-109691)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-06-26.  
  **Happened** 2024-09-06, 72 days later: Rakkestad kommune, Utenomhusarbeider Bergenhus skole. [doffin:2024-112656](https://doffin.no/notices/2024-112656)
- **Saw** 2024-10-30: Trøndelag fylkeskommune, 710 Tøndel - Forhåndsutlysning (2024-115450). [source](https://doffin.no/notices/2024-115450)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-10-30.  
  **Happened** 2024-11-22, 23 days later: Trøndelag fylkeskommune, Prosjekt: Fv.710 Tøndelbrua. [doffin:2024-116778](https://doffin.no/notices/2024-116778)
- **Saw** 2024-11-28: Øksnes Kommune, Invitasjon til markedsdialog - Kultur- og skolekvartalet (2024-117088). [source](https://doffin.no/notices/2024-117088)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2025-11-28.  
  **Happened** 2025-04-25, 148 days later: Øksnes Kommune, Kultur- og skolekvartalet - pris- og designkonkurranse fase 1. [doffin:2025-106504](https://doffin.no/notices/2025-106504)
- **Saw** 2025-03-07: Movar Iks, Veiledende kunngjøring - Fuglevik renseanlegg - entreprise M3 - Slambehandling - biogass (2025-103518). [source](https://doffin.no/notices/2025-103518)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-03-07.  
  **Happened** 2025-04-17, 41 days later: Movar Iks, Fuglevik renseanlegg - entreprise M3 - Slambehandling - biogass. [doffin:2025-106272](https://doffin.no/notices/2025-106272)
- **Saw** 2025-05-08: GKI Grenlandskommunenes Innkjøpsenhet, Markedsundersøkelse - Rammeavtale Rådgivertjenester for Geoteknikk/Geobistand (2025-107090). [source](https://doffin.no/notices/2025-107090)  
  **Predicted** If a Norwegian buyer publishes an advisory notice on Doffin that is not sent to TED, expect its call for competition whose title or description contains the two rarest words of the notice title, on Doffin or TED within 365 days. Window closes 2026-05-08.  
  **Happened** 2025-08-19, 103 days later: GKI Grenlandskommunenes Innkjøpsenhet, Rådgivertjenester Geobistand. [doffin:2025-111881](https://doffin.no/notices/2025-111881)

Signals with no tender (false alarms): 2023-01-18 TRØNDELAG FYLKESKOMMUNE (2023-696461); 2024-04-24 Ringerike Kommune (2024-105881); 2025-03-01 Tromsø kommune (2025-103146).
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118462](https://doffin.no/notices/2026-118462) 2026-11-28; [doffin:2026-118467](https://doffin.no/notices/2026-118467) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-no-doffin-all-competitions.jsonl (40393 tenders). Thresholds: lab/bench.py, top of file.
