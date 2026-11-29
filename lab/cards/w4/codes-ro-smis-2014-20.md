# PARTIAL: Romania: 2014-20 lists of contracted projects on data.gov.ro (SMIS code)

**Idea.** The ministry uploads quarterly Excel lists of contracted 2014-20 projects to the open-data portal; a project that is new in a list later tenders and quotes its SMIS code.
**Rule.** If a project first appears with its SMIS code in a quarterly list of contracted projects (POIM, POC or POR 2014-20) on data.gov.ro, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministry of Investments and European Projects, "Lista proiectelor contractate" POIM, POC and POR 2014-20, quarterly xlsx on data.gov.ro

**Verdict: PARTIAL.** fails: hit rate (1.9%, 95% interval 1.5% to 2.4% (lower end must reach 10%)); fails: the code is not in tenders before the signal (53 of 177 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (22% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-05-26: before 2.5% (67 of 2683), after 0.3% (3 of 968))

| | |
|---|---|
| Signals | 4727 in the file, 3651 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.9%: 70 of 3651 (95% interval 1.5% to 2.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 85% (601 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 0.94 (95% interval 0.89 to 0.99) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 66 of 242 codes ever seen in a notice |
| Lead time (signal to tender) | median 70.0 days; middle half 30.8 to 116.8; 76% at least 30 days ahead (n=70) |
| Real tenders in scope | 22571; caught 275 (1.2%); missed 22296 |
| Of those in Viran's dataset | 168 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3651 | 1.9% (70) | 0.6% (145 of 22571) | 1.10 |
| balanced | 730 | 3651 | 1.9% (70) | 1.2% (275 of 22571) | n/a |
| wide | 1095 | 2683 | 2.5% (67) | 1.2% (281 of 22571) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3651 scoreable signals (need 30)
- FAIL **hit rate**: 1.9%, 95% interval 1.5% to 2.4% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 53 of 177 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 22% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-26: before 2.5% (67 of 2683), after 0.3% (3 of 968)

## Leakage
- Signals with any linked tender: 177. Tender on or before the signal (and none after): 38. Same procedure as the signal: 0. Share not ahead: 22%.
- Hits inside 7 days: 6 (8.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 242; already in a notice on or before the signal date: 66; only ever in awards, direct awards or prior notices (no call): 65.

## Out of time
- cut 2023-05-26: before 2.5% (67 of 2683), after 0.3% (3 of 968). Does not hold.

## Organisations
- 3887 organisations in the signals, 956 found as buyers in the corpus (533 exact name, 276 by name inside name, 147 by key words, 0 by national id); 2931 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-12: MINISTERUL SANATATII, Modernizarea, reabilitarea și extinderea infrastructurii de gaze medicale, a rețelelor de energie electrică și a sistemelor pentru securitatea la incendiu în ca (SMIS 155431). [source](https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/dd072f32-18a7-4f54-a8be-acc00dd8a314/download/poim-lista-proiectelor-contractate-la-30-septembrie-2022.xlsx)  
  **Predicted** If a project first appears with its SMIS code in a quarterly list of contracted projects (POIM, POC or POR 2014-20) on data.gov.ro, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 730 days. Window closes 2025-02-11.  
  **Happened** 2023-04-21, 68 days later: Institutul de Fonoaudiologie si Chirurgie Functionala - O.R.L. Prof. Dr. D. Hociota, Execuție lucrări pentru modernizarea, reabilitarea si extinderea instalațiilor la Institutul de Fonoaudiologie si Chirurgie Functionala ORL, Prof. Dr. Dorin Hociota”, în cadrul Proiectului POIM, SMIS: 155431. [seap:SCN1123743](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100183489)
- **Saw** 2023-02-12: SCOALA GIMNAZIALA "GRIGORIE GHICA VOIEVOD", Consolidarea capacității Scolii Gimnaziale „Grigorie Ghica Voievod” - București, de a reacționa la criza de sănătate publică cauzată de răspândirea virusului SA (SMIS 148226). [source](https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/1ccaba64-da76-43e5-bfc5-42f9f2437ae5/download/poim-lista-proiectelor-contractate-la-30-iunie-2022.xlsx)  
  **Predicted** If a project first appears with its SMIS code in a quarterly list of contracted projects (POIM, POC or POR 2014-20) on data.gov.ro, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 730 days. Window closes 2025-02-11.  
  **Happened** 2023-03-14, 30 days later: SCOALA GIMNAZIALA "GRIGORIE GHICA VOIEVOD", Furnizare - echipamente de protectie medicala si dezinfectanti Loturile 2 si 4. [ted:153177-2023](https://ted.europa.eu/en/notice/-/detail/153177-2023)
- **Saw** 2023-02-12: LICEUL TEORETIC "DAVID VONIGA" GIROC, Consolidarea capacității unităţii de învăţământ LICEUL TEORETIC ”DAVID VONIGA” GIROC în vederea gestionării crizei COVID - 19 (SMIS 149080). [source](https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/1ccaba64-da76-43e5-bfc5-42f9f2437ae5/download/poim-lista-proiectelor-contractate-la-30-iunie-2022.xlsx)  
  **Predicted** If a project first appears with its SMIS code in a quarterly list of contracted projects (POIM, POC or POR 2014-20) on data.gov.ro, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 730 days. Window closes 2025-02-11.  
  **Happened** 2023-02-22, 10 days later: Liceul Teoretic "David Voniga" Giroc, Furnizare ,,Kit de filtrarea aerului de bacterii si viruși” în cadrul Proiectului: “Consolidarea capacității unității de învățământ LICEUL TEORETIC ”DAVID VONIGA” GIROC în vederea gestionării crizei COVID - 19”Cod SMIS 2014+ 149080. [seap:SCN1120869](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100180316)
- **Saw** 2023-02-13: ASOCIAŢIA "KO - FA", Rețea distribuita de cercetare-inovare industrială în parteneriat pentru dezvoltarea durabilă a sectorului forestier în clusterul Pro Wood - Bio Wood Net (SMIS 153031). [source](https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/a2575591-487c-415b-b3d9-862c636654e5/download/poc-lista-proiectelor-contractate-la-31-decembrie-2022.xlsx)  
  **Predicted** If a project first appears with its SMIS code in a quarterly list of contracted projects (POIM, POC or POR 2014-20) on data.gov.ro, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 730 days. Window closes 2025-02-12.  
  **Happened** 2023-08-25, 193 days later: ASOCIATIA KO-FA, ACHIZITIE UTILAJE FORESTIERE PENTRU RARITURI IN CADRUL PROIECTULUI  „Rețea distribuita de cercetare-inovare industrială în parteneriat pentru dezvoltarea durabilă a sectorului forestier în clusterul  PRO WOOD - BIO WOOD NET”. [ted:514804-2023](https://ted.europa.eu/en/notice/-/detail/514804-2023)
- **Saw** 2023-05-26: AGENŢIA NAŢIONALĂ PENTRU ARII NATURALE PROTEJATE, Implementarea de masuri active pentru conservarea biodiversitatii in baza Planului de management al sitului Natura 2000 ROSPA0037 Dumbravita- Rotbav-Magura Codl (SMIS 155021). [source](https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/21a91202-1188-4d1c-a03e-25e40a0b7561/download/programul-operational-infrastructura-mare.xlsx)  
  **Predicted** If a project first appears with its SMIS code in a quarterly list of contracted projects (POIM, POC or POR 2014-20) on data.gov.ro, expect a tender quoting "cod SMIS" plus that number on TED or the national portal SEAP within 730 days. Window closes 2025-05-25.  
  **Happened** 2023-09-13, 110 days later: INSTITUTUL NATIONAL DE CERCETARE-DEZVOLTARE PENTRU PROTECTIA MEDIULUI BUCURESTI, Servicii de informare si promovare in cadrul Proiectului cu titlul: Implementarea de măsuri active pentru conservarea biodiversității în baza Planului de management al sitului Natura 2000 ROSPA0037 Dumbrăvița- Rotbav-Măgura Codlei (Cod SMIS 2014+ 155021). [seap:SCN1131271](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100191982)

Signals with no tender (false alarms): 2023-02-12 COMPANIA NAŢIONALĂ ADMINISTRAŢIA CANALELOR NAVIGABILE SA (SMIS 146216); 2023-02-13 BITUMAX SRL (SMIS 255262); 2023-05-26 NEGREŞ GRUP SRL (SMIS 159852).
Tenders with no signal (misses): [ted:824629-2026](https://ted.europa.eu/en/notice/-/detail/824629-2026) 2026-11-27; [ted:824784-2026](https://ted.europa.eu/en/notice/-/detail/824784-2026) 2026-11-27; [ted:824861-2026](https://ted.europa.eu/en/notice/-/detail/824861-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, East part 6 and the SEAP section", "n_signals": 3651, "hit_rate": 0.011, "median_lead_days": 317, "baseline": null, "verdict": "PROVEN but weak", "text": "TED 40 of 3,651; POIM with SEAP 54 of 1,097; POC 14 of 2,541"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4ca-ro-smis.jsonl (9665 tenders). Thresholds: lab/bench.py, top of file.
