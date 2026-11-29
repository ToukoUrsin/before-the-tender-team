# PROVEN: Central Europe (CZ, PL, SK, HU, SI): the review body cancels the whole procedure

**Idea.** When a review body cancels the whole procedure or the call itself, the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If the national review body orders a procedure cancelled or annuls the call itself (Czechia, Poland, Slovakia, Hungary, Slovenia), expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Review-body decisions of five countries: Poland (KIO rulings, orzeczenia.uzp.gov.pl), Slovakia (UVO decisions on objections, uvo.gov.sk), Hungary (Arbitration Board decisions, dontobizottsag.kozbeszerzes.hu), Slovenia (review commission decisions, dkom.si); Czechia (UOHS decision collection, uohs.gov.cz)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 144 in the file, 130 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 60 of 130 (95% interval 38% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 46%; n=130) |
| Baseline 2: matched organisations without the signal | 1.4% (415 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 2.74 (95% interval 1.80 to 4.18) |
| Lift over matched organisations | 26.30 (95% interval 7.21 to 95.97) |
| Lead time (signal to tender) | median 36.0 days; middle half 14.8 to 104.8; 55% at least 30 days ahead (n=60) |
| Real tenders in scope | 34995; caught 155 (0.4%); missed 34840 |
| Of those in Viran's dataset | 183 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 136 | 36% (49) | 0.3% (109 of 34995) | 3.09 |
| balanced | 240 | 130 | 46% (60) | 0.4% (155 of 34995) | 2.74 |
| wide | 365 | 116 | 54% (63) | 0.5% (179 of 34995) | 2.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 130 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 38% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.74 (95% interval 1.80 to 4.18) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.30 (95% interval 7.21 to 95.97) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 144 of 144 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-01: before 49% (45 of 91), after 38% (15 of 39)

## Leakage
- Signals with any linked tender: 78. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 2.6%.
- Hits inside 7 days: 8 (13%). Signals dated by an archive copy or an estimate: 144. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-01: before 49% (45 of 91), after 38% (15 of 39). Holds.

## Organisations
- 130 organisations in the signals, 130 found as buyers in the corpus (41 exact name, 0 by name inside name, 0 by key words, 89 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-18: OBČINA BOVEC, The review commission annuls the whole procedure | challenged notice 337877-2023: Dobava in montaža opreme za športno dvorano z upoštevanjem okoljskega vidika (SVN 018-095/2023). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2023101114575702/)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Czechia, Poland, Slovakia, Hungary, Slovenia), expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2024-06-14.  
  **Happened** 2024-01-30, 104 days later: OBČINA BOVEC, Dobava in montaža opreme za športno dvorano z upoštevanjem okoljskega vidika - 3. postopek. [ted:61077-2024](https://ted.europa.eu/en/notice/-/detail/61077-2024)
- **Saw** 2024-04-29: ELEKTRO LJUBLJANA, podjetje za distribucijo električne energije, d.d., The review commission annuls the whole procedure | challenged notice 102447-2024: Dobava števcev električne energije s PLC komunikacijskim vmesnikom (SVN 018-030/2024). [source](https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2024042218512317/)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Czechia, Poland, Slovakia, Hungary, Slovenia), expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2024-12-25.  
  **Happened** 2024-05-13, 14 days later: ELEKTRO LJUBLJANA, podjetje za distribucijo električne energije, d.d., Dobava števcev električne energije s PLC komunikacijskim vmesnikom. [ted:278629-2024](https://ted.europa.eu/en/notice/-/detail/278629-2024)
- **Saw** 2024-04-30: Ministerstvo zdravotníctva Slovenskej republiky, UVO orders the buyer to cancel the procedure | challenged notice 672946-2023: Stacionárny angiografický röntgenový systém a USG prístroj pre TTE/TEE a ICE s príslušenstvom a SW pre EP procedúry s integráciou do angiografického systému (SVK 5896-6000/2024-OD). [source](https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/14017?cHash=c9a394905ea90c1f51dde60f9d895279)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Czechia, Poland, Slovakia, Hungary, Slovenia), expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2024-12-26.  
  **Happened** 2024-06-04, 35 days later: Ministerstvo zdravotníctva Slovenskej republiky, „Stacionárny angiografický röntgenový systém a USG prístroj pre TTE/TEE a ICE s príslušenstvom a SW pre EP procedúry s integráciou do angiografického systému II“. [ted:327597-2024](https://ted.europa.eu/en/notice/-/detail/327597-2024)
- **Saw** 2025-03-26: Nemocnice Rudolfa a Stefanie Benešov, a.s., nemocnice Středočeského kraje, UOHS cancels the tender procedure | challenged notice 638933-2024: Rekonstrukce pavilonu gynekologie včetně vybudování 6. centrálního operačního sálu (CZE S1001/2024/VZ). [source](https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-22746.html)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Czechia, Poland, Slovakia, Hungary, Slovenia), expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2025-11-21.  
  **Happened** 2025-03-31, 5 days later: Nemocnice Rudolfa a Stefanie Benešov, a.s., nemocnice Středočeského kraje, Rekonstrukce pavilonu gynekologie včetně vybudování 6. centrálního operačního sálu. [ted:205421-2025](https://ted.europa.eu/en/notice/-/detail/205421-2025)
- **Saw** 2025-05-01: Jász-Nagykun-Szolnok Vármegyei Hetényi Géza Kórház-Rendelőintézet, The Arbitration Board annuls the call for competition | challenged notice 30806-2025: Élelmezési nyersanyagok beszerzése (HUN D.197/2025). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/14918/reszletek/)  
  **Predicted** If the national review body orders a procedure cancelled or annuls the call itself (Czechia, Poland, Slovakia, Hungary, Slovenia), expect a new TED competition notice from the same buyer for the same object (a different procedure) within 240 days of the decision being public. Window closes 2025-12-27.  
  **Happened** 2025-10-24, 176 days later: Jász-Nagykun-Szolnok Vármegyei Hetényi Géza Kórház-Rendelőintézet, Élelmezési nyersanyagok beszerzése 11 részben. [ted:702165-2025](https://ted.europa.eu/en/notice/-/detail/702165-2025)

Signals with no tender (false alarms): 2021-05-03 Ministrstvo za izobraževanje, znanost in šport (SVN 018-051/2021); 2022-10-12 Ministerstvo vnitra (CZE S0309/2022/VZ); 2025-02-08 Gmina Stężyca (POL KIO 4503/24).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27; [ted:824889-2026](https://ted.europa.eu/en/notice/-/detail/824889-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
