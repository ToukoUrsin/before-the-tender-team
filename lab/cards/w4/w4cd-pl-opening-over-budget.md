# PARTIAL: Poland: on opening day every bid is above the stated budget

**Idea.** The buyer must publish its budget before opening and every bid price right after; when the cheapest bid is above the budget, a cancellation and a new call are likely.
**Rule.** If on opening day the lowest bid is above the buyer's published budget, expect a new BZP contract notice from the same buyer in the same CPV class with the same title start within 120 days of the opening.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** e-Zamowienia procedure pages: budget amount and opening record

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.68 (95% interval 1.16 to 2.44) over a baseline of 14%; need 1.5 with the lower end above 1.2); fails: lead time (median 26.5 days (need 30))

| | |
|---|---|
| Signals | 250 in the file, 250 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 60 of 250 (95% interval 19% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 24%; n=250) |
| Baseline 2: matched organisations without the signal | 0.2% (753 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.68 (95% interval 1.16 to 2.44) |
| Lift over matched organisations | 55.00 (95% interval 8.41 to 359.57) |
| Lead time (signal to tender) | median 26.5 days; middle half 7.5 to 47.0; 45% at least 30 days ahead (n=60) |
| Real tenders in scope | 22011; caught 110 (0.5%); missed 21901 |
| Of those in Viran's dataset | 33 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 250 | 19% (48) | 0.3% (69 of 22011) | 2.15 |
| balanced | 120 | 250 | 24% (60) | 0.5% (110 of 22011) | 1.68 |
| wide | 180 | 250 | 26% (64) | 0.6% (129 of 22011) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 250 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 19% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.68 (95% interval 1.16 to 2.44) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 55.00 (95% interval 8.41 to 359.57) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 26.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-28: before 23% (41 of 175), after 25% (19 of 75)

## Leakage
- Signals with any linked tender: 71. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (25%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-28: before 23% (41 of 175), after 25% (19 of 75). Holds.

## Organisations
- 230 organisations in the signals, 230 found as buyers in the corpus (135 exact name, 0 by name inside name, 0 by key words, 95 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-18: Powiatowy Zarząd Dróg w Przeworsku, ul. Słowackiego 17, 37-200 Przeworsk, Opening record: lowest bid 73800.00 PLN above the budget 70000.00 PLN: Opracowanie dokumentacji projektowej przebudowy mostu w km 1+914  na rzece Przykopa w ciągu drogi powiatowej nr P 1575 R   Gorzyce – Żurawiec – Gorzyce Podłuże. [source](https://ezamowienia.gov.pl/mp-client/search/list/ocds-148610-17b1d1ca-50d4-4687-83eb-90735041b0cd)  
  **Predicted** If on opening day the lowest bid is above the buyer's published budget, expect a new BZP contract notice from the same buyer in the same CPV class with the same title start within 120 days of the opening. Window closes 2025-06-18.  
  **Happened** 2025-02-20, 2 days later: Powiatowy Zarząd Dróg w Przeworsku, ul. Słowackiego 17, 37-200 Przeworsk, Opracowanie dokumentacji projektowej na przebudowę drogi powiatowej P1604 R Żurawiczki-Zarzecze polegającej na budowie chodnika. [bzp:2025/BZP_00113302/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd51a1-2e0c-9fc9-8f1b-b600017c82e6)
- **Saw** 2025-03-17: Gmina Brzyska, Opening record: lowest bid 3636917.32 PLN above the budget 2677000.00 PLN: Budowa kanalizacji sanitarnej na terenie Gminy Brzyska – etap II, część II. [source](https://ezamowienia.gov.pl/mp-client/search/list/ocds-148610-b139263e-e77c-4715-b0dc-54f7d70e21b8)  
  **Predicted** If on opening day the lowest bid is above the buyer's published budget, expect a new BZP contract notice from the same buyer in the same CPV class with the same title start within 120 days of the opening. Window closes 2025-07-15.  
  **Happened** 2025-04-30, 44 days later: Gmina Brzyska, Budowa  kanalizacji sanitarnej na terenie Gminy Brzyska – etap II, część III. [bzp:2025/BZP_00213155/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd87d7-8aeb-b71d-eaaa-350001a3e06b)
- **Saw** 2025-04-08: Zarząd Dróg Powiatowych w Ząbkowicach, Opening record: lowest bid 609096.00 PLN above the budget 500000.00 PLN: „ DOSTAWA CIĄGNIKA ROLNICZEGO  ” – II postępowanie. [source](https://ezamowienia.gov.pl/mp-client/search/list/ocds-148610-049cb256-e63e-458b-80ea-dc78aa24daad)  
  **Predicted** If on opening day the lowest bid is above the buyer's published budget, expect a new BZP contract notice from the same buyer in the same CPV class with the same title start within 120 days of the opening. Window closes 2025-08-06.  
  **Happened** 2025-04-14, 6 days later: Zarząd Dróg Powiatowych w Ząbkowicach, „ DOSTAWA CIĄGNIKA ROLNICZEGO  ” 
– III postępowanie. [bzp:2025/BZP_00188844/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7b25-8cae-54c8-8f1b-b600017e5bc3)
- **Saw** 2025-06-06: Powiat Piaseczyński - Starostwo Powiatowe w Piasecznie, Opening record: lowest bid 1190271.00 PLN above the budget 340000.00 PLN: Opracowanie dokumentacji projektowej rozbudowy drogi powiatowej nr 2844W ul. Jedności na odcinku od skrzyżowania z drogą wojewódzką nr 721 do granicy powiatu piaseczyńskiego, gm. Lesznowola. [source](https://ezamowienia.gov.pl/mp-client/search/list/ocds-148610-01aa3ab6-45be-4db3-9308-ac2748b760b1)  
  **Predicted** If on opening day the lowest bid is above the buyer's published budget, expect a new BZP contract notice from the same buyer in the same CPV class with the same title start within 120 days of the opening. Window closes 2025-10-04.  
  **Happened** 2025-07-02, 26 days later: Powiat Piaseczyński - Starostwo Powiatowe w Piasecznie, Opracowanie dokumentacji projektowej rozbudowy drogi powiatowej nr 2844W ul. Jedności na odcinku od skrzyżowania z drogą wojewódzką nr 721 do granicy powiatu piaseczyńskiego, gm. Lesznowola.. [bzp:2025/BZP_00304496/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb953-5ee0-8109-e769-360001c5b86f)
- **Saw** 2025-06-20: OCHOTNICZA STRAŻ POŻARNA W NOWYM BRZESKU, Opening record: lowest bid 312650.00 PLN above the budget 310000.00 PLN: Dostawa lekkiego samochodu ratowniczo – rozpoznawczego typu pickup      z napędem 4x4 o podwyższonych parametrach terenowych i oznaczeniu typu SLRr dla Ochotniczej Straży Pożarnej w Nowym Brzesku. [source](https://ezamowienia.gov.pl/mp-client/search/list/ocds-148610-51e0235f-8dd3-43ce-bff7-fcdd4a4f7602)  
  **Predicted** If on opening day the lowest bid is above the buyer's published budget, expect a new BZP contract notice from the same buyer in the same CPV class with the same title start within 120 days of the opening. Window closes 2025-10-18.  
  **Happened** 2025-09-11, 83 days later: OCHOTNICZA STRAŻ POŻARNA, zakup, dostawa lekkiego samochodu ratowniczo- gaśniczego dla Ochotniczej Straży Pożarnej w Dębowcu. [bzp:2025/BZP_00419034/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddf12d-2021-9237-d903-3900014eaf51)

Signals with no tender (false alarms): 2025-03-18 Gmina Długołęka; 2025-05-20 GMINA STRZEGOWO; 2025-02-28 Specjalistyczny Szpital Miejski im. Mikolaja Kopernika w Toruniu.
Tenders with no signal (misses): [ted:824691-2026](https://ted.europa.eu/en/notice/-/detail/824691-2026) 2026-11-27; [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27; [ted:824924-2026](https://ted.europa.eu/en/notice/-/detail/824924-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
