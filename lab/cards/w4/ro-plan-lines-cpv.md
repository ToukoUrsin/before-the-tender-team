# PARTIAL: Romania: annual plan (PAAP) lines with a published procedure, looser join: same buyer + same 8-digit CPV

**Idea.** SEAP's own plan link is filled in for about one notice in six, so the same lines are joined by buyer and full CPV code instead. Repeat purchases under one CPV can match by chance; the baseline shows how much.
**Rule.** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect a contract notice of the same buyer in SEAP with the same 8-digit CPV code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SEAP public list of annual procurement plans (PAAP), every published version

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 266 in the file, 256 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 117 of 256 (95% interval 40% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 1.5% (17 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 27.33 (95% interval 10.60 to 70.42) |
| Lead time (signal to tender) | median 39.0 days; middle half 9.0 to 139.0; 52% at least 30 days ahead (n=117) |
| Real tenders in scope | 419; caught 153 (37%); missed 266 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 265 | 36% (95) | 23% (97 of 419) | 1.58 |
| balanced | 365 | 256 | 46% (117) | 37% (153 of 419) | n/a |
| wide | 540 | 152 | 53% (80) | 43% (181 of 419) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 256 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 40% to 52% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 27.33 (95% interval 10.60 to 70.42) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-30: before 45% (82 of 184), after 49% (35 of 72)

## Leakage
- Signals with any linked tender: 152. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 25 (21%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-30: before 45% (82 of 184), after 49% (35 of 72). Holds.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-10: JUDETUL GIURGIU, Furnizare echipamente destinate reducerii riscului de infectii nosocomiale intraspitalicesti si pentru igiena spatiilor (PAAPD1530963; Licitatie deschisa; planned start 2025-01-10) (ROPAAP-4938042-2025-PAAPD1530963). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100186131)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect a contract notice of the same buyer in SEAP with the same 8-digit CPV code within 365 days. Window closes 2026-01-10.  
  **Happened** 2025-02-18, 39 days later: JUDETUL GIURGIU, Echipamente destinate reducerii riscului de infecții nosocomiale intraspitalicești și pentru igiena spațiilor
 în cadrul proiectului “Dotări medicale destinate reducerii riscului de infecții nosocomiale la Spitalul Județean de Urgență Giurgiu”
LOT 1, 2,3. [seap:CN1077881](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100191133)
- **Saw** 2025-01-16: JUDETUL GIURGIU, Echipamente digitale pentru IPT, in cadrul proiectului"Dotarea cu mobilier, materiale didactice si echipamente digitale a unitatilor de invatamant preuniversitar si a unitatilor conexe din jud.Giurgiu (PAAPD1532654; Licitatie deschisa; planned start 2025-01-16) (ROPAAP-4938042-2025-PAAPD1532654). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100186464)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect a contract notice of the same buyer in SEAP with the same 8-digit CPV code within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-01-20, 4 days later: JUDETUL GIURGIU, Furnizare ECHIPAMENTE DIGITALE IPT pentru laboratoare informatică, săli de clasă, laboratoare, cabinete și ateliere de practică. [seap:CN1077206](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100190204)
- **Saw** 2025-05-08: Compania APA Brasov, SERVICII DE REPARARE SI DE INTRETINERE A MASINILOR NEELECTRICE (PAAPD1525068; Licitatie deschisa; planned start 2025-01-13) (ROPAAP-R1096128-2025-PAAPD1525068). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192655)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect a contract notice of the same buyer in SEAP with the same 8-digit CPV code within 365 days. Window closes 2026-05-08.  
  **Happened** 2025-12-24, 230 days later: Compania APA Brasov, Reparatii si intretinere a echipamentelor de epurare din cadrul Sectiei Statii Epurare, Compania Apa Brasov SA. [seap:CN1088625](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100203620)
- **Saw** 2025-06-30: C.N.C.F. "C.F.R." S.A. - SUCURSALA REGIONALĂ C.F. GALAŢI – UNITATE OPERAŢIONALĂ, Traverse din beton echipate (PAAPD1529812; Licitatie deschisa; planned start 2025-01-01) (ROPAAP-15567497-2025-PAAPD1529812). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100192382)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect a contract notice of the same buyer in SEAP with the same 8-digit CPV code within 365 days. Window closes 2026-06-30.  
  **Happened** 2025-07-09, 9 days later: C.N.C.F. "C.F.R." S.A. - SUCURSALA REGIONALĂ C.F. GALAŢI – UNITATE OPERAŢIONALĂ, Traverse din lemn  impregnate -2 loturi. [seap:CN1083232](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100197772)
- **Saw** 2025-07-01: MUNICIPIUL BACAU, Achizitie de produse: materiale de constructie, materiale sanitare, materiale electrice -3 loturi (PAAPD1564871; Procedura simplificata; planned start 2024-10-20) (ROPAAP-R4278337-2025-PAAPD1564871). [source](https://www.e-licitatie.ro/pub/acquisition-plan/view/100194794)  
  **Predicted** If a Romanian buyer's annual procurement plan in SEAP gains a line with a published procedure type, expect a contract notice of the same buyer in SEAP with the same 8-digit CPV code within 365 days. Window closes 2026-07-01.  
  **Happened** 2025-11-17, 139 days later: MUNICIPIUL BACAU, Achizitie materiale de constructie necesare desfasurarii activitatii Primariei Municipiului Bacau. [seap:SCN1170169](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100233893)

Signals with no tender (false alarms): 2025-05-08 Compania APA Brasov (ROPAAP-R1096128-2025-PAAPD1525031); 2025-07-01 MUNICIPIUL BACAU (ROPAAP-R4278337-2025-PAAPD1564980); 2025-02-28 ORASUL FLAMANZI (ROPAAP-3372173-2025-PAAPD1542235).
Tenders with no signal (misses): [seap:SCN1182686](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247980) 2026-11-27; [seap:CN1098674](https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100214624) 2026-11-25; [seap:SCN1182396](https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100247627) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-12-02 to 2026-11-27; plus lab/corpus_extra/w4pe-ro-seap-notices.jsonl (485 tenders). Thresholds: lab/bench.py, top of file.
