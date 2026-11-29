# PARTIAL: TED market consultation that a later call formally names

**Idea.** A buyer consults the market on TED; the call that follows names the consultation notice in its own form fields.
**Rule.** If a buyer publishes a market consultation notice on TED, expect a call on TED that formally names that notice within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (2.9%, 95% interval 1.9% to 4.4% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2513 in the file, 753 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.9%: 22 of 753 (95% interval 1.9% to 4.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 92%; n=753) |
| Baseline 2: matched organisations without the signal | 86% (1889 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.05 (95% interval 1.02 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.04 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 81 codes ever seen in a notice |
| Lead time (signal to tender) | median 102.5 days; middle half 77.2 to 133.2; 100% at least 30 days ahead (n=22) |
| Real tenders in scope | 43183; caught 133 (0.3%); missed 43050 |
| Of those in Viran's dataset | 1331 in scope, 20 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1569 | 3.1% (49) | 0.2% (96 of 43183) | 1.09 |
| balanced | 365 | 753 | 2.9% (22) | 0.3% (133 of 43183) | 1.05 |
| wide | 540 | 187 | 1.1% (2) | 0.3% (135 of 43183) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 753 scoreable signals (need 30)
- FAIL **hit rate**: 2.9%, 95% interval 1.9% to 4.4% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.02 to 1.09) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 102.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-09: before 2.8% (15 of 529), after 3.1% (7 of 224)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2513.
- Codes seen in any notice: 81; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-10-09: before 2.8% (15 of 529), after 3.1% (7 of 224). Holds.

## Organisations
- 898 organisations in the signals, 898 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 614 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-23: Vysoká škola báňská - Technická univerzita Ostrava, „Výpočetní cluster VC III“ a „HPCQC – AI výpočetní cluster“ (335436-2025). [source](https://ted.europa.eu/en/notice/-/detail/335436-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED that formally names that notice within 365 days. Window closes 2026-05-23.  
  **Happened** 2025-08-08, 77 days later: Vysoká škola báňská - Technická univerzita Ostrava, Rozšíření kapacit datového centra IT4Innovations. [ted:521959-2025](https://ted.europa.eu/en/notice/-/detail/521959-2025)
- **Saw** 2025-09-01: Kansaneläkelaitos, Markkinavuoropuhelu - Kutsu osallistua Kelan suurtehoskannereiden huoltopalveluhankinnan markkinavuoropuheluun (566618-2025). [source](https://ted.europa.eu/en/notice/-/detail/566618-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED that formally names that notice within 365 days. Window closes 2026-09-01.  
  **Happened** 2026-02-27, 179 days later: Kansaneläkelaitos, Kelan suurtehoskannereiden huoltopalvelun hankinta. [ted:140544-2026](https://ted.europa.eu/en/notice/-/detail/140544-2026) (in Viran's dataset)
- **Saw** 2025-10-09: Yleisradio Oy, TIETOPYYNTÖ / AWS-julkipilvipalvelut (663649-2025). [source](https://ted.europa.eu/en/notice/-/detail/663649-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED that formally names that notice within 365 days. Window closes 2026-10-09.  
  **Happened** 2026-02-17, 131 days later: Yleisradio Oy, AWS -julkipilvipalveluiden jälleenmyynti- ja laskutuspalvelut. [ted:111485-2026](https://ted.europa.eu/en/notice/-/detail/111485-2026) (in Viran's dataset)
- **Saw** 2025-10-23: Fintraffic Raide Oy, Kutsu markkinainfoon koskien Raideliikenteenohjauksen sovelluskehittämisen asiantuntijapalvelut 2026-2041 DPS:n perustamista (698683-2025). [source](https://ted.europa.eu/en/notice/-/detail/698683-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED that formally names that notice within 365 days. Window closes 2026-10-23.  
  **Happened** 2025-12-19, 57 days later: Fintraffic Raide Oy, Dynaaminen hankintajärjestelmä (DPS): Raideliikenteenohjauksen tuotekehityksen asiantuntijapalvelut 2026-2041. [ted:846174-2025](https://ted.europa.eu/en/notice/-/detail/846174-2025)
- **Saw** 2025-10-31: Hollolan kunta, Kutsu markkinavuoropuheluun: Hollolan kunnan koululaiskuljetukset sekä palvelu- ja asiointiliikenne (722211-2025). [source](https://ted.europa.eu/en/notice/-/detail/722211-2025)  
  **Predicted** If a buyer publishes a market consultation notice on TED, expect a call on TED that formally names that notice within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-02-10, 102 days later: Hollolan kunta, Hollolan kunnan oppilaskuljetukset sekä palvelu- ja asiointiliikenne. [ted:94356-2026](https://ted.europa.eu/en/notice/-/detail/94356-2026)

Signals with no tender (false alarms): 2025-03-28 Azienda Sanitaria Locale Salerno (201656-2025); 2025-09-30 Espoon seudun koulutuskuntayhtymä Omnia (636498-2025); 2025-10-06 Landelijk Bureau Inning Onderhoudsbijdragen (653662-2025).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-formal-refs.jsonl (45959 tenders). Thresholds: lab/bench.py, top of file.
