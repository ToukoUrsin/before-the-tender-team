# PROVEN: Finland (Hilma): same rule without the first-appearance filter

**Idea.** When a Finnish buyer publishes a design, engineering-study or design-contest notice on Hilma whose title names a project, the works tender carrying that project name follows; national (below EU threshold) notices are included at both ends.
**Rule.** If a Finnish buyer's design or study notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi), contract notices incl. national ones, design and engineering services (CPV 71) and design contests

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1951 in the file, 955 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 239 of 955 (95% interval 22% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.6% (organisation level; after the signal: 25%; n=955) |
| Baseline 2: matched organisations without the signal | 0.0% (255 control organisations) |
| Same organisations, same length of time just before the signal | 9.1% |
| Lift over random days | 2.88 (95% interval 2.29 to 3.64) |
| Lift over matched organisations | 266.11 (95% interval 33.65 to 2104.58) |
| Lead time (signal to tender) | median 326.0 days; middle half 180.0 to 443.0; 95% at least 30 days ahead (n=239) |
| Real tenders in scope | 19930; caught 722 (3.6%); missed 19208 |
| Of those in Viran's dataset | 246 in scope, 9 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 organisations; 0.67 = two words used by at most 50; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 832 | 25% (207) | 3.0% (597 of 19930) | 2.65 |
| balanced | 0.67 | 955 | 25% (239) | 3.6% (722 of 19930) | 2.88 |
| wide | 0.34 | 1372 | 29% (398) | 7.9% (1569 of 19930) | 2.74 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 955 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 22% to 28% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.88 (95% interval 2.29 to 3.64) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 266.11 (95% interval 33.65 to 2104.58) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 326.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-21: before 27% (180 of 669), after 21% (59 of 286)

## Leakage
- Signals with any linked tender: 525. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (1.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-21: before 27% (180 of 669), after 21% (59 of 286). Holds.

## Organisations
- 478 organisations in the signals, 478 found as buyers in the corpus (478 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-10: Iisalmen kaupunki, Tuntiveloituksella vuosien 2022 – 2023 aikana tehtävistä LVI-suunnittelutöistä + optio vuodelle 2024. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/62262/notice/88135/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2023-12-10.  
  **Happened** 2022-02-23, 75 days later: Iisalmen kaupunki, Tuntiveloituksella aikavälillä 1.5.2022 – 30.4.2024 tehtävät rakennusten ja katuvalaistuksen sähkötyöt + vuoden optio 30.4.2025 saakka. [hilma:OLD-94086](https://www.hankintailmoitukset.fi/fi/public/procurement/66067/notice/94086/overview)
- **Saw** 2022-03-25: Pohjois-Karjalan hankintatoimi, Liperin kirkonkylän keskustavision laadinta sekä Keskustien katusuunnitelmat. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/67963/notice/96984/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-03-24.  
  **Happened** 2023-11-13, 598 days later: Pohjois-Karjalan hankintatoimi, Liperin Keskustien peruskorjaus / KÄPY-hanke. [hilma:OLD-140044](https://www.hankintailmoitukset.fi/fi/public/procurement/94542/notice/139468/overview)
- **Saw** 2022-08-20: Väylävirasto, Vt 9 Lotteinen-Jännevirta, rakentamissuunnittelu. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/74214/notice/106718/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-08-19.  
  **Happened** 2023-11-05, 442 days later: Väylävirasto, Vt 9 Lotteinen-Jännevirta, KU. [v:hilma:FI:1569_20231105](https://www.hankintailmoitukset.fi/fi/public/procedure/1392/enotice/1569/) (in Viran's dataset)
- **Saw** 2022-11-18: Helsingin kaupunki, kaupunkiympäristön toimiala, ARK- ja RAK-suunnittelu, peruskorjaus, Helsinki, Heka Myllypuro Yläkiventie 2. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/78426/notice/113398/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-11-17.  
  **Happened** 2023-10-10, 326 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, asuntotuotanto, Kokonaisurakka, peruskorjaus, Helsinki, Heka Myllypuro Yläkiventie 2. [hilma:EF-905](https://www.hankintailmoitukset.fi/fi/public/procedure/666/enotice/705/)
- **Saw** 2023-04-19: Itä-Uudenmaan hyvinvointialue, Loviisan pelastusaseman rakennuttajakonsulttipalvelut. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/85071/notice/123854/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-04-18.  
  **Happened** 2023-10-13, 177 days later: Itä-Uudenmaan hyvinvointialue, Loviisan pelastusasema, SR-urakka. [ted:622756-2023](https://ted.europa.eu/en/notice/-/detail/622756-2023)

Signals with no tender (false alarms): 2021-01-11 Haapaveden-Siikalatvan seudun kuntayhtymä; 2022-03-27 Teknologian tutkimuskeskus VTT Oy; 2023-06-01 Kiuruveden kaupunki.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:827346-2026](https://ted.europa.eu/en/notice/-/detail/827346-2026) 2026-11-27; [ted:827505-2026](https://ted.europa.eu/en/notice/-/detail/827505-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-02 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fi-hilma-calls.jsonl (93504 tenders). Thresholds: lab/bench.py, top of file.
