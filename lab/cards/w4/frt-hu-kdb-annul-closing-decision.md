# PARTIAL: Hungary: the Arbitration Board annuls only the closing decision (control group)

**Idea.** Control group: when only the closing (award) decision is annulled, the buyer evaluates again inside the same procedure and no new call is needed.
**Rule.** Control: if the Arbitration Board annuls only the closing decision of a procedure ('eljarast lezaro dontes', 'osszegezes'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Hungarian Public Procurement Arbitration Board (Kozbeszerzesi Dontobizottsag), list of decisions with the decision file

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.93 (95% interval 0.44 to 1.98) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 56 in the file, 54 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 10 of 54 (95% interval 10% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 19%; n=54) |
| Baseline 2: matched organisations without the signal | 1.1% (124 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 0.93 (95% interval 0.44 to 1.98) |
| Lift over matched organisations | 9.55 (95% interval 1.39 to 65.66) |
| Lead time (signal to tender) | median 124.5 days; middle half 111.0 to 182.8; 80% at least 30 days ahead (n=10) |
| Real tenders in scope | 6021; caught 16 (0.3%); missed 6005 |
| Of those in Viran's dataset | 80 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 54 | 7.4% (4) | 0.1% (4 of 6021) | 0.67 |
| balanced | 240 | 54 | 19% (10) | 0.3% (16 of 6021) | 0.93 |
| wide | 365 | 54 | 24% (13) | 0.4% (23 of 6021) | 0.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 54 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 10% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.44 to 1.98) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.55 (95% interval 1.39 to 65.66) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 56 of 56 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 124.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-12: before 18% (7 of 38), after 19% (3 of 16)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 56. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-12: before 18% (7 of 38), after 19% (3 of 16). Holds.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 37 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-15: Büntetés-végrehajtás Országos Parancsnoksága, The Arbitration Board annuls only the closing (award) decision; the procedure continues | challenged notice 504705-2021: Élelmiszerek beszerzése Dél-Alföldi régió részére (D.38/2022). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/12590/reszletek/)  
  **Predicted** Control: if the Arbitration Board annuls only the closing decision of a procedure ('eljarast lezaro dontes', 'osszegezes'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision. Window closes 2022-11-10.  
  **Happened** 2022-07-01, 108 days later: Büntetés-végrehajtás Országos Parancsnoksága, Élelmiszerek beszerzése Dél-Alföldi régió_2. [ted:352640-2022](https://ted.europa.eu/en/notice/-/detail/352640-2022)
- **Saw** 2023-02-20: Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság, The Arbitration Board annuls only the closing (award) decision; the procedure continues | challenged notice 529624-2022: Síkosságmentesítés és hóeltakarítás bérelt gépei (D.534/2022). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13086/reszletek/)  
  **Predicted** Control: if the Arbitration Board annuls only the closing decision of a procedure ('eljarast lezaro dontes', 'osszegezes'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision. Window closes 2023-10-18.  
  **Happened** 2023-08-25, 186 days later: Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság, Síkosságmentesítés és hóeltakarítás bérelt gépei. [ted:515686-2023](https://ted.europa.eu/en/notice/-/detail/515686-2023)
- **Saw** 2023-08-10: UD CAMPUS Szolgáltató és Tanácsadó Nonprofit Korlátolt Felelősségű Társaság, The Arbitration Board annuls only the closing (award) decision; the procedure continues | challenged notice 229224-2023: UDC-07_ Élelmiszer alapanyag beszerzése (D.237/2023). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13323/reszletek/)  
  **Predicted** Control: if the Arbitration Board annuls only the closing decision of a procedure ('eljarast lezaro dontes', 'osszegezes'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision. Window closes 2024-04-06.  
  **Happened** 2023-12-11, 123 days later: UD CAMPUS Szolgáltató és Tanácsadó Nonprofit Korlátolt Felelősségű Társaság, UDC-09_ Élelmiszer alapanyag beszerzése. [ted:749735-2023](https://ted.europa.eu/en/notice/-/detail/749735-2023)
- **Saw** 2024-02-19: Budapesti Közlekedési Zártkörűen Működő Részvénytársaság, The Arbitration Board annuls only the closing (award) decision; the procedure continues | challenged notice 517733-2023: T-298/22. Hűtő-klíma és hőszivattyú karbantartás (D.584/2023). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13669/reszletek/)  
  **Predicted** Control: if the Arbitration Board annuls only the closing decision of a procedure ('eljarast lezaro dontes', 'osszegezes'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision. Window closes 2024-10-16.  
  **Happened** 2024-02-26, 7 days later: Budapesti Közlekedési Zártkörűen Működő Részvénytársaság, DBR Létesítményüzemeltetés – karb-ok, javítások. [ted:116471-2024](https://ted.europa.eu/en/notice/-/detail/116471-2024)
- **Saw** 2024-05-02: Szociális és Gyermekvédelmi Főigazgatóság, The Arbitration Board annuls only the closing (award) decision; the procedure continues | challenged notice 638234-2023: Élelmiszer alapanyag beszerzése - Nógrád Vármegye (D.179/2024). [source](https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13860/reszletek/)  
  **Predicted** Control: if the Arbitration Board annuls only the closing decision of a procedure ('eljarast lezaro dontes', 'osszegezes'), test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the decision. Window closes 2024-12-28.  
  **Happened** 2024-10-28, 179 days later: Szociális és Gyermekvédelmi Főigazgatóság, Nógrád Vm. Intézmények – 4 részes, élelmiszer. [ted:653196-2024](https://ted.europa.eu/en/notice/-/detail/653196-2024)

Signals with no tender (false alarms): 2021-10-27 Semmelweis Egyetem (D.428/2021); 2022-10-24 Budapest Gyógyfürdői és Hévizei Zrt. (D.333/2022); 2023-12-07 Országos Kórházi Főigazgatóság (D.377/2023).
Tenders with no signal (misses): [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27; [ted:825276-2026](https://ted.europa.eu/en/notice/-/detail/825276-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
