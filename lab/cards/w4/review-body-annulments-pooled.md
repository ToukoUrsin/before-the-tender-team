# PARTIAL: Finland and Denmark pooled: the procurement review body annuls an award

**Idea.** When the national review body (Finnish Market Court, Danish Complaints Board) annuls an award, the buyer has to run the purchase again.
**Rule.** If the national procurement review body (Finland: Market Court; Denmark: Complaints Board) annuls a buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Market Court rulings (markkinaoikeus.fi and Finlex) and Danish Klagenævnet for Udbud rulings (klfu.naevneneshus.dk)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.36 (95% interval 1.18 to 1.57) over a baseline of 50%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 299 in the file, 277 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 189 of 277 (95% interval 63% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 50% (organisation level; after the signal: 68%; n=277) |
| Baseline 2: matched organisations without the signal | 29% (418 control organisations) |
| Same organisations, same length of time just before the signal | 57% |
| Lift over random days | 1.36 (95% interval 1.18 to 1.57) |
| Lift over matched organisations | 2.35 (95% interval 1.92 to 2.87) |
| Lead time (signal to tender) | median 58.0 days; middle half 15.0 to 102.0; 67% at least 30 days ahead (n=189) |
| Real tenders in scope | 23782; caught 1754 (7.4%); missed 22028 |
| Of those in Viran's dataset | 892 in scope, 58 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 283 | 53% (151) | 3.7% (882 of 23782) | 1.33 |
| balanced | 240 | 277 | 68% (189) | 7.4% (1754 of 23782) | 1.36 |
| wide | 365 | 257 | 71% (182) | 10% (2480 of 23782) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 277 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 63% to 73% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 1.18 to 1.57) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.35 (95% interval 1.92 to 2.87) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-27: before 74% (144 of 194), after 54% (45 of 83)

## Leakage
- Signals with any linked tender: 212. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 74% (144 of 194), after 54% (45 of 83). Holds.

## Organisations
- 195 organisations in the signals, 191 found as buyers in the corpus (155 exact name, 22 by name inside name, 2 by key words, 12 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-20: Keski-Suomen sairaanhoitopiirin kuntayhtymä, Annulled: Sairaala Novan roska- ja jäteastioiden tavarahankinnasta | keywords: Keski-Suomen sairaanhoitopiirin kuntayhtymä – Sairaala Novan roska- ja jäteastiat – julkinen hankinta – epäselvä tarjouspyyntö – tarjouksen tarjouspyynnön mukaisuus (MAO:119/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/119)  
  **Predicted** If the national procurement review body (Finland: Market Court; Denmark: Complaints Board) annuls a buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2021-12-16.  
  **Happened** 2021-10-20, 183 days later: Keski-Suomen sairaanhoitopiirin kuntayhtymä, Keski-Suomen sairaanhoitopiirin jätehuoltopalvelut. [ted:533337-2021](https://ted.europa.eu/en/notice/-/detail/533337-2021)
- **Saw** 2021-08-25: Kansaneläkelaitos, Annulled: Hankinta-asiat Kansaneläkelaitos (jäljempänä myös hankintayksikkö) on ilmoittanut 30.7.2020 julkaistulla käyttöoikeussopimusta koskevalla hankintailmoituksella ja 24.8.2020 julkaistulla korjausilmoitu | keywords: Kansaneläkelaitos – taksimatkat ja palvelut – julkinen hankinta – hankinnasta (MAO:201/2021). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/201)  
  **Predicted** If the national procurement review body (Finland: Market Court; Denmark: Complaints Board) annuls a buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-04-22.  
  **Happened** 2021-10-22, 58 days later: Kansaneläkelaitos, Ihon sairauksia sairastavien aikuisten sopeutumisvalmennuskurssi. [ted:539563-2021](https://ted.europa.eu/en/notice/-/detail/539563-2021)
- **Saw** 2022-02-25: Joensuun kaupungin alainen Pohjois-Karjalan hankintatoimi, Annulled: Lieksan kaupungin koulu- ja kimppakyytikuljetuksia koskevasta yhteishankinnasta | keywords: julkinen hankinta – tarjoajan sulkeminen tarjouskilpailusta – harkinnanvarainen poissulkemisperuste – tarjoajan soveltuvuus (MAO:H55/2022). [source](https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2022/H55)  
  **Predicted** If the national procurement review body (Finland: Market Court; Denmark: Complaints Board) annuls a buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2022-10-23.  
  **Happened** 2022-03-02, 5 days later: Pohjois-Karjalan hankintatoimi, Toiminnallisen työkyvyn arviointipalvelut, Joensuun kaupunki. [ted:112498-2022](https://ted.europa.eu/en/notice/-/detail/112498-2022)
- **Saw** 2025-04-14: Satakunnan hyvinvointialue, Annulled: rekrytointijärjestelmän palveluhankinnasta | keywords: julkinen hankinta – tarjousten vertailu – vertailuperusteiden soveltaminen (MAO:200/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao200-2025/)  
  **Predicted** If the national procurement review body (Finland: Market Court; Denmark: Complaints Board) annuls a buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2025-12-10.  
  **Happened** 2025-04-29, 15 days later: Satakunnan hyvinvointialue, Sijaisrekrytointijärjestelmä. [ted:275319-2025](https://ted.europa.eu/en/notice/-/detail/275319-2025)
- **Saw** 2025-11-13: Valtion tieto- ja viestintätekniikkakeskus Valtori, Annulled: Hankinta-asiat Valtion tieto- ja viestintätekniikkakeskus Valtori (jäljempänä Valtori) on Hansel Oy:n perustaman dynaamisen hankintajärjestelmän sisäisessä kilpailutuksessa pyytänyt 23.4.2025 päivätyl | keywords: julkinen hankinta – kokonaistaloudellinen edullisuus – hintavertailu – tarjou (MAO:628/2025). [source](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao628-2025/)  
  **Predicted** If the national procurement review body (Finland: Market Court; Denmark: Complaints Board) annuls a buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days. Window closes 2026-07-11.  
  **Happened** 2026-02-23, 102 days later: Valtion tieto- ja viestintätekniikkakeskus Valtori, Viestintäpalvelu Perusviesti 2025. [ted:125145-2026](https://ted.europa.eu/en/notice/-/detail/125145-2026)

Signals with no tender (false alarms): 2021-01-12 Hyrynsalmen kunta (MAO:13/2021); 2022-12-16 Helsingin ja Uudenmaan Sairaanhoitopiirin kuntayhtymä (MAO:H411/2022); 2024-12-20 Frederiksberg Kommune (KLFU 24/06147).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
