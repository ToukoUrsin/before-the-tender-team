# lab/find.py: the idea finder in front of the bench

Written 28 Nov 2026. Deterministic, no model, no network. Organisations only.

## What works

Route A, `python3 lab/find.py shapes --country ITA [--cpv 33,38] [--since 2024-01-01] [--top 25]`
- Reads the code-shaped tokens of one country's notices from lab/corpus, drops noise (13 token rules and 2 code rules, all listed at the top of find.py with the count each one dropped printed under the table), turns each code into a shape (digit -> 9, letter -> A, lengths kept, hash-like codes -> H), splits off literal prefixes carried by 5+ codes (EQC2021-, EQC2024-, UH-2022-, VD/), and ranks.
- Table written to lab/candidates/shapes-<country>.json (with a suffix when --cpv, --since or --keep-digits is used). Two runs give the same file (md5 checked for ITA, ESP, FIN).
- Runtime on the loaded box (load 110-250): 9 to 15 seconds per country for ITA, ESP, FIN, SWE.
- `--emit` takes a shape (A99A99999999999), a literal prefix (EQC, EQC2024-) or one table row as PREFIX:SHAPE (IR:AA9999999) and writes lab/signals/candidates/shape-<country>-<slug>.json, join "identifier", one event per code = its earliest non-call notice, capped at 5,000 by smallest md5. The bench scored all of them without change.

Route B, `python3 lab/find.py approvals --country FIN --buyer hospital [--emit]` and `approvals --list`
- lab/approvals.json: 757 rows, 19 country sets (18 countries + EU) x 6 buyer types x 6 steps. 190 rows are tested by a signal file (67 distinct signal files), 37 were measured in an earlier family write-up but have no signal file, 231 are generic steps marked "generic: not verified for this country", 299 are "not checked".
- The verdict, hit rate and median lead next to each step are read from lab/cards/<lab_signal>.json when the command runs ("no card yet" if the bench has not scored that file).
- --emit writes one file per step to lab/signals/candidates/: a copy of the tested signal file with id cand-<country>-<buyer>-<step>-<slug> ("ready"), or a skeleton with events [] and a field map in events_note ("needs events"; the bench cannot score it).
- URLs in approvals.json come only from the source.url of the project's signal files (and https://ted.europa.eu/ for TED rows).
- The data file is built by lab/tmp/build_approvals.py (hand-curated table inside; rerun it after editing).

## Bench summary lines for Route A candidates

Run as `nice -n 10 python3 lab/bench.py lab/signals/candidates/<file>.json --quiet`; cards are in lab/cards/shape-*.json. bench.py changed on disk at 16:57 UTC while this was being built; the Italy, Spain and Finland VD/ files were scored with both versions and gave the same line. No bench error.

```
DEAD     shape-ita-a99a99999999999                    n=4391   hit 6.7% (293/4391)  placebo 3430/3726  lead 89.0 d  caught 0.9%
DEAD     shape-esp-eqc                                n=312    hit 5.8% (18/312)  placebo 240/273  lead 36.0 d  caught 0.6%
DEAD     shape-fin-vd                                 n=138    hit 12% (16/138)  placebo 88/104  lead 121.5 d  caught 2.0%
DEAD     shape-swe-uh                                 n=736    hit 20% (147/736)  placebo 585/633  lead 61.0 d  caught 1.7%
PARTIAL  shape-esp-mn                                 n=52     hit 94% (49/52)  placebo 1/50  lead 219.0 d  caught 4.3%
PARTIAL  shape-ita-pir-aaa99-99999                    n=13     hit 77% (10/13)  placebo 6/13  lead 155.0 d  caught 4.0%
PARTIAL  shape-fin-bc-aa99999                         n=47     hit 51% (24/47)  placebo 18/46  lead 139.0 d  caught 0.7%
PARTIAL  shape-ita-ir-aa9999999                       n=20     hit 50% (10/20)  placebo 13/19  lead 49.0 d  caught 2.2%
```
(shape-swe-uh was scored with the bench as it was before 16:57; it took 8 minutes and 33 GB of memory, the others under 3 minutes.)

How to read them. These are self-tests inside the tender corpus: the event is the first award, prior notice or contract change that quotes a code, the hit is a later call in another procedure quoting the same code. "placebo a/b" = of the b codes the bench found in any notice, a were already quoted in a notice on or before the event.
- Italy CUP (shape A99A99999999999): 8,545 codes, 6,245 seen in a non-call notice, 5,000 sampled by md5. 6.7% are quoted again in a later call within a year, and 3,430 of 3,726 were already quoted on or before the event. Inside tender documents the CUP is mostly seen first in the call itself. The register side (OpenCUP, lab/signals/existing/it-cup-*.json) is the real test of advance notice.
- Spain EQC (prefix EQC, all years): 388 codes, 361 seen in a non-call notice; 240 of 273 already quoted on or before the event (the call comes first, the award repeats the code). The register side is es-eqc-grants-*.json.
- Finland VD/ and Sweden UH-: buyer file numbers (VD/ is one city, Vantaa, under several spellings; UH- is used by several Swedish buyers). They repeat across notices but are born with the procedure. Dead as early signals.
- Spain MN- (MN-SE-06-2021): 49 of 52 codes go from a prior notice to a call a median 219 days later, placebo 1 of 50. These are file numbers of Andalusian regional employment offices announced in prior notices for training services: the code is a clean key between the prior notice and the call. Not medtech, but it shows the finder picks out prior-notice chains.
- Italy PIR01_ and IR00000: research-infrastructure project codes quoted by research institutes and universities in instrument tenders (underwater vehicle, ionosphere sounder, genomics platforms, cryostat microscopes). 10 of 13 and 10 of 20 codes are followed by a later call; samples are small (under the bench's 30). The issuer looks like the research ministry's infrastructure programmes (not confirmed): the project lists of those programmes are the register to fetch next, and the natural next signal file for medtech and lab suppliers.
- Finland BC (BC02003): codes in prior notices of a hospital district and two in-house service companies, 24 of 47 followed by a call, median 139 days. Issuer to be found.
- A DEAD verdict here means "the tender corpus alone gives no advance notice for this code family", the expected answer for a self-test of a code that is first printed in the call. It does not judge the issuing register.

## Top 10 shapes

Columns: repeat = codes seen on 2+ dates; ahead = codes seen in a non-call notice and then in a later call of another procedure; lead = median days between the two; early = codes already in a call on or before that non-call notice.

### Italy
```
Code shapes in ITA tender notices since 2021-01-01: 186718 notices, 115599 codes left after the noise rules
  #  score  shape                      prefix          codes buyers notices repeat ahead lead d early  examples
  1   32.1  A99A99999999999            -                8545   4050   14455    59%    5%    150   45%  H43B19000270006, D92E22000110002
  2   31.1  A99999999999999999999      -                1312    565    2097    60%    2%     49   47%  L80016350821202200013, F00531590321202300019
  3   29.0  AAA9999                    -                 224    185     406    62%   12%    635   47%  SMD1515, BOB0242
  4   26.1  AA9999999                  IR                 23     45     136    87%   52%     95   48%  IR0000031, IR0000025
  5   23.3  AAA99_99999                PIR                13     36     100   100%   62%    124   46%  PIR01_00008, PIR01_00021
  6   23.3  9HHHHHHHHH                 -               54884   7734   34295    46%    0%     33   44%  919029140D, 8003973F74
  7   23.0  AAA.9999.9999              DAC.              951    237    1653    46%    0%      -   35%  DAC.0044.2022, DAC.0183.2021
  8   22.5  AAA99A_99999999            MTE                79     54     140    76%    6%    331   65%  MTE11C_00000605, MTE11A_00003697
  9   21.7  A9A9A9.9                   -                  33     46      95    85%   18%    384   58%  M2C2I4.2, M1C3I2.4
 10   21.4  AAAA-999-AA-9              PROG-             162    144     259    54%    4%    616   37%  PROG-613-PR-2, PROG-238-PR-3
dropped (distinct tokens): amount_unit 762, atc 2052, buyer_own 651, company_id 885, cpv_nuts 17, date 134, digits_only 45531, everywhere 304, law_ref 1412, personal_id 273, phone 29, postcode 55, standard 79, ted_number 16, url_file 1119
hash-like groups put in one shape: 9 + 7 x H, A + 7 x H, 9 + 8 x H, 9 + 9 x H, A + 9 x H, 9 + 10 x H, 9 + 11 x H, 9 + 15 x H, 9 + 31 x H, A + 31 x H
```
Reading: #1 is the CUP project code (it shows as a 15-character token). A99999999999999999999 is the CUI programme-line code (already tested as it-cui-programme-lines). 9HHHHHHHHH is the ANAC tender code CIG (issued with the procedure, cannot be ahead). IR0000031 and PIR01_00008 look like research-infrastructure project codes of the recovery plan and the national research programme: high "ahead" (52% and 62%), issuer to be found. M2C2I4.2 is a recovery-plan measure code, not a purchase.

### Spain
```
Code shapes in ESP tender notices since 2021-01-01: 370588 notices, 86600 codes left after the noise rules
  #  score  shape                      prefix          codes buyers notices repeat ahead lead d early  examples
  1   43.6  A/AAA-999999/9999          -                1193    162    2532    67%   20%     87   40%  A/SUM-016305/2023, A/SER-005836/2021
  2   43.1  AAAA9999                   -                 169     67     221    74%   53%    178   21%  TMVI0208, IMAR0108
  3   32.0  99999999-A                 -                 302     20     149    88%   31%    650   49%  13003920-C, 13001601-A
  4   29.2  AA-AAA9-99-999             AB-               335     63     727    70%    7%     70   56%  AB-ASS1-23-014, AB-SER1-22-041
  5   28.0  AA-AA-99-9999              MN-                50     10      19   100%   98%    219    2%  MN-SE-06-2021, MN-SE-07-2021
  6   27.5  AAA9999-999999-A           EQC2021-          136     48     278    85%    7%     39   82%  EQC2021-007113-P, EQC2021-007677-P
  7   26.7  999999A                    -                 260     79     567    67%    3%      7   59%  630105X, 148876Y
  8   25.8  AAA999999999               TSA               553     19    1212    88%    0%      2   85%  TSA000075851, TSA000073756
  9   25.6  A99999999A                 -                 240     21      88    97%    1%    339   78%  P43150000B, S33330001J
 10   25.2  9HHHHHHH                   -                 270     70     538    66%    1%     84   41%  202370A3, 2804900E
dropped (distinct tokens): amount_unit 1018, atc 45, buyer_own 846, company_id 26216, cpv_nuts 3, date 201, digits_only 22505, everywhere 510, law_ref 580, personal_id 2436, phone 14, postcode 75, standard 323, ted_number 16, url_file 4831
hash-like groups put in one shape: 9 + 7 x H, A + 7 x H, 9 + 8 x H, 9 + 11 x H, A + 13 x H, A + 15 x H, 9 + 19 x H, 9 + 31 x H, A + 31 x H, A + 32 x H, 9 + 39 x H, A + 39 x H
```
Reading: EQC2021- surfaces as a literal prefix at #6 (EQC2024- is #27 in the full table). #1 A/SUM-016305/2023 and #4 AB-ASS1-23-014 are buyer file numbers of big buyers. TMVI0208 and MN-SE-06-2021 have 53% and 98% "ahead": worth a look at who issues them.

### Finland
```
Code shapes in FIN tender notices since 2021-01-01: 85577 notices, 30771 codes left after the noise rules
  #  score  shape                      prefix          codes buyers notices repeat ahead lead d early  examples
  1   22.5  AAA999999999               TOC              1187     37     117    57%    0%      -    0%  TOC231288664, TOC101769436
  2   16.8  AA99999                    BC                 50      5      26    92%   78%    231    0%  BC02003, BC11012
  3   16.2  AAAAAA-9999-999            -                  68     28     163    59%   15%     69   24%  JARDNO-2023-293, ROIDNO-2022-146
  4   16.1  AA/9999/99.99.99.99/9999   VD/               161     20     295    60%    7%    129   41%  VD/5539/02.08.00.00/2021, VD/3082/02.08.00.00/2022
  5   14.1  AAAA9999                   -                  34     37      98    62%    9%    279   18%  OULU2026, JYSE2009
  6   13.6  AA99999                    BA                 80      6      26    99%   11%     34   36%  BA21001, BA16008
  7   13.2  AA-9999                    -                  37     24      65    59%   14%    305   11%  LI-7810, BB-2590
  8   11.6  AA99999                    BB                 79      8      21    57%   24%     35   22%  BB01010, BB05013
  9   11.2  AA99999                    BG                 32      5      17    91%   38%      2    0%  BG01014, BG01005
 10   11.0  A99/9999                   -                  64     26      97    44%    8%     49   16%  E31/2023, E18/2023
dropped (distinct tokens): amount_unit 1162, atc 184, buyer_own 40, company_id 3009, date 754, digits_only 6845, everywhere 51, law_ref 72, phone 4, postcode 1197, standard 141, ted_number 2, url_file 1112
hash-like groups put in one shape: 9 + 7 x H, 9 + 23 x H
```
Reading: Finland has no national project code in tender text. What repeats is buyer file numbering (VD/..., JARDNO-, VN/...) and portal ids (TOC...). BC02003 (78% ahead, bench: 24 of 47) is the one family worth tracing.

## Limits

- Route A is a self-test inside tender documents. It finds code families that travel between notices; it cannot show that a code is public before any tender document. The next step for a promising row is always to find the issuing register and test it with its own signal file.
- Codes made of digits only are dropped by default (45,531 distinct tokens in Italy): they cannot be told from phone, VAT or notice numbers. Use --keep-digits to see them. All-digit CIG and Horizon grant numbers are lost this way.
- Buyers are counted by buyer name as printed, not by the corpus buyer id, so "buyers" is slightly high where a buyer spells its name several ways.
- Some noise still gets through (size ranges, measure codes, portal ids). The buyers >= 3 rule and the "ahead" column push most of it down; the dropped counts under each table show what each rule removed.
- The hash-like merge (H shapes) is decided per country and length from the data, so the same code family can have the H shape in one country and plain shapes in a small country.
- The likely-issuer list in find.py holds only issuers this project has already met (CUP, CIG, EQC, ANR, Czech and Polish fund numbers); everything else says "issuer to be found".
- Route B is curated by hand from signals_summary.csv, the signal files and the cards. Generic steps are labelled and unverified; "not checked" rows say nothing about whether a source exists. Norway, Netherlands, Portugal and Denmark are thin (1 to 3 tested rows each).
- approvals --emit copies carry the same events as the original, so their cards will equal the original's; they exist so that a country/buyer chain can be scored as one set.
- Typical lead in approvals.json is the earlier write-up's claimed median; the bench median printed next to it is the one to trust.
