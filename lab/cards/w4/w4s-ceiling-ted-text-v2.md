# DEAD: Framework ceiling used up (TED text), wider phrase list, strict object join

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.97, interval 0.72 to 1.30, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 289 in the file, 196 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 58 of 196 (95% interval 24% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 30%; n=196) |
| Baseline 2: matched organisations without the signal | 2.1% (687 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 0.97 (95% interval 0.72 to 1.30) |
| Lift over matched organisations | 12.45 (95% interval 4.97 to 31.19) |
| Lead time (signal to tender) | median 138.5 days; middle half 43.0 to 239.8; 79% at least 30 days ahead (n=58) |
| Real tenders in scope | 38385; caught 155 (0.4%); missed 38230 |
| Of those in Viran's dataset | 251 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 243 | 20% (49) | 0.2% (90 of 38385) | 1.23 |
| balanced | 365 | 196 | 30% (58) | 0.4% (155 of 38385) | 0.97 |
| wide | 540 | 164 | 32% (52) | 0.5% (200 of 38385) | 0.79 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 196 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 24% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.97 (95% interval 0.72 to 1.30) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.45 (95% interval 4.97 to 31.19) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 138.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-04: before 27% (37 of 137), after 36% (21 of 59)

## Leakage
- Signals with any linked tender: 98. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 289.

## Out of time
- cut 2025-02-04: before 27% (37 of 137), after 36% (21 of 59). Holds.

## Organisations
- 196 organisations in the signals, 196 found as buyers in the corpus (70 exact name, 0 by name inside name, 0 by key words, 126 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-30: ОБЩИНА БЛАГОЕВГРАД, modification notice, phrase bg:XS: Избор на изпълнител за доставка на хранителни продукти за нуждите на детските и социални заведения на територията на общ | ...., но към настоящия момент, максималния финансов ресурс за изпълнение на дейността, предмет на договора, е на изчерпване. респективно, след. [source](https://ted.europa.eu/en/notice/-/detail/658872-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2024-10-29.  
  **Happened** 2024-08-13, 288 days later: ОБЩИНА КОЧЕРИНОВО, Доставка на хранителни продукти за реализиране на дейността на Дом за стари хора – гр. Кочериново и ДГ „Ален мак” по 6 /шест/ обособени позиции». [ted:486952-2024](https://ted.europa.eu/en/notice/-/detail/486952-2024)
- **Saw** 2025-02-07: MVM Paksi Atomerőmű Zártkörűen Működő Részvénytársaság, modification notice, phrase hu:XS: Külső vízrendszerek búvár és búvár jellegű munkái | ... munkák jelentős számú emelkedésére tekintettel a szerződés keretösszege a szerződés időtartamának vége előtt kimerült volna, a felek a szerződést a kbt. 141. § (2) b) pontja alapján módosították. a f.... [source](https://ted.europa.eu/en/notice/-/detail/85438-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-02-07.  
  **Happened** 2025-02-24, 17 days later: MVM Paksi Atomerőmű Zártkörűen Működő Részvénytársaság, Külső vízrendszerek búvár és búvár jellegű munkái. [ted:123194-2025](https://ted.europa.eu/en/notice/-/detail/123194-2025)
- **Saw** 2025-05-15: České dráhy, a.s., result notice, phrase cs:XS: Zajištění provozu pozemní a mobilní části internetového připojení pro cestující na dobu určitou | ...eb by došlo k porušení těchto smluv a uplatnění sankcí od objednatelů. zadavatel nemohl předvídat, že dojde k vyčerpání finančního limitu pro podlimitní zakázku a následn. [source](https://ted.europa.eu/en/notice/-/detail/313061-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-05-15.  
  **Happened** 2025-06-26, 42 days later: České dráhy, a.s., Zajištění provozu pozemní a mobilní části internetového připojení pro cestující. [ted:414859-2025](https://ted.europa.eu/en/notice/-/detail/414859-2025)
- **Saw** 2025-11-10: JAVNO PODJETJE ENERGETIKA LJUBLJANA d.o.o., modification notice, phrase sl:XW: Izvajanje storitev zasebnega varovanja | ...išanja ocenjene vrednosti okvirnega sporazuma, navedene v prvem odstavku 5. člena okvirnega sporazuma, zaradi izčrpanja vrednosti okvirnega sporazuma. naročnik bo zagotovil dodatna finančna sredstva z.... [source](https://ted.europa.eu/en/notice/-/detail/743680-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-11-10.  
  **Happened** 2026-03-27, 137 days later: JAVNO PODJETJE ENERGETIKA LJUBLJANA d.o.o., JHL-3/26 Izvajanje storitev zasebnega varovanja. [ted:214528-2026](https://ted.europa.eu/en/notice/-/detail/214528-2026)
- **Saw** 2025-11-27: Kiskunsági Víziközmű-Szolgáltató Korlátolt Felelősségű Társaság, modification notice, phrase hu:H2: Polielektrolit beszerzése 4 részben | ... vált szükségessé, tekintettel arra, hogy a szerződésben meghatározott keretmennyiség a tervezettnél korábban kimerülne az előre nem tervezhető és látható igénybevétele miatt. vevő már 52 000 kg polie.... [source](https://ted.europa.eu/en/notice/-/detail/786688-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-11-27.  
  **Happened** 2026-07-24, 239 days later: Soproni Vízmű Zártkörűen Működő Részvénytársaság, Polielektrolit beszerzése 6 részben. [ted:514577-2026](https://ted.europa.eu/en/notice/-/detail/514577-2026)

Signals with no tender (false alarms): 2023-01-03 Miasto Stołeczne Warszawa; 2023-12-11 degewo AG; 2025-01-06 MÁV Magyar Államvasutak Zártkörűen Működő Részvénytársaság.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
