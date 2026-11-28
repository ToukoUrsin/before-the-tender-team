# PARTIAL: Finland: Market Court annuls a procurement award

**Idea.** When the Finnish Market Court annuls an award, the buyer has to run the purchase again, so a new call for the same object follows.
**Rule.** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court decision archive (markkinaoikeus.fi), procurement rulings

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.21 (95% interval 0.86 to 1.70) over a baseline of 47%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.55 (95% interval 1.05 to 2.30) over a baseline of 36%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 78 in the file, 62 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 35 of 62 (95% interval 44% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 56%; n=62) |
| Baseline 2: matched organisations without the signal | 36% (137 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.21 (95% interval 0.86 to 1.70) |
| Lift over matched organisations | 1.55 (95% interval 1.05 to 2.30) |
| Lead time (signal to tender) | median 62.0 days; middle half 18.5 to 88.5; 66% at least 30 days ahead (n=35) |
| Real tenders in scope | 5418; caught 416 (7.7%); missed 5002 |
| Of those in Viran's dataset | 432 in scope, 40 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 67 | 49% (33) | 3.9% (211 of 5418) | 1.41 |
| balanced | 240 | 62 | 56% (35) | 7.7% (416 of 5418) | 1.21 |
| wide | 365 | 43 | 56% (24) | 11% (593 of 5418) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 62 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 44% to 68% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.21 (95% interval 0.86 to 1.70) over a baseline of 47%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.55 (95% interval 1.05 to 2.30) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-11-27: before 53% (23 of 43), after 63% (12 of 19)

## Leakage
- Signals with any linked tender: 48. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-11-27: before 53% (23 of 43), after 63% (12 of 19). Holds.

## Organisations
- 55 organisations in the signals, 55 found as buyers in the corpus (52 exact name, 3 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-18: Keski-Suomen hyvinvointialue, Annulled: palveluasumisen asiakkaiden tekstiilien pesulapalvelujen hankinnasta | keywords: julkinen hankinta – hankinnan kohteen määritteleminen (MAO:154/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao154-2025/)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2025-11-13.  
  **Happened** 2025-05-19, 62 days later: Keski-Suomen hyvinvointialue, Asukastekstiilien pesulapalvelut. [ted:321187-2025](https://ted.europa.eu/en/notice/-/detail/321187-2025)
- **Saw** 2025-04-14: Satakunnan hyvinvointialue, Annulled: rekrytointijärjestelmän palveluhankinnasta | keywords: julkinen hankinta – tarjousten vertailu – vertailuperusteiden soveltaminen (MAO:200/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao200-2025/)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2025-12-10.  
  **Happened** 2025-04-29, 15 days later: Satakunnan hyvinvointialue, Sijaisrekrytointijärjestelmä. [ted:275319-2025](https://ted.europa.eu/en/notice/-/detail/275319-2025)
- **Saw** 2025-09-29: Turun kaupunki, Annulled: kalusteiden tavarahankinnasta | keywords: julkinen hankinta – soveltuvuusvaatimusten hyväksyttävyys – tarjoajan soveltuvuus – tarjoajan taludellinen ja rahoituksellinen tilanne (MAO:508/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao508-2025/)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2026-05-27.  
  **Happened** 2025-12-24, 86 days later: Turun kaupunki, Linjojen 201, 206, 301, 302, 303, 401, 402, L1, L2, L3, L4, L5, L6, L7, N2 (arkipäivinä), N4, N5, N14 (arkipäivinä), R1, R2, V1, V2, V3, V4 ja V5 liikennöinti. [ted:863050-2025](https://ted.europa.eu/en/notice/-/detail/863050-2025)
- **Saw** 2025-11-27: Kanta-Hämeen hyvinvointialue, Annulled: liitteen E mukaisesta ateria-, ruoka- ja laitoshuoltopalveluiden hankinnasta | keywords: julkinen hankinta – hakinta-asiakirjojen muuttaminen kesken hankintamenettelyn – määräaika tarjousten jättämiselle – tarjouspyynnön epäselvyys – poikkeuksellisen alhainen tarjoushinta (MAO:677/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao677-2025/)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2026-07-25.  
  **Happened** 2025-12-01, 4 days later: Sansia Oy, Ensihoidon suojavaatteet. [ted:795345-2025](https://ted.europa.eu/en/notice/-/detail/795345-2025)
- **Saw** 2026-02-04: HSY Helsingin seudun ympäristöpalvelut -kuntayhtymä, Annulled: vetoa kestävien toleranssiliittimien kokoluokissa DN 50–DN 1000 tavarahankinnasta | keywords: julkinen hankinta – erityisalojen hankinta – hankinnasta ilmoittaminen – CPV-koodi (MAO:37/2026). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao37-2026/)  
  **Predicted** If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2026-10-02.  
  **Happened** 2026-05-29, 114 days later: HSY Helsingin seudun ympäristöpalvelut -kuntayhtymä, Toleranssiliittimet DN 50 - DN 1000 2026 - 2028, TP 24/26. [ted:370149-2026](https://ted.europa.eu/en/notice/-/detail/370149-2026)

Signals with no tender (false alarms): 2025-01-02 Itä-Uudenmaan hyvinvointialue (MAO:1/2025); 2025-05-22 Lapin hyvinvointialue (MAO:272/2025); 2025-10-29 Pelkosenniemen kunta (MAO:591/2025).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825248-2026](https://ted.europa.eu/en/notice/-/detail/825248-2026) 2026-11-27; [ted:825617-2026](https://ted.europa.eu/en/notice/-/detail/825617-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row market-court; market-court.md; WRITEUP.md section 3", "n_signals": 70, "hit_rate": 0.17, "median_lead_days": 102, "baseline": null, "verdict": "PARTIAL", "text": "12/70 annulments (17%) followed by a same-buyer same-object new call on TED, median 102 days (range 12-217); defect in the call 7/24 (29%), elsewhere 5/46 (11%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
