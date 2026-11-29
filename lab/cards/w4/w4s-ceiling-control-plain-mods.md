# DEAD: Control for the ceiling signal: modification notices of the same buyers that do not mention the ceiling

**Idea.** Control group, not a signal: any other modification notice of the buyers that issued a ceiling notice. Shows what the same join gives without the ceiling sentence.
**Rule.** CONTROL: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV group naming the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.70, interval 0.62 to 0.80, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1500 in the file, 1266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 302 of 1266 (95% interval 22% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 24%; n=1266) |
| Baseline 2: matched organisations without the signal | 5.9% (651 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.70 (95% interval 0.62 to 0.80) |
| Lift over matched organisations | 4.01 (95% interval 3.15 to 5.09) |
| Lead time (signal to tender) | median 81.5 days; middle half 26.0 to 188.0; 72% at least 30 days ahead (n=302) |
| Real tenders in scope | 42985; caught 1495 (3.5%); missed 41490 |
| Of those in Viran's dataset | 271 in scope, 6 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1370 | 17% (237) | 2.0% (856 of 42985) | 0.81 |
| balanced | 365 | 1266 | 24% (302) | 3.5% (1495 of 42985) | 0.70 |
| wide | 540 | 1143 | 27% (306) | 4.8% (2055 of 42985) | 0.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1266 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 22% to 26% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.70 (95% interval 0.62 to 0.80) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.01 (95% interval 3.15 to 5.09) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 81.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-20: before 23% (205 of 886), after 26% (97 of 380)

## Leakage
- Signals with any linked tender: 413. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 24 (7.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1500.

## Out of time
- cut 2024-08-20: before 23% (205 of 886), after 26% (97 of 380). Does not hold.

## Organisations
- 250 organisations in the signals, 250 found as buyers in the corpus (126 exact name, 0 by name inside name, 0 by key words, 124 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-20: DB Netz AG (Bukr 16), modification notice without ceiling phrase: KA-BA Pfa 1.2 Rohbauarbeiten Tunnel Rastatt. [source](https://ted.europa.eu/en/notice/-/detail/38691-2023)  
  **Predicted** CONTROL: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV group naming the same object within 365 days. Window closes 2024-01-20.  
  **Happened** 2023-10-30, 283 days later: DB Netz AG (Bukr 16), 2. S-Bahn-Stammstrecke München - VE 733 Rohbauarbeiten Tunnel Ost zwischen Marienhof und Ostbahnhof inkl. HP Ostbahnhof (tief). [ted:660459-2023](https://ted.europa.eu/en/notice/-/detail/660459-2023)
- **Saw** 2023-11-13: Водоснабдяване и канализация ЕООД, modification notice without ceiling phrase: Инженеринг(проектиране, авторски надзор и строителство) - външни довеждащи водопроводи-3 обособени позиции. [source](https://ted.europa.eu/en/notice/-/detail/686029-2023)  
  **Predicted** CONTROL: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV group naming the same object within 365 days. Window closes 2024-11-12.  
  **Happened** 2024-05-16, 185 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕООД, „Инженеринг (проектиране, авторски надзор и строителство) за обект: „Реконструкция на пречиствателна станция за отпадъчни води (ПСОВ) Павел баня, агломерация Павел баня с довеждаща инфраструктура, съгласно договорните условия на ФИДИК – жълта книга“. [ted:290818-2024](https://ted.europa.eu/en/notice/-/detail/290818-2024)
- **Saw** 2024-06-06: ADIF ALTA VELOCIDAD, modification notice without ceiling phrase: OBRAS DE EJECUCIÓN DEL PROYECTO DE CONSTRUCCION DE MONTAJE DE VÍA DE LA LINEA DE ALTA VELOCIDAD MADRID-EXTREMADURA. BY-PASS DE MERIDA.. [source](https://ted.europa.eu/en/notice/-/detail/334901-2024)  
  **Predicted** CONTROL: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV group naming the same object within 365 days. Window closes 2025-06-06.  
  **Happened** 2024-06-14, 8 days later: Adif-Alta Velocidad, Ejecución de las obras correspondientes al proyecto de renovación de traviesas (fase 3) en la línea de alta velocidad Madrid-Sevilla.. [ted:351803-2024](https://ted.europa.eu/en/notice/-/detail/351803-2024)
- **Saw** 2025-05-07: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., modification notice without ceiling phrase: ,,Lucrari de intretinere periodica –  Straturi bituminoase foarte subtiri la rece pe reteaua de drumuri din administrarea DRDP Constanta - LOT 1 -SDN Constanta, LOT 2 - SDN Calarasi, LOT 3 - SDN Slobo. [source](https://ted.europa.eu/en/notice/-/detail/292366-2025)  
  **Predicted** CONTROL: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV group naming the same object within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-06-02, 26 days later: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A. prin Directia Regionala de Drumuri si Poduri Buzau, Acord Cadru de lucrari avand ca obiect: Lucrari de intretinere periodica – covoare asfaltice pe reteaua de drumuri nationale din administrarea DRDP  Buzau – Lot SDN Focsani. [ted:350614-2025](https://ted.europa.eu/en/notice/-/detail/350614-2025)
- **Saw** 2025-06-02: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A. prin DRDP Craiova, modification notice without ceiling phrase: “Achizitie de anvelope: Lot 1 – Pneuri pentu sarcina mare; Lot 2 – Pneuri pentru autoturisme; Lot 3: Pneuri pentru camioane”. [source](https://ted.europa.eu/en/notice/-/detail/350822-2025)  
  **Predicted** CONTROL: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV group naming the same object within 365 days. Window closes 2026-06-02.  
  **Happened** 2025-08-22, 81 days later: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A. prin DRDP Craiova, “Achizitie de anvelope pentru parcul auto al DRDP Craiova: Lot 1 – Pneuri pentu sarcina mare; Lot 2 – Pneuri pentru autoturisme; Lot 3- Pneuri pentru camioane”. [ted:550501-2025](https://ted.europa.eu/en/notice/-/detail/550501-2025)

Signals with no tender (false alarms): 2023-01-04 DB Netz AG (Bukr 16); 2023-09-22 Budapest Főváros XIII. Kerületi Önkormányzat; 2024-07-04 DB Netz AG (Bukr 16).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
