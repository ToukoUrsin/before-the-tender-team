# The Monday pack: what Viran can use on Monday

1. `finland_medical_lab_construction.csv`: all 4,128 scored Finnish rows of the sealed forecast in medical (820), laboratory (207) and construction (3,101), sorted by likelihood. Each row is one tender that does not exist yet.
2. Its columns: buyer, what, sector, expected from, expected to, likelihood, how many of 100 rows like this came in the test, the signal, its date, its link, the signal's test result, whether the buyer announced it itself, and the row id in the sealed file.
3. Read the test column first, then the likelihood. The test says the model is close below 20% and too high above it: of 100 rows it put at 40 to 60%, 36 came.
4. Most rows are unlikely, and the file says so: 2,482 of the 4,128 are below 10%, 640 are at 20% or more, 92 at 40% or more. The likelihoods add up to 459 expected tenders.
5. One tender can stand on more than one row, when more than one signal points at it. Buyers are organisations only. No row had an e-mail address or a private person as buyer, so none was dropped.
6. `signals.md`: each signal that works as one sentence a developer can implement, with where the data is public, how often a tender followed, how often by chance, and the median days early. The five headline signals come first, then the others by country.
7. How to check us: the forecast was sealed on 29 November 2026 at 00:32 UTC as `forecast_sealed_20261129T003241Z.csv` (in `hackathon/submission/`), 485,798 scored rows.
8. Its SHA-256 is `04228677266a1970e263663816b8f6b4db9870252cdeeb6cd91a6508732fba20`. Run `sha256sum forecast_sealed_20261129T003241Z.csv` and compare.
9. Every row of the Finnish file is in the sealed file under the same row id. In 90 days, count which rows got their tender between "expected from" and "expected to".
10. Every number and every source is in the report, `../WRITEUP.md` (section 22 for the forecast), and every signal with its documents is in the Explorer: https://before-the-tender.fly.dev/explorer/
