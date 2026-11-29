# PARTIAL: Norway: meeting item in the national eInnsyn register that starts a purchase (anskaffelse, konkurranseutsetting, anbud ...)

**Idea.** When a Norwegian municipality or county puts a meeting item named 'Anskaffelse av X' or 'Mandat for konkurranseutsetting X' in the national eInnsyn register, the tender for X from that body follows.
**Rule.** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase of X (anskaffelse, innkjøp, anbud, konkurranseutsetting, konkurransegrunnlag, utlysing av kontrakt ...), expect a competition notice from that body naming X within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** eInnsyn, the Norwegian national public register of case and meeting documents (open API, entity Moetesak)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.16 (95% interval 0.84 to 1.61) over a baseline of 41%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 119 in the file, 91 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 44 of 91 (95% interval 38% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 48%; n=91) |
| Baseline 2: matched organisations without the signal | 15% (57 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.16 (95% interval 0.84 to 1.61) |
| Lift over matched organisations | 3.07 (95% interval 1.83 to 5.15) |
| Lead time (signal to tender) | median 52.5 days; middle half 23.2 to 133.2; 73% at least 30 days ahead (n=44) |
| Real tenders in scope | 2779; caught 179 (6.4%); missed 2600 |
| Of those in Viran's dataset | 108 in scope, 14 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 101 | 43% (43) | 4.7% (131 of 2779) | 1.36 |
| balanced | 365 | 91 | 48% (44) | 6.4% (179 of 2779) | 1.16 |
| wide | 540 | 84 | 49% (41) | 7.6% (212 of 2779) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 91 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 38% to 58% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 0.84 to 1.61) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.07 (95% interval 1.83 to 5.15) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-12: before 44% (28 of 63), after 57% (16 of 28)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-12: before 44% (28 of 63), after 57% (16 of 28). Holds.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-21: Oslo kommune, Uttalelse om konkurranseutsetting av Kantarellenhjemmet. [source](https://api.einnsyn.no/moetesak/ms_01jaq81d7ge41r5a4s7ettgpmg?expand=moetemappe)  
  **Predicted** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase of X (anskaffelse, innkjøp, anbud, konkurranseutsetting, konkurransegrunnlag, utlysing av kontrakt ...), expect a competition notice from that body naming X within 365 days. Window closes 2025-10-21.  
  **Happened** 2024-10-28, 7 days later: Oslo kommune v/ Sykehjemsetaten, Anskaffelse av rammeavtale på prøvetakings- og analysetjenester. [v:doffin:NO:2024-115408](https://doffin.no/en/Notice/Details/2024-115408) (in Viran's dataset)
- **Saw** 2024-11-15: Vestland fylkeskommune, Ny kontrakt for båtrutene mellom Bergen, Nordfjord og Sogn/Flåm - vegen vidare. [source](https://api.einnsyn.no/moetesak/ms_01jcqze6pdeeer884gw03yaby3?expand=moetemappe)  
  **Predicted** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase of X (anskaffelse, innkjøp, anbud, konkurranseutsetting, konkurransegrunnlag, utlysing av kontrakt ...), expect a competition notice from that body naming X within 365 days. Window closes 2025-11-15.  
  **Happened** 2025-03-25, 130 days later: Nordland fylkeskommune, Detailed engineering design services and verification of concept for The Future's Express Boat.. [ted:192491-2025](https://ted.europa.eu/en/notice/-/detail/192491-2025)
- **Saw** 2025-02-03: Vestland fylkeskommune, Båt Hordaland 2026-2028 Espevær-Eidesvik, Reksteren-Våge-Os, Austevoll og Hellesøy-Hernar - mandat for konkurranseutsetting. [source](https://api.einnsyn.no/moetesak/ms_01jk5rb57eftr9749prh0a8ex9?expand=moetemappe)  
  **Predicted** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase of X (anskaffelse, innkjøp, anbud, konkurranseutsetting, konkurransegrunnlag, utlysing av kontrakt ...), expect a competition notice from that body naming X within 365 days. Window closes 2026-02-03.  
  **Happened** 2025-03-25, 50 days later: Nordland fylkeskommune, Detailed engineering design services and verification of concept for The Future's Express Boat.. [ted:192491-2025](https://ted.europa.eu/en/notice/-/detail/192491-2025)
- **Saw** 2025-09-05: Vestland fylkeskommune, Mandat for konkurranseutsetjing - Bussanbod 2027 Nordhordland. [source](https://api.einnsyn.no/moetesak/ms_01k4ct1babea2995dbgyb8jgqf?expand=moetemappe)  
  **Predicted** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase of X (anskaffelse, innkjøp, anbud, konkurranseutsetting, konkurransegrunnlag, utlysing av kontrakt ...), expect a competition notice from that body naming X within 365 days. Window closes 2026-09-05.  
  **Happened** 2025-09-26, 21 days later: Vestland fylkeskommune, Plumping services. [ted:629561-2025](https://ted.europa.eu/en/notice/-/detail/629561-2025)
- **Saw** 2025-10-28: Bodø kommune, AD-sak: Vurdering av anskaffelser knyttet til drift av gatelys. [source](https://api.einnsyn.no/moetesak/ms_01k8mwcbzbev3rgdhpy5rmz4m9?expand=moetemappe)  
  **Predicted** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase of X (anskaffelse, innkjøp, anbud, konkurranseutsetting, konkurransegrunnlag, utlysing av kontrakt ...), expect a competition notice from that body naming X within 365 days. Window closes 2026-10-28.  
  **Happened** 2026-04-09, 163 days later: Bodø Kommune, 2026/15175 - Procurement of operation of street lights. [ted:240742-2026](https://ted.europa.eu/en/notice/-/detail/240742-2026)

Signals with no tender (false alarms): 2021-10-19 Oslo kommune; 2023-06-01 Åmli kommune; 2024-05-09 Tvedestrand kommune.
Tenders with no signal (misses): [ted:828084-2026](https://ted.europa.eu/en/notice/-/detail/828084-2026) 2026-11-27; [ted:821397-2026](https://ted.europa.eu/en/notice/-/detail/821397-2026) 2026-11-26; [ted:822526-2026](https://ted.europa.eu/en/notice/-/detail/822526-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
