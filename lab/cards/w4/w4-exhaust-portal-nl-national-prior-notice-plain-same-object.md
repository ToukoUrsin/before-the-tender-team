# PARTIAL: Netherlands: national prior notice (type VAK) without market-consultation wording in the title, same object

**Idea.** A Dutch buyer publishes a prior notice (vooraankondiging) on TenderNed as a national notice, so it never reaches TED; the contract notice for the same thing follows on TenderNed (and on TED when it is above the threshold).
**Rule.** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title has no market-consultation wording, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TenderNed publication list, type VAK with europees=false

**Verdict: PARTIAL.** fails: lead time (median 26.0 days (need 30))

| | |
|---|---|
| Signals | 509 in the file, 394 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 145 of 394 (95% interval 32% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.3% (organisation level; after the signal: 37%; n=394) |
| Baseline 2: matched organisations without the signal | 1.3% (330 control organisations) |
| Same organisations, same length of time just before the signal | 5.4% |
| Lift over random days | 6.82 (95% interval 4.43 to 10.51) |
| Lift over matched organisations | 25.53 (95% interval 11.18 to 58.26) |
| Lead time (signal to tender) | median 26.0 days; middle half 11.0 to 75.0; 46% at least 30 days ahead (n=145) |
| Real tenders in scope | 43740; caught 275 (0.6%); missed 43465 |
| Of those in Viran's dataset | 204 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 447 | 35% (156) | 0.5% (231 of 43740) | 10.39 |
| balanced | 365 | 394 | 37% (145) | 0.6% (275 of 43740) | 6.82 |
| wide | 540 | 347 | 39% (136) | 0.7% (310 of 43740) | 5.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 394 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 32% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.82 (95% interval 4.43 to 10.51) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.53 (95% interval 11.18 to 58.26) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 26.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-28: before 36% (100 of 276), after 38% (45 of 118)

## Leakage
- Signals with any linked tender: 200. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 25 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-28: before 36% (100 of 276), after 38% (45 of 118). Holds.

## Organisations
- 242 organisations in the signals, 238 found as buyers in the corpus (236 exact name, 1 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-22: Rijksvastgoedbedrijf, Kantoor Vol Afval (KaVA), circulair herontwikkelen kantoorgebouw op voormalig vliegkamp Valkenburg (TNVAK-244753). [source](https://www.tenderned.nl/aankondigingen/overzicht/244753)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title has no market-consultation wording, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2022-11-22.  
  **Happened** 2021-12-18, 26 days later: Rijksvastgoedbedrijf, Kantoor Vol Afval (KaVA), circulair herontwikkelen kantoorgebouw op voormalig vliegkamp Valkenburg. [tenderned:247437](https://www.tenderned.nl/aankondigingen/overzicht/247437)
- **Saw** 2022-06-21: IUC-Noord, MT begeleiding (TNVAK-264967). [source](https://www.tenderned.nl/aankondigingen/overzicht/264967)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title has no market-consultation wording, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2023-06-21.  
  **Happened** 2022-11-16, 148 days later: IUC-Noord, Begeleidingstrajecten verduurzaming monumenten. [tenderned:279122](https://www.tenderned.nl/aankondigingen/overzicht/279122)
- **Saw** 2023-04-06: Gemeente Sint-Michielsgestel, Vooraankondiging verkoop oude gemeentehuis Gemeente Sint-Michielsgestel (TNVAK-293739). [source](https://www.tenderned.nl/aankondigingen/overzicht/293739)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title has no market-consultation wording, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2024-04-05.  
  **Happened** 2023-04-09, 3 days later: Gemeente Sint-Michielsgestel, Vooraankondiging verkoop oude gemeentehuis Gemeente Sint-Michielsgestel. [tenderned:294414](https://www.tenderned.nl/aankondigingen/overzicht/294414)
- **Saw** 2023-08-23: VNG Realisatie, EASM dienst (TNVAK-307905). [source](https://www.tenderned.nl/aankondigingen/overzicht/307905)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title has no market-consultation wording, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2024-08-22.  
  **Happened** 2023-11-06, 75 days later: VNG (Realisatie BV), External Attack Surface Management. [tenderned:315900](https://www.tenderned.nl/aankondigingen/overzicht/315900)
- **Saw** 2025-10-16: Gemeente Amersfoort, Herinrichting Indische Buurt (TNVAK-397288). [source](https://www.tenderned.nl/aankondigingen/overzicht/397288)  
  **Predicted** If a Dutch buyer publishes a national prior notice (vooraankondiging, type VAK) on TenderNed whose title has no market-consultation wording, expect its contract notice whose title or description contains the two rarest words of the prior notice's title, on TenderNed or TED within 365 days. Window closes 2026-10-16.  
  **Happened** 2025-10-27, 11 days later: Gemeente Amersfoort, Herinrichting Indische Buurt. [tenderned:398567](https://www.tenderned.nl/aankondigingen/overzicht/398567)

Signals with no tender (false alarms): 2021-01-14 Dienst Justitiële Inrichtingen - Specialistisch Inkoop Centrum (TNVAK-216764); 2023-04-03 Gemeente Amsterdam (TNVAK-293553); 2024-09-25 Gemeente Urk (TNVAK-350800).
Tenders with no signal (misses): [tenderned:451238](https://www.tenderned.nl/aankondigingen/overzicht/451238) 2026-11-28; [tenderned:451242](https://www.tenderned.nl/aankondigingen/overzicht/451242) 2026-11-28; [tenderned:451251](https://www.tenderned.nl/aankondigingen/overzicht/451251) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-exhaust-portal-nl-tenderned-all-calls.jsonl (44890 tenders). Thresholds: lab/bench.py, top of file.
