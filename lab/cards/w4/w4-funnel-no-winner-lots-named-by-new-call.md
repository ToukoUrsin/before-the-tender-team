# PARTIAL: Tender with some lots left without a winner, then a new call that formally names it

**Idea.** Some lots of a tender find no winner; the buyer tenders those lots again and the new call names the first procedure.
**Rule.** If a TED result notice leaves at least one lot without a winner (but not all), expect a new call on TED from a different procedure that formally names the first procedure within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (0.4%, 95% interval 0.4% to 0.5% (lower end must reach 10%)); fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 41855 in the file, 24059 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.4%: 103 of 24059 (95% interval 0.4% to 0.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 96%; n=22007) |
| Baseline 2: matched organisations without the signal | 74% (9662 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.05 (95% interval 1.05 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.30 (95% interval 1.29 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 165 codes ever seen in a notice |
| Lead time (signal to tender) | median 28.0 days; middle half 11.0 to 104.5; 48% at least 30 days ahead (n=103) |
| Real tenders in scope | 579040; caught 195 (0.0%); missed 578845 |
| Of those in Viran's dataset | 6656 in scope, 2 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 37618 | 0.3% (120) | 0.0% (143 of 579040) | 1.08 |
| balanced | 365 | 24059 | 0.4% (103) | 0.0% (195 of 579040) | 1.05 |
| wide | 540 | 15965 | 0.5% (81) | 0.0% (199 of 579040) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24059 scoreable signals (need 30)
- FAIL **hit rate**: 0.4%, 95% interval 0.4% to 0.5% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 165 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.05 to 1.06) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-26: before 0.5% (81 of 16867), after 0.3% (22 of 7192)

## Leakage
- Signals with any linked tender: 165. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 17 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 41855.
- Codes seen in any notice: 165; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-26: before 0.5% (81 of 16867), after 0.3% (22 of 7192). Holds.

## Organisations
- 13592 organisations in the signals, 13592 found as buyers in the corpus (3525 exact name, 0 by name inside name, 0 by key words, 10067 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-09: RATP, Travaux d'impression spécialisés dans l'édition et prestations associées pour le compte de la RATP (539232-2024). [source](https://ted.europa.eu/en/notice/-/detail/539232-2024)  
  **Predicted** If a TED result notice leaves at least one lot without a winner (but not all), expect a new call on TED from a different procedure that formally names the first procedure within 365 days. Window closes 2025-09-09.  
  **Happened** 2024-09-20, 11 days later: RATP, Prestations de fabrication de plans muraux pour le compte de la RATP. [ted:566879-2024](https://ted.europa.eu/en/notice/-/detail/566879-2024)
- **Saw** 2024-12-18: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Łagów, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Łagów w roku 2025 (775959-2024). [source](https://ted.europa.eu/en/notice/-/detail/775959-2024)  
  **Predicted** If a TED result notice leaves at least one lot without a winner (but not all), expect a new call on TED from a different procedure that formally names the first procedure within 365 days. Window closes 2025-12-18.  
  **Happened** 2025-01-15, 28 days later: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Łagów, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Łagów w roku 2025 Gospodarka leśna na terenie leśnictw Nieskurzów i Jeleniów. [ted:28367-2025](https://ted.europa.eu/en/notice/-/detail/28367-2025)
- **Saw** 2025-02-04: Métropole Aix Marseille Provence, Le présent accord-cadre a pour objet des travaux d'hydraulique et d'électromécanique pour la restructuration et l'amélioration des ouvrages d'assainissement et  (74873-2025). [source](https://ted.europa.eu/en/notice/-/detail/74873-2025)  
  **Predicted** If a TED result notice leaves at least one lot without a winner (but not all), expect a new call on TED from a different procedure that formally names the first procedure within 365 days. Window closes 2026-02-04.  
  **Happened** 2025-05-14, 99 days later: Métropole Aix-Marseille-Provence, Travaux d hydraulique et d électromécanique pour la restructuration et l amélioration des ouvrages d'assainissement et d'eau potable de la Métropole Aix-Marseille Provence - Zone d exploitation Nord. [ted:310039-2025](https://ted.europa.eu/en/notice/-/detail/310039-2025)
- **Saw** 2025-03-10: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Dostawa sprzętu do zabiegów ortopedycznych dla SPWSZ w Szczecinie- 28 zadań (154329-2025). [source](https://ted.europa.eu/en/notice/-/detail/154329-2025)  
  **Predicted** If a TED result notice leaves at least one lot without a winner (but not all), expect a new call on TED from a different procedure that formally names the first procedure within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-09-17, 191 days later: Agencia Madrileña de Atención Social, “SERVICIO DE TRANSPORTE ADAPTADO DE USUARIOS DEL CENTRO PARA PERSONAS CON DISCAPACIDAD INTELECTUAL JUAN RAMON JIMENEZ ADSCRITO A LA AGENCIA MADRILEÑA DE ATENCIÓN SOCIAL DE LA COMUNIDAD DE MADRID 3 LOTES. [ted:607401-2025](https://ted.europa.eu/en/notice/-/detail/607401-2025)
- **Saw** 2025-10-09: Fællesindkøb Midt, Inventar til Nyt Fælles Hus (661255-2025). [source](https://ted.europa.eu/en/notice/-/detail/661255-2025)  
  **Predicted** If a TED result notice leaves at least one lot without a winner (but not all), expect a new call on TED from a different procedure that formally names the first procedure within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-10-13, 4 days later: Fællesindkøb Midt, GENUDBUD - Inventar til Nyt Fælles Hus. [ted:670612-2025](https://ted.europa.eu/en/notice/-/detail/670612-2025)

Signals with no tender (false alarms): 2024-09-17 Spitalul de Boli Infectioase si Tropicale "Dr. Victor Babes" (557582-2024); 2024-07-22 Szpital Specjalistyczny im. Ludwika Rydygiera w Krakowie Sp. z o.o. (438442-2024); 2025-10-08 Wojewódzki Szpital Zespolony im. dr. Romana Ostrzyckiego w Koninie (660075-2025).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-formal-refs.jsonl (45959 tenders). Thresholds: lab/bench.py, top of file.
