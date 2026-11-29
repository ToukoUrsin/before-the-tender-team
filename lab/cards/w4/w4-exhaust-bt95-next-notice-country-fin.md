# PARTIAL: TED next-notice field, buyers in FIN

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.25 (95% interval 0.98 to 1.61) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 507 in the file, 287 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 97 of 287 (95% interval 29% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 34%; n=287) |
| Baseline 2: matched organisations without the signal | 7.8% (329 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.25 (95% interval 0.98 to 1.61) |
| Lift over matched organisations | 4.26 (95% interval 2.78 to 6.51) |
| Lead time (signal to tender) | median 1029.0 days; middle half 466.0 to 1292.0; 97% at least 30 days ahead (n=97) |
| Real tenders in scope | 14803; caught 199 (1.3%); missed 14604 |
| Of those in Viran's dataset | 545 in scope, 11 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 317 | 27% (87) | 1.0% (151 of 14803) | 1.32 |
| balanced | 90 | 287 | 34% (97) | 1.3% (199 of 14803) | 1.25 |
| wide | 270 | 224 | 48% (107) | 2.2% (329 of 14803) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 287 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 29% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.25 (95% interval 0.98 to 1.61) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.26 (95% interval 2.78 to 6.51) over a baseline of 7.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1029.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-23: before 32% (65 of 202), after 38% (32 of 85)

## Leakage
- Signals with any linked tender: 145. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 507.

## Out of time
- cut 2022-11-23: before 32% (65 of 202), after 38% (32 of 85). Holds.

## Organisations
- 145 organisations in the signals, 145 found as buyers in the corpus (69 exact name, 0 by name inside name, 0 by key words, 76 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-04: Lahden kaupunki, Mukkulan kartanonpuiston ja Lahti Energia tapahtumapuiston viheralueiden kunnossapito 1.11.2021—31.10.2024 | Estimated timing for further notices: Lokakuu 2024. | parsed window 2024-10-01..2024-10-31 (month) (280851-2021). [source](https://ted.europa.eu/en/notice/-/detail/280851-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-01-14.  
  **Happened** 2024-12-17, 1292 days later: Lahden kaupunki, Kaupunkiympäristön  palvelualue, Kaupunkitekniikka, Lahti - Keskusta, hoidonjohtourakka 1.10.2025-30.9.2030. [ted:773363-2024](https://ted.europa.eu/en/notice/-/detail/773363-2024)
- **Saw** 2021-10-12: Mustankorkea Oy, Mustankorkea Oy:n jätekeskuksen hoitourakka | Estimated timing for further notices: Tätä urakkaa koskeva tarjouspyyntö julkaistaan syksyllä 2025 mikäli sopimusta ei jatketa optiovuodella. | parsed window 2025-09-01..2025-11-30 (season) (516842-2021). [source](https://ted.europa.eu/en/notice/-/detail/516842-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-12-15, 1525 days later: Mustankorkea Oy, Mustankorkea Oy :n järjestämä jätteenkuljetus, Etulastaus- ja upposäiliöiden tyhjennykset 2027-2032. [ted:831624-2025](https://ted.europa.eu/en/notice/-/detail/831624-2025)
- **Saw** 2021-12-15: Elinkeino-, liikenne- ja ympäristökeskus, Tievalaistuksen palvelusopimus 2022–2025 (2027), Pirkanmaa | Estimated timing for further notices: Joulukuu 2024 (2026). | parsed window 2024-12-01..2024-12-31 (month) (640819-2021). [source](https://ted.europa.eu/en/notice/-/detail/640819-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-03-16.  
  **Happened** 2024-10-09, 1029 days later: Elinkeino-, liikenne- ja ympäristökeskus, Maanteiden hoitourakka Puolanka 2025-2030. [ted:607379-2024](https://ted.europa.eu/en/notice/-/detail/607379-2024)
- **Saw** 2023-05-12: Metsäsairila Oy, Jätteiden keruu- ja kuljetuspalvelu | Estimated timing for further notices: Seuraava Metsäsairila Oy:n jätteenkuljetusten tarjouspyyntö julkaistaan vuonna 2024, jolloin tarjouspyyntö käsittää lava-autolla suoritettavia hyötyjakeiden kuljetuksia. Tätä hankintailmoitusta vastaa | parsed window 2024-01 (285424-2023). [source](https://ted.europa.eu/en/notice/-/detail/285424-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-08-20, 466 days later: Kymenlaakson Jäte Oy, Tarjouspyyntö Jätevoimalakuonan nouto ja käsittelypalvelu 2024-2029. [ted:497881-2024](https://ted.europa.eu/en/notice/-/detail/497881-2024)
- **Saw** 2025-04-16: Mustankorkea Oy, Mustankorkea Oy :n järjestämä jätteenkuljetus, urakka-alue D | BT-95: Seuraavat Mustankorkea Oy:n jätteenkuljetusta koskevat tarjouspyynnöt julkaistaan syksyllä 2025. Tätä urakkaa koskeva tarjouspyyntö julkaistaan keväällä 2029, mikäli urakkaan kuuluvia optiovuosia ei k | parsed window 2025-09-01..2 (249255-2025). [source](https://ted.europa.eu/en/notice/-/detail/249255-2025)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-12-15, 243 days later: Mustankorkea Oy, Mustankorkea Oy :n järjestämä jätteenkuljetus, urakka-alue C jäteastioiden tyhjennykset 2027 -2032. [ted:829686-2025](https://ted.europa.eu/en/notice/-/detail/829686-2025)

Signals with no tender (false alarms): 2023-01-09 Keuruun kaupunki (13689-2023); 2021-02-24 Keravan kaupunki (95127-2021); 2021-12-08 Etelä-Pohjanmaan Sairaanhoitopiirin kuntayhtymä (626391-2021).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
