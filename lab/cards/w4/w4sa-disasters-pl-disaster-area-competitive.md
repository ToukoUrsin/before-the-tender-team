# PARTIAL: Poland, September 2024 flood: gmina or powiat inside the state-of-disaster area, competitive tender naming the flood in the national bulletin

**Idea.** The regulation names the area; the local governments inside it tender the reconstruction below EU thresholds in the national bulletin.
**Rule.** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a contract notice from it in the national bulletin that names the flood within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Rozporządzenie Rady Ministrów of 16 September 2024 introducing the state of natural disaster, and its amendments of 17, 20, 21 and 25 September 2024 (Dz.U. 2024 poz. 1365, 1380, 1392, 1394, 1412)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (lift 0.62 (95% interval 0.53 to 0.73) over a baseline of 78%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 198 in the file, 198 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 95 of 198 (95% interval 41% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 78% (35 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 0.62 (95% interval 0.53 to 0.73) |
| Lead time (signal to tender) | median 322.0 days; middle half 205.0 to 509.0; 100% at least 30 days ahead (n=95) |
| Real tenders in scope | 500; caught 463 (93%); missed 37 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 198 | 30% (59) | 44% (221 of 500) | 1.04 |
| balanced | 730 | 198 | 48% (95) | 93% (463 of 500) | n/a |
| wide | 790 | 198 | 50% (99) | 98% (492 of 500) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 198 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 41% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: lift 0.62 (95% interval 0.53 to 0.73) over a baseline of 78%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 322.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-17: before 50% (78 of 157), after 41% (17 of 41)

## Leakage
- Signals with any linked tender: 99. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-17: before 50% (78 of 157), after 41% (17 of 41). Holds.

## Organisations
- 198 organisations in the signals, 198 found as buyers in the corpus (197 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-16: Gmina Międzylesie (powiat kłodzki), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1365): area named in the regulation: powiat kłodzki; body: Gmina Międzylesie (powiat kłodzki). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001365)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a contract notice from it in the national bulletin that names the flood within 730 days. Window closes 2026-09-16.  
  **Happened** 2025-04-08, 204 days later: Gmina Międzylesie (powiat kłodzki), Odbudowa mostu na drodze nr 119962D w km 0+122-0+130 w Domaszkowie. [bzp:2025/BZP 00181496/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7690-71c0-3f86-8f1b-b600017e2d5e)
- **Saw** 2024-09-17: Powiat krapkowicki (województwo opolskie), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1380): area named in the regulation: powiat krapkowicki; body: Powiat krapkowicki (województwo opolskie). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001380)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a contract notice from it in the national bulletin that names the flood within 730 days. Window closes 2026-09-17.  
  **Happened** 2026-02-04, 505 days later: Powiat krapkowicki (województwo opolskie), Odbudowa drogi powiatowej nr 1811 O w Łowkowicach. [bzp:2026/BZP 00095709/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de63f4-2505-f18d-056e-e50001ab0d0d)
- **Saw** 2024-09-17: Gmina Świebodzice (powiat świdnicki), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1380): area named in the regulation: powiat świdnicki; body: Gmina Świebodzice (powiat świdnicki). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001380)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a contract notice from it in the national bulletin that names the flood within 730 days. Window closes 2026-09-17.  
  **Happened** 2026-05-27, 617 days later: Gmina Świebodzice (powiat świdnicki), Odbudowa mostu zlokalizowanego na rzece Pełcznica łączącego drogę powiatową ul. Ciernie przy budynku nr 19 z ul. Ciernie przy budynku nr 161. [bzp:2026/BZP 00263908/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08debbe1-7519-946b-5fad-95000101cf4b)
- **Saw** 2024-09-20: Gmina Legnickie Pole (powiat legnicki), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1392): area named in the regulation: powiat legnicki; body: Gmina Legnickie Pole (powiat legnicki). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001392)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a contract notice from it in the national bulletin that names the flood within 730 days. Window closes 2026-09-20.  
  **Happened** 2025-01-22, 124 days later: Gmina Legnickie Pole (powiat legnicki), Opracowanie dokumentacji projektowo - kosztorysowej - zadania powodziowe dotyczące szkód w infrastrukturze komunalnej spowodowanych przez powódź – wrzesień 2024 r.. [bzp:2025/BZP 00055681/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd3ad6-e821-70ea-8f1b-b600017b3f1a)
- **Saw** 2024-09-25: Miasto Legnica (miasto na prawach powiatu), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1412): area named in the regulation: city Legnica; body: Miasto Legnica (miasto na prawach powiatu). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001412)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a contract notice from it in the national bulletin that names the flood within 730 days. Window closes 2026-09-25.  
  **Happened** 2025-08-13, 322 days later: Miasto Legnica (miasto na prawach powiatu), „Legnica, Ogród Francuski w zabytkowym Parku Miejskim, (XVIII/XIX): Odbudowa Ogrodu Francuskiego - wizytówki zabytkowego Parku Miejskiego w Legnicy”. [bzp:2025/BZP 00375303/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddda68-c782-1774-e769-360001c76635)

Signals with no tender (false alarms): 2024-09-20 Gmina Gromadka (powiat bolesławiecki); 2024-09-21 Gmina Kąty Wrocławskie (powiat wrocławski); 2024-09-17 Gmina Turawa (powiat opolski).
Tenders with no signal (misses): [bzp:2026/BZP 00565618/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4c8c-f5c6-ad75-9ef4-5c0001e810ab) 2026-11-27; [bzp:2026/BZP 00565569/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4c8b-99b2-418e-9ef4-5c0001e81075) 2026-11-27; [bzp:2026/BZP 00562811/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4bc3-bd8c-ab5c-9ef4-5c0001e80004) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-01 to 2026-11-27; plus lab/corpus_extra/w4sa-disasters-pl-bzp.jsonl (35866 tenders). Thresholds: lab/bench.py, top of file.
