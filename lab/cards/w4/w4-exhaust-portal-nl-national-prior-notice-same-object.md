# PROVEN: Netherlands: national prior notices on TenderNed (vooraankondiging, not European), same object

**Idea.** A Dutch buyer publishes a prior notice (vooraankondiging) on TenderNed as a national notice, so it never reaches TED; the contract notice for the same thing follows on TenderNed (and on TED when it is above the threshold).
**Rule.** If a Dutch buyer publishes a national prior notice (vooraankondiging) on TenderNed, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TenderNed publication list, type VAK with europees=false

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 933 in the file, 726 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 231 of 726 (95% interval 29% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 32%; n=726) |
| Baseline 2: matched organisations without the signal | 1.7% (383 control organisations) |
| Same organisations, same length of time just before the signal | 4.9% |
| Lift over random days | 6.33 (95% interval 4.53 to 8.83) |
| Lift over matched organisations | 17.67 (95% interval 10.23 to 30.54) |
| Lead time (signal to tender) | median 59.0 days; middle half 19.5 to 144.5; 64% at least 30 days ahead (n=231) |
| Real tenders in scope | 50591; caught 467 (0.9%); missed 50124 |
| Of those in Viran's dataset | 257 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 828 | 26% (213) | 0.7% (330 of 50591) | 7.85 |
| balanced | 365 | 726 | 32% (231) | 0.9% (467 of 50591) | 6.33 |
| wide | 540 | 634 | 34% (218) | 1.1% (539 of 50591) | 5.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 726 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 29% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.33 (95% interval 4.53 to 8.83) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.67 (95% interval 10.23 to 30.54) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-30: before 32% (164 of 508), after 31% (67 of 218)

## Leakage
- Signals with any linked tender: 307. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-30: before 32% (164 of 508), after 31% (67 of 218). Holds.

## Organisations
- 312 organisations in the signals, 307 found as buyers in the corpus (305 exact name, 1 by name inside name, 1 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-17: SURF B.V., Marktconsultatie e-Portfolio software (TNVAK-264699). [source](https://www.tenderned.nl/aankondigingen/overzicht/264699)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging) on TenderNed, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2023-06-17.  
  **Happened** 2023-02-22, 250 days later: SURF B.V., e-portfolio & programmatisch toetsen. [ted:112843-2023](https://ted.europa.eu/en/notice/-/detail/112843-2023)
- **Saw** 2023-04-14: Gemeente Heemskerk, Partnerselectieprocedure ontwikkeling Eikenhof 2 Heemskerk (TNVAK-294987). [source](https://www.tenderned.nl/aankondigingen/overzicht/294987)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging) on TenderNed, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2024-04-13.  
  **Happened** 2023-04-20, 6 days later: Gemeente Heemskerk, Partnerselectieprocedure ontwikkeling Eikenhof 2 Heemskerk. [tenderned:295745](https://www.tenderned.nl/aankondigingen/overzicht/295745)
- **Saw** 2023-11-23: Waterschap Vallei en Veluwe, Vervangen schakelkasten rwzi Amersfoort (TNVAK-317700). [source](https://www.tenderned.nl/aankondigingen/overzicht/317700)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging) on TenderNed, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2024-11-22.  
  **Happened** 2023-12-12, 19 days later: Waterschap Vallei en Veluwe, Vervangen schakelkasten rwzi Amersfoort. [tenderned:319641](https://www.tenderned.nl/aankondigingen/overzicht/319641)
- **Saw** 2024-02-06: Provincie Overijssel, Provincie Overijssel -  Groot onderhoud N350 (Wierden - Rijssen) (TNVAK-325233). [source](https://www.tenderned.nl/aankondigingen/overzicht/325233)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging) on TenderNed, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2025-02-05.  
  **Happened** 2024-04-05, 59 days later: Provincie Overijssel, Provincie Overijssel -  Groot onderhoud N350 (Wierden - Rijssen). [tenderned:331632](https://www.tenderned.nl/aankondigingen/overzicht/331632)
- **Saw** 2025-11-24: De Nederlandsche Bank N.V., Marktconsultatie lease auto's en aanverwante diensten (TNVAK-402399). [source](https://www.tenderned.nl/aankondigingen/overzicht/402399)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging) on TenderNed, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2026-11-24.  
  **Happened** 2026-04-17, 144 days later: De Nederlandsche Bank N.V., Leaseauto's en aanverwante diensten. [ted:264088-2026](https://ted.europa.eu/en/notice/-/detail/264088-2026)

Signals with no tender (false alarms): 2021-01-14 Dienst Justitiële Inrichtingen - Specialistisch Inkoop Centrum (TNVAK-216764); 2023-08-01 VU medisch centrum (TNVAK-306544); 2024-10-04 Stichting Hogeschool Utrecht (TNVAK-352148).
Tenders with no signal (misses): [tenderned:451238](https://www.tenderned.nl/aankondigingen/overzicht/451238) 2026-11-28; [tenderned:451242](https://www.tenderned.nl/aankondigingen/overzicht/451242) 2026-11-28; [tenderned:451251](https://www.tenderned.nl/aankondigingen/overzicht/451251) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-nl-tenderned-all-calls.jsonl (44890 tenders). Thresholds: lab/bench.py, top of file.
