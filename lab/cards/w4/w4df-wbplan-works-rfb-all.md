# PARTIAL: World Bank procurement plans: every new works line under Request for Bids

**Idea.** A works contract shows up as a new line in a project's published procurement plan before it is advertised; the invitation for bids later quotes the same reference.
**Rule.** If a works line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports)

**Verdict: PARTIAL.** fails: lead time (median 24.0 days (need 30))

| | |
|---|---|
| Signals | 8643 in the file, 5992 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 2525 of 5992 (95% interval 41% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 88%; n=5959) |
| Baseline 2: matched organisations without the signal | 27% (532 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 5.66 (95% interval 5.33 to 6.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.26 (95% interval 3.12 to 3.40) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 65 of 3461 codes ever seen in a notice |
| Lead time (signal to tender) | median 24.0 days; middle half 11.0 to 73.0; 46% at least 30 days ahead (n=2525) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach the plan line carries
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["Open - International"] | 476 | 47% (224) | n/a (0 of 0) | 7.34 |
| balanced | ["Open - International", "Open - National"] | 5992 | 42% (2525) | n/a (0 of 0) | 5.66 |
| wide | ["Open - International", "Open - National", "Limited", "Direct", "not read"] | 6507 | 39% (2532) | n/a (0 of 0) | 5.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5992 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 41% to 43% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 65 of 3461 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.66 (95% interval 5.33 to 6.02) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-12: before 44% (1838 of 4199), after 38% (687 of 1793)

## Leakage
- Signals with any linked tender: 3461. Tender on or before the signal (and none after): 59. Same procedure as the signal: 0. Share not ahead: 1.7%.
- Hits inside 7 days: 291 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3461; already in a notice on or before the signal date: 65; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-12: before 44% (1838 of 4199), after 38% (687 of 1793). Holds.

## Organisations
- 684 organisations in the signals, 663 found as buyers in the corpus (539 exact name, 0 by name inside name, 124 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-07: World Bank project P175043 (Western and Central Africa), BH - LOT 2 - Siting, Drillg and Mechanization of 1No.Borehole with 3,500 litre capacity tanks at Kpongu, Jongaand Gbegruu in the Wa Municipal of Upper | RFB | Open - National | est USD 38400.0 | planned notice 2023-07-15 | agency: Ministry of Local Government, Decentralization and Rural Dev (GH-MLGDRD-370513-CW-RFB). [source](https://documents.worldbank.org/curated/en/099070723173098969)  
  **Predicted** If a works line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2024-07-06.  
  **Happened** 2023-07-18, 11 days later: World Bank project P175043 (Western and Central Africa), BH - LOT 2 - Siting, Drilling and Mechanization of 1No. Borehole with 3,500 litre capacity tanks at Kpongu, Jonga and Gbegruu in the Wa Municipal of Upper West Region.. [OP00237136](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00237136)
- **Saw** 2025-06-12: World Bank project P177062 (Cote d'Ivoire), Travaux de Construction de dix huit (18) Ecoles Maternelles et Primaires (EMP) dans lesCommunes de Man, Odienné,Boundiali, Tengréla, Ferkéssédougou, O | RFB | Open - National | est USD 9010000.0 | planned notice 2025-07-13 | agency: URBAN SANITATION AND RESILIENCE PROJECT (CI-PARU-494998-CW-RFB). [source](https://documents.worldbank.org/curated/en/099061225093589918)  
  **Predicted** If a works line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2026-06-12.  
  **Happened** 2025-11-25, 166 days later: World Bank project P177062 (Cote d'Ivoire), Travaux de Construction de dix huit (18) Ecoles Maternelles et Primaires (EMP) dans les Communes de Man, Odienné, Boundiali, Tengréla, Ferkéssédougou, Ouangolodougou et Bouna. [OP00411574](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00411574)
- **Saw** 2025-09-02: World Bank project P172627 (Malawi), Construction of workshops and office buildings at Mzuzu and Livingstonia Technical Colleges | RFB | Open - National | est USD 280000.0 | planned notice 2025-08-27 | agency: Ministry of Education (MW-MOE-506027-CW-RFB). [source](https://documents.worldbank.org/curated/en/099090225122014586)  
  **Predicted** If a works line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2026-09-02.  
  **Happened** 2025-09-08, 6 days later: World Bank project P172627 (Malawi), Construction of workshops and office buildings at Mzuzu and Livingstonia Technical Colleges. [OP00377271](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00377271)
- **Saw** 2025-09-23: World Bank project P172769 (Western and Central Africa), Travaux de réhabilitation de deux (02) retenues d'eaux y compris l’aménagement des parcelles irriguées pour les activités de maraichagedans la région  | RFB | Open - National | est USD 2050000.0 | planned notice 2025-11-17 | agency: COORDINATION OF WEST AFRICA FOOD SYSTEM RESILIENCE PROGRAM ( (TG-FSRPTOGO-512311-CW-RFB). [source](https://documents.worldbank.org/curated/en/099092325100514922)  
  **Predicted** If a works line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2026-09-23.  
  **Happened** 2025-12-05, 73 days later: World Bank project P172769 (Western and Central Africa), Travaux de réhabilitation de deux (02) retenues d'eaux y compris l’aménagement des parcelles irriguées pour les activités de maraichage dans la région des Savanes dans le cadre du PURS.. [OP00414046](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00414046)
- **Saw** 2025-11-18: World Bank project P180076 (Ethiopia), Procurement of Construction for Gravel Acess Road (36KM) From Semurobi to Hadeleela and two medium Span ( 16 m & 18m span) Bridges. | RFB | Open - National | est USD 2400000.0 | planned notice 2025-12-09 | agency: Afar Region RPCU (ET-AFR-RPCU-522520-CW-RFB). [source](https://documents.worldbank.org/curated/en/099111825053628561)  
  **Predicted** If a works line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2026-11-18.  
  **Happened** 2025-12-12, 24 days later: World Bank project P180076 (Ethiopia), Procurement of Construction for  Gravel Acess Road (36KM) From Semurobi to  Hadeleela   and  two medium Span ( 16 m & 18m span)  Bridges.. [OP00415289](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00415289)

Signals with no tender (false alarms): 2025-04-24 World Bank project P126498 (Rwanda) (RW-RTDA-485547-CW-RFB); 2023-11-10 World Bank project P156797 (Nepal) (NP-MOLD-388179-CW-RFB); 2024-09-30 World Bank project P178673 (Senegal) (SN-PISEA-444285-CW-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.
