# PARTIAL: Czechia: on opening day every bid is above the buyer's estimate, and the same object comes back as a new call

**Idea.** If every bid is above the buyer's estimated value on opening day, the buyer may cancel and come back with a new call.
**Rule.** If every bid is above the estimate on opening day, expect a new call from the same authority whose title starts with the same 30 characters within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Registr verejnych zakazek open data: opening date, bid prices, estimated value

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 0.84 to 1.65) over a baseline of 11%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 500 in the file, 500 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 65 of 500 (95% interval 10% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 13%; n=500) |
| Baseline 2: matched organisations without the signal | 0.1% (330 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.18 (95% interval 0.84 to 1.65) |
| Lift over matched organisations | 59.55 (95% interval 9.08 to 390.36) |
| Lead time (signal to tender) | median 36.0 days; middle half 14.0 to 84.0; 57% at least 30 days ahead (n=65) |
| Real tenders in scope | 52072; caught 126 (0.2%); missed 51946 |
| Of those in Viran's dataset | 66 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 500 | 9.8% (49) | 0.2% (82 of 52072) | 1.32 |
| balanced | 180 | 500 | 13% (65) | 0.2% (126 of 52072) | 1.18 |
| wide | 365 | 450 | 18% (81) | 0.4% (203 of 52072) | 0.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 500 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 10% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 0.84 to 1.65) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 59.55 (95% interval 9.08 to 390.36) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 500 of 500 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-04: before 14% (50 of 351), after 10% (15 of 149)

## Leakage
- Signals with any linked tender: 92. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (6.2%). Signals dated by an archive copy or an estimate: 500. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-04: before 14% (50 of 351), after 10% (15 of 149). Holds.

## Organisations
- 110 organisations in the signals, 110 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 75 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-09: Ministerstvo práce a sociálních věcí, Opening day: every bid above the estimate (lowest bid 1.02 x estimate, 1 bids): Nákup nábytku - registratury č. 2 (DVZNR 02/2024). [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00022223)  
  **Predicted** If every bid is above the estimate on opening day, expect a new call from the same authority whose title starts with the same 30 characters within 365 days. Window closes 2025-03-08.  
  **Happened** 2024-10-15, 36 days later: Ministerstvo práce a sociálních věcí, Nákup nábytku - registratury č. 3 (DVZNR 03/2024). [rvz:RVZ2500003127](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00032914)
- **Saw** 2024-09-27: Město Brandýs nad Labem-Stará Boleslav, Opening day: every bid above the estimate (lowest bid 1.24 x estimate, 3 bids): Přemostění Labe mezi Brandýsem nad Labem a Starou Boleslaví II.. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-24-V00021299)  
  **Predicted** If every bid is above the estimate on opening day, expect a new call from the same authority whose title starts with the same 30 characters within 365 days. Window closes 2025-03-26.  
  **Happened** 2025-01-28, 123 days later: Město Brandýs nad Labem-Stará Boleslav, Přemostění Labe mezi Brandýsem nad Labem a Starou Boleslaví. [rvz:RVZ2500080722](https://isvz.nipez.cz/opendata/nova)
- **Saw** 2025-05-12: KELY 99 s.r.o., Opening day: every bid above the estimate (lowest bid 1.30 x estimate, 2 bids): Úspora energie objektu Mikulov, Náměstí č.p. 200 – 3. etapa. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00006661)  
  **Predicted** If every bid is above the estimate on opening day, expect a new call from the same authority whose title starts with the same 30 characters within 365 days. Window closes 2025-11-08.  
  **Happened** 2025-08-04, 84 days later: KELY 99 s.r.o., Úspora energie objektu Mikulov, Náměstí č.p. 200 – 4. etapa. [rvz:RVZ2500213579](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00025969)
- **Saw** 2025-07-04: Ministerstvo obrany, Opening day: every bid above the estimate (lowest bid 5.81 x estimate, 1 bids): Nákup spotřeb. zdrav. materiálu obkladu pro ohřev nebo ochlazení. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00015794)  
  **Predicted** If every bid is above the estimate on opening day, expect a new call from the same authority whose title starts with the same 30 characters within 365 days. Window closes 2025-12-31.  
  **Happened** 2025-07-18, 14 days later: Ministerstvo obrany, Nákup spotřeb. zdrav. materiálu  ABO setu pro určování krevních skupin. [rvz:RVZ2500106129](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00024177)
- **Saw** 2025-07-17: Ministerstvo práce a sociálních věcí, Opening day: every bid above the estimate (lowest bid 1.13 x estimate, 3 bids): DNS CNS ICT Dodávka NTB a příslušenství pro potřeby MPSV. [source](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00015349)  
  **Predicted** If every bid is above the estimate on opening day, expect a new call from the same authority whose title starts with the same 30 characters within 365 days. Window closes 2026-01-13.  
  **Happened** 2025-07-24, 7 days later: Ministerstvo práce a sociálních věcí, DNS CNS ICT Dodávka NTB a příslušenství pro potřeby ČSSZ. [rvz:RVZ2500225838](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00024800)

Signals with no tender (false alarms): 2025-05-13 Město Hostivice; 2024-04-25 Úřad práce České republiky; 2025-07-17 Ministerstvo obrany.
Tenders with no signal (misses): [ted:752705-2026](https://ted.europa.eu/en/notice/-/detail/752705-2026) 2026-10-30; [ted:753117-2026](https://ted.europa.eu/en/notice/-/detail/753117-2026) 2026-10-30; [ted:753173-2026](https://ted.europa.eu/en/notice/-/detail/753173-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-01 to 2026-10-30; plus lab/corpus_extra/w4cd-czsk-cz-rvz-calls.jsonl (154390 tenders). Thresholds: lab/bench.py, top of file.
