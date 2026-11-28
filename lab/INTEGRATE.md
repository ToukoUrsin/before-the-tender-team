# How the Signal Lab would be added to Tender Watch

Nothing here is deployed. Tender Watch (`maritime-agent/`) is untouched. This file says exactly what to add.

## What can and cannot run inside Tender Watch

- Tender Watch is a `python:3.12-alpine` container with the standard library only, 5,281 ledger rows and no tender corpus.
- The bench needs DuckDB and the tender index (`lab/corpus/`, 1.2 GB, 4.7 million notices). It runs on the box, not in the container.
- So the split is: the container serves the page and answers `test:` from cards that already exist; a new list is queued and scored by a worker on the box, which sends the card back.

## 1. The page: `GET /lab`

1. Build it: `python3 hackathon/lab/build_site.py` writes `hackathon/lab/site/index.html` (one file, about 2.5 MB, fonts and data inside).
2. Copy it into the image: `cp hackathon/lab/site/index.html maritime-agent/app/seed/lab/index.html`.
3. In `maritime-agent/app/server.py`, inside `do_GET`, before the final 404 line, add:

```python
        if p in ("/lab", "/lab/"):
            return self._send(200, lab.page(LEDGER.dir), "text/html")
        if p == "/lab/queue.json":
            return self._send(200, lab.queue_json(LEDGER.dir))
```

   and `import lab` at the top. `lab.page` reads `seed/lab/index.html` once and, if `/data/lab/cards/` holds cards the worker sent later, adds them to the `"cards":[` list of the page's data block (the block is the `<script id="data" type="application/json">` element; every card there has the shape `build_site.slim()` writes).
4. In `maritime-agent/app/page.py`, add one link to the first paragraph of the plain page: `<a href="/lab">Signal Lab: every rule's test card</a>`.
5. The page takes `?embed=1` (no header), `?idea=<key>` (one fresh idea: what the bench found, then its cards) and `?card=<trace id>` (that card opened with its slider), so each family line of the ledger page can link to its card: `/lab?card=<id>`. The id is the card file name in `hackathon/lab/cards/`; add it to each family in `app/families.py` as `"lab_card": "<id>"`.

## 2. The chat command: `test: IDEA`

Three forms, all deterministic, no model:

| Message | Answer |
|---|---|
| `test: donation to a university` | The closest ideas already scored (up to 3), each as verdict, rule, hit rate, random-day rate, median lead, reason. Then one line: how to send a list. |
| `test: If a university gets a large donation, expect a lab equipment call (CPV 38) within 365 days \| https://example.org/list.csv` | "Queued as test-<id>. Ask `test: status test-<id>`." The worker scores it; usually 1 to 3 minutes. |
| `test: status test-<id>` | The card as text (verdict, numbers, tuning table, three example pairs) and the link `/lab?card=test-<id>`, or "still queued". |

Steps:

1. Add `maritime-agent/app/lab.py` (standard library only) with:
   - `find(idea)`: the lookup in `hackathon/lab/test_idea.py` (function `find`: shared words with each card's title, rule and idea, each word weighted by one over the square root of the number of cards that use it). It reads `seed/lab/cards.json`, a list of slim cards written by `build_site.py` (add `json.dump(data["cards"], open("lab/site/cards.json","w"))` to its `main`).
   - `handle(msg, data_dir)`: parses the three forms above. A list request writes `/data/lab/queue/test-<id>.json` with `{"id", "sentence", "list_url", "asked"}`; the id is the first 10 hex characters of the md5 of sentence plus URL, so the same request is never queued twice.
   - `queue_json(data_dir)`: the open requests, for the worker.
   - `accept(data_dir, body, token)`: stores a card sent by the worker in `/data/lab/cards/<id>.json` and deletes the queue file. It checks the header `X-Lab-Token` against the environment variable `LAB_TOKEN` and refuses anything else.
2. In `maritime-agent/app/chat.py`, in `handle`, before the `run` check, add:

```python
    if low.startswith("test:") or low.startswith("test "):
        return lab.handle(m.split(":", 1)[1] if ":" in m[:6] else m[5:], ledger.dir)
```

   and add to `HELP`: `test: <idea> (the closest tested rules) | test: <one-sentence rule> | <URL of a CSV> (scores a new list)`.
3. In `server.py`, let `do_POST` accept a second path:

```python
        if self.path.split("?")[0] == "/lab/card":
            n = int(self.headers.get("Content-Length") or 0)
            ok = lab.accept(LEDGER.dir, self.rfile.read(n), self.headers.get("X-Lab-Token"))
            return self._send(200 if ok else 403, json.dumps({"ok": ok}))
```

4. The worker on the box (cron every minute, or a loop): 
   - `GET <public URL>/lab/queue.json`;
   - for each request, download the list into a new empty directory, then `python3 hackathon/lab/test_idea.py "<sentence>" <file> --id test-<id>`. That script already exists and works today: it turns the sentence and the CSV into a signal file, runs the bench and writes the card;
   - `python3 hackathon/lab/build_site.py` and POST the slim card to `<public URL>/lab/card` with `X-Lab-Token`.
   The list is untrusted data: the worker only reads it as CSV or JSON, never executes it, and runs Python with `-I`.
5. Set `LAB_TOKEN` on the agent and on the box (hsec), redeploy with the two commands in `maritime-agent/README.md` ("Deploy"), then check `/health`, `/lab`, `test: cancelled tender` and one queued list end to end. Rollback is the previous image, as in the README.

## What the sentence may say

`test_idea.py` reads three things from the sentence and nothing else: "within N days, months or years" (the window, default 365 days); "CPV 33" or "CPV 33, 38" (the tender must carry such a code); "same CPV" (the tender shares the first four CPV digits of the row). The join is the exact code if at least 80% of rows carry one, otherwise the organisation. The knob is the window at half, full and one and a half times its length. Anything finer (a per-row object word, a value floor, a different knob) is a field in the signal file: `hackathon/lab/SCHEMA.md`.

## What the list must hold

A header row and, per signal: `date` (the day it was public), `org` (or a code the tender will quote), `url` (a signal without a link is not scored), and where known `country`, `text`, `value_eur`, `expected_date`. It must be the whole list, hits and non-hits. A list of cases someone already matched gets a card that says so and cannot pass.

## Try it today, without Tender Watch

```
python3 hackathon/lab/test_idea.py --find "cancelled tender"
python3 hackathon/lab/test_idea.py "If the calendar lists an item, expect a call within 365 days" hackathon/lab/tmp/idea-test.csv --country NLD
python3 hackathon/lab/find.py approvals --country FIN --buyer hospital
```
