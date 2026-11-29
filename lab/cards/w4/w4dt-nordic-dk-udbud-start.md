# PROVEN: Denmark: board agenda item that starts or approves a tender (Udbud af ...)

**Idea.** When a Danish municipal or regional committee has an agenda item named 'Udbud af X' or 'Godkendelse af udbudsstrategi for X', the EU tender for X from that body follows.
**Rule.** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender for X (udbud, udbudsstrategi, licitation, anskaffelse af, indkøb af ...), expect a competition notice from that body naming X within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Danish municipal and regional board agendas and minutes (FirstAgenda publication sites, one open JSON API per body; for Copenhagen the city's own agenda site www.kk.dk/dagsordener-og-referater)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 88 in the file, 82 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 41 of 82 (95% interval 39% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 50%; n=82) |
| Baseline 2: matched organisations without the signal | 6.3% (26 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 2.01 (95% interval 1.30 to 3.09) |
| Lift over matched organisations | 7.28 (95% interval 3.20 to 16.55) |
| Lead time (signal to tender) | median 78.0 days; middle half 35.0 to 205.0; 78% at least 30 days ahead (n=41) |
| Real tenders in scope | 2297; caught 73 (3.2%); missed 2224 |
| Of those in Viran's dataset | 83 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 86 | 36% (31) | 2.0% (46 of 2297) | 2.22 |
| balanced | 365 | 82 | 50% (41) | 3.2% (73 of 2297) | 2.01 |
| wide | 540 | 78 | 51% (40) | 3.7% (86 of 2297) | 1.87 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 82 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 39% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.01 (95% interval 1.30 to 3.09) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.28 (95% interval 3.20 to 16.55) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-11: before 47% (27 of 57), after 56% (14 of 25)

## Leakage
- Signals with any linked tender: 47. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-11: before 47% (27 of 57), after 56% (14 of 25). Holds.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-21: Region Midtjylland, Udbudsstrategi for udvidelse af Aarhus Universitetshospital Psykiatrien som OPP-projekt. [source](https://dagsorden.rm.dk/vis?id=7c33707c-b425-4794-b7f0-33e3f3408054&punktid=eff07478-e363-4b7e-a138-59ef1b566e3c)  
  **Predicted** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender for X (udbud, udbudsstrategi, licitation, anskaffelse af, indkøb af ...), expect a competition notice from that body naming X within 365 days. Window closes 2024-06-20.  
  **Happened** 2023-07-10, 19 days later: Psykiatrien i Region Midtjylland, Udbud af udvidelse af AUH Psykiatrien ved Aarhus Universitetshospital som OPP. [ted:416296-2023](https://ted.europa.eu/en/notice/-/detail/416296-2023)
- **Saw** 2023-08-21: Københavns Kommune, Rammer for udbud af specialiserede indsatser for særligt udsatte unge. [source](https://www.kk.dk/dagsordener-og-referater/Besk%C3%A6ftigelses-%20og%20Integrationsudvalget/m%C3%B8de-21082023/referat/punkt-10)  
  **Predicted** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender for X (udbud, udbudsstrategi, licitation, anskaffelse af, indkøb af ...), expect a competition notice from that body naming X within 365 days. Window closes 2024-08-20.  
  **Happened** 2023-11-07, 78 days later: Københavns Kommune - Beskæftigelses- og Integrationsforvaltningen, Prækvalifikation for udbud af specialiserede beskæftigelsesindsatser for særligt udsatte unge. [ted:675985-2023](https://ted.europa.eu/en/notice/-/detail/675985-2023)
- **Saw** 2023-12-21: Region Midtjylland, Ny Psykiatri i Viborg: Godkendelse af udbudsstrategi samt bevilling til projekteringsarbejdet i 2024. [source](https://dagsorden.rm.dk/vis?id=3709d6c9-fcdd-43ca-8c73-61089f06b4b7&punktid=37c1fcdc-3817-435b-9fb8-ab576aba667e)  
  **Predicted** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender for X (udbud, udbudsstrategi, licitation, anskaffelse af, indkøb af ...), expect a competition notice from that body naming X within 365 days. Window closes 2024-12-20.  
  **Happened** 2024-10-04, 288 days later: Region Midtjylland, Udbud af totalentreprise med tidlig entreprenørinddragelse, Ny Psykiatri Viborg. [ted:599142-2024](https://ted.europa.eu/en/notice/-/detail/599142-2024)
- **Saw** 2024-05-27: Københavns Kommune, Udbud af restaffald (forbrændingsegnet affald). [source](https://www.kk.dk/dagsordener-og-referater/Teknik-%20og%20Milj%C3%B8udvalget/m%C3%B8de-27052024/referat/punkt-13)  
  **Predicted** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender for X (udbud, udbudsstrategi, licitation, anskaffelse af, indkøb af ...), expect a competition notice from that body naming X within 365 days. Window closes 2025-05-27.  
  **Happened** 2024-12-18, 205 days later: Københavns Kommune, Teknik- og Miljøforvaltningen, NY  Udbud af forbrænding af restaffald fra Dragør, Frederiksberg, Hvidovre, Københavns og Tårnby kommuner. [ted:775444-2024](https://ted.europa.eu/en/notice/-/detail/775444-2024)
- **Saw** 2025-04-08: Københavns Kommune, Udkast til udbudsmateriale vedr. rammeaftale om juridisk bistand (advokatydelser). [source](https://www.kk.dk/dagsordener-og-referater/%C3%98konomiudvalget/m%C3%B8de-08042025/referat/punkt-11)  
  **Predicted** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender for X (udbud, udbudsstrategi, licitation, anskaffelse af, indkøb af ...), expect a competition notice from that body naming X within 365 days. Window closes 2026-04-08.  
  **Happened** 2025-05-13, 35 days later: Københavns Kommune - Økonomiforvaltningen, Udbud af Juridisk bistand. [ted:306593-2025](https://ted.europa.eu/en/notice/-/detail/306593-2025)

Signals with no tender (false alarms): 2022-02-01 Ballerup Kommune; 2023-02-01 Region Sjælland; 2023-11-27 Aarhus Kommune.
Tenders with no signal (misses): [ted:825400-2026](https://ted.europa.eu/en/notice/-/detail/825400-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27; [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
