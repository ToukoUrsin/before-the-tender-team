# DEAD: Four years after a service call

**Idea.** Frameworks run four years at most, so a buyer that tendered a service in 2021 or 2022 tenders it again four years later. No end date needed.
**Rule.** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract notices for services, 2021 and 2022

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.89 to 0.99, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 6000 in the file, 4305 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 1607 of 4305 (95% interval 36% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 37%; n=4305) |
| Baseline 2: matched organisations without the signal | 15% (8898 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 0.93 (95% interval 0.89 to 0.99) |
| Lift over matched organisations | 2.57 (95% interval 2.37 to 2.79) |
| Lead time (signal to tender) | median 1385.0 days; middle half 1310.0 to 1466.5; 100% at least 30 days ahead (n=1607) |
| Real tenders in scope | 615459; caught 14737 (2.4%); missed 600722 |
| Of those in Viran's dataset | 3296 in scope, 113 caught |

## What to tune: how far around the anniversary we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-90, 90] | 5112 | 29% (1465) | 1.5% (9065 of 615459) | 1.00 |
| balanced | 180 | 4305 | 37% (1607) | 2.4% (14737 of 615459) | 0.93 |
| wide | [-365, 365] | 2706 | 46% (1258) | 3.9% (23914 of 615459) | 0.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4305 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 36% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.89 to 0.99) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.57 (95% interval 2.37 to 2.79) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1385.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-01-10: before 37% (1110 of 3018), after 39% (497 of 1287)

## Leakage
- Signals with any linked tender: 2688. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2022-01-10: before 37% (1110 of 3018), after 39% (497 of 1287). Does not hold.

## Organisations
- 4917 organisations in the signals, 4917 found as buyers in the corpus (4917 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-26: Município da Amadora, Service call: Concurso Público com publicação de anuncio no JOUE para aquisição de serviços de licenciamento de software Microsoft. [source](https://ted.europa.eu/en/notice/-/detail/151098-2021)  
  **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2025-09-22.  
  **Happened** 2025-01-09, 1385 days later: Município da Amadora, Concurso público com publicação de anúncio no JOUE para aquisição de serviços de licenciamento de software Microsoft, por lotes. [ted:11295-2025](https://ted.europa.eu/en/notice/-/detail/11295-2025)
- **Saw** 2021-11-22: Polska Grupa Górnicza S.A., Service call: Remont kombajnu chodnikowego MR 340X Ex-S dla potrzeb Polskiej Grupy Górniczej S.A. Oddział KWK ROW Ruch Marcel. [source](https://ted.europa.eu/en/notice/-/detail/596085-2021)  
  **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2026-05-21.  
  **Happened** 2025-06-02, 1288 days later: Polska Grupa Górnicza S.A., Remont podzespołów przenośników taśmowych dla Oddziałów PGG S.A.. [ted:351440-2025](https://ted.europa.eu/en/notice/-/detail/351440-2025)
- **Saw** 2022-01-28: meteo france, Service call: entretien des espaces verts des parcs météorologiques de cinq zones d'observation de Météo-France. [source](https://ted.europa.eu/en/notice/-/detail/48435-2022)  
  **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2026-07-27.  
  **Happened** 2026-02-02, 1466 days later: METEO-FRANCE, Entretien des espaces verts des parcs météorologiques sur les six zones d’Observation métropolitaines (hors Corse) de Météo-France. [ted:72881-2026](https://ted.europa.eu/en/notice/-/detail/72881-2026)
- **Saw** 2022-03-11: Krajská nemocnice T. Bati, a. s., Service call: Odstranění odpadů produkovaných nemocnicí. [source](https://ted.europa.eu/en/notice/-/detail/129487-2022)  
  **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2026-09-07.  
  **Happened** 2026-06-04, 1546 days later: Krajská nemocnice T. Bati, a. s., Odstranění nebezpečných odpadů produkovaných nemocnicí. [ted:385044-2026](https://ted.europa.eu/en/notice/-/detail/385044-2026)
- **Saw** 2022-04-25: GENNEVILLIERS HABITAT, Service call: Mission De Maitrise D'oeuvre Complete Portant Sur La Rehabilitation De 204 Logements 1 3 Agnettes Et Residentialisation Des Tours 1 3 5 7 rue des Agnettes Et 10. [source](https://ted.europa.eu/en/notice/-/detail/215713-2022)  
  **Predicted** If a buyer published a service call, expect its next call in the same CPV group (first 4 digits) within 6 months either side of the fourth anniversary. Window closes 2026-10-22.  
  **Happened** 2025-11-25, 1310 days later: GENNEVILLIERS HABITAT, Mission complète de maitrise d'oeuvre pour la construction d'environ 32 logements locatifs sociaux - 4 rue Joseph Leclainche à Gennevilliers. [ted:780629-2025](https://ted.europa.eu/en/notice/-/detail/780629-2025)

Signals with no tender (false alarms): 2021-02-26 Gérédis Deux-Sèvres; 2022-05-06 Handwerkskammer Niederbayern-Oberpfalz; 2021-09-10 Autorità di Sistema Portuale del Mare Adriatico Orientale.
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824591-2026](https://ted.europa.eu/en/notice/-/detail/824591-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
