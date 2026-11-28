# Running the Tender Radar federation on Maritime

Each simulated company runs as a client on its own Maritime machine. One machine runs the aggregator.
Clients keep their slice of the data on their own disk. They send only masked parameter updates and row counts.

The same code runs locally as separate OS processes (`python -I swarm_local.py 15`). That local run is the fallback demo if the cloud is not available.

## What the account owner does once (Claude cannot create accounts)
1. Install the CLI: `npm install -g maritime-cli` (or `curl -fsSL https://maritime.sh/install.sh | sh`).
2. Run `maritime login` and verify the email. The 7-day trial needs a card.
3. Put this `swarm/` folder in a **private** GitHub repo. The client slices are built from TED plus the gated Viran HF dataset, so keep them private.

## Option A: Starter plan (5 machines awake): 1 aggregator + 4 machines hosting 7 companies each
```
maritime create radar-agg --repo https://github.com/<you>/<private-repo> --public --port 8080
maritime env set radar-agg ROLE=server FED_ROUNDS=20 FED_CLIENTS=<comma list from clients/index.json> --no-secret --reload
# the aggregator's public URL is shown by maritime; call it AGG
for i in 0 1 2 3; do
  maritime create radar-co-$i --repo https://github.com/<you>/<private-repo> --port 8080
  maritime env set radar-co-$i ROLE=client SERVER_URL=$AGG COMPANY_GROUP=$i/4 --no-secret --reload
  maritime env set radar-co-$i SWARM_SECRET=<random string shared by clients only> --reload
done
maritime chat radar-agg "status"     # the aggregator answers with the round and validation loss
```

## Option B: Scale plan swarms (one VM per company)
```
maritime swarms run --count 28 --command "python entry.py" --wait   # env: ROLE=client SERVER_URL=$AGG; each VM picks company #$MARITIME_SWARM_INDEX
maritime swarms results <swarm_id> -o swarm_results.jsonl
```

## What the judges can check
- `GET $AGG/status` shows the round, the clients still waiting, and the validation loss per round.
- `out/swarm_global.json` on the aggregator holds the final global model. Compare it with `work/fed_global.json` from the in-process run: same algorithm, same data split.
- The server only ever sees masked vectors. The masks come from a secret that the clients share and the server does not, and they cancel only in the sum.
