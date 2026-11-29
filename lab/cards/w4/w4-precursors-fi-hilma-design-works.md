# PROVEN: Finland (Hilma, EU and national notices): a design or study contract names a project, then the works tender

**Idea.** When a Finnish buyer publishes a design, engineering-study or design-contest notice on Hilma whose title names a project for the first time, the works tender carrying that project name follows; national (below EU threshold) notices are included at both ends.
**Rule.** If a Finnish buyer's design or study notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi), contract notices incl. national ones, design and engineering services (CPV 71) and design contests

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1643 in the file, 846 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 164 of 846 (95% interval 17% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.0% (organisation level; after the signal: 19%; n=846) |
| Baseline 2: matched organisations without the signal | 0.1% (264 control organisations) |
| Same organisations, same length of time just before the signal | 0.7% |
| Lift over random days | 6.38 (95% interval 4.26 to 9.55) |
| Lift over matched organisations | 182.78 (95% interval 23.08 to 1447.72) |
| Lead time (signal to tender) | median 341.5 days; middle half 211.8 to 442.5; 97% at least 30 days ahead (n=164) |
| Real tenders in scope | 19520; caught 482 (2.5%); missed 19038 |
| Of those in Viran's dataset | 244 in scope, 7 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 organisations; 0.67 = two words used by at most 50; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 728 | 19% (136) | 1.9% (377 of 19520) | 6.14 |
| balanced | 0.67 | 846 | 19% (164) | 2.5% (482 of 19520) | 6.38 |
| wide | 0.34 | 1170 | 21% (251) | 4.4% (851 of 19520) | 7.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 846 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 17% to 22% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.38 (95% interval 4.26 to 9.55) over a baseline of 3.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 182.78 (95% interval 23.08 to 1447.72) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 341.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-16: before 21% (123 of 593), after 16% (41 of 253)

## Leakage
- Signals with any linked tender: 331. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-16: before 21% (123 of 593), after 16% (41 of 253). Holds.

## Organisations
- 453 organisations in the signals, 453 found as buyers in the corpus (453 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-20: Väylävirasto, Vt 9 Lotteinen-Jännevirta, rakentamissuunnittelu. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/74214/notice/106718/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-08-19.  
  **Happened** 2023-11-05, 442 days later: Väylävirasto, Vt 9 Lotteinen-Jännevirta, KU. [hilma:EF-1569](https://www.hankintailmoitukset.fi/fi/public/procedure/1392/enotice/1569/)
- **Saw** 2022-10-12: Helsingin kaupunki, kaupunkiympäristön toimiala, ARK- ja RAK-suunnittelu, peruskorjaus, Helsinki, Heka Tapulikaupunki Palovartijantie 6. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/76410/notice/110215/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-10-11.  
  **Happened** 2023-09-17, 340 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Kokonaisurakka peruskorjaus, Helsinki, Heka Tapulikaupunki Palokellonkuja 5, Heka Tapulikaupunki Palovartijantie 6. [hilma:OLD-137464](https://www.hankintailmoitukset.fi/fi/public/procurement/92885/notice/136696/overview)
- **Saw** 2023-12-18: Karstulan kunta, Karstulan Koivurannan teollisuusalueen infran rakentamishanke, suunnittelukilpailutus. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/95326/notice/140400/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-12-17.  
  **Happened** 2024-07-10, 205 days later: Karstulan kunta, Koivurannan teollisuusalueen infran rakentamishanke, linjapumppaamo ASENNETTUNA. [hilma:OLD-147931](https://www.hankintailmoitukset.fi/fi/public/procurement/101339/notice/147931/overview)
- **Saw** 2024-03-20: Viitasaaren kaupunki, Wiilo logistiikkakeskuksen rakennesuunnittelu. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/98123/notice/143913/overview)  
  **Predicted** If a Finnish buyer's design or study notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-03-20.  
  **Happened** 2024-07-12, 114 days later: Viitasaaren kaupunki, Wiilo logistiikkakeskuksen vaiheen 1 maarakennusurakka. [hilma:OLD-147969](https://www.hankintailmoitukset.fi/fi/public/procurement/101369/notice/147969/overview)
- **Saw** 2024-05-31: Vantaan kaupunki, Muuran yhtenäiskoulu, liikuntahalli ja päiväkoti, pää- ja arkkitehtisuunnittelun hankinta. [source](https://www.hankintailmoitukset.fi/fi/public/procedure/7878/enotice/10461/)  
  **Predicted** If a Finnish buyer's design or study notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-05-31.  
  **Happened** 2025-12-21, 569 days later: Vantaan kaupunki, Ojahaan yhtenäiskoulu, esiopetustilat ja liikuntahalli. [hilma:EF-37011](https://www.hankintailmoitukset.fi/fi/public/procedure/24822/enotice/37011/)

Signals with no tender (false alarms): 2021-01-11 Haapaveden-Siikalatvan seudun kuntayhtymä; 2022-03-14 Raahen kaupunki; 2023-05-14 Varsinais-Suomen elinkeino-, liikenne- ja ympäristökeskus.
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:827346-2026](https://ted.europa.eu/en/notice/-/detail/827346-2026) 2026-11-27; [ted:827505-2026](https://ted.europa.eu/en/notice/-/detail/827505-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-02 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fi-hilma-calls.jsonl (93504 tenders). Thresholds: lab/bench.py, top of file.
