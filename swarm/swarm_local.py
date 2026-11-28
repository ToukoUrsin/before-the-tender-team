"""Local swarm: one aggregator process + one process per company, talking HTTP on localhost.
Same code that runs on Maritime VMs; here every 'VM' is a separate OS process with its own memory."""
import json, os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
ids = json.loads((HERE / 'clients' / 'index.json').read_text())
rounds = sys.argv[1] if len(sys.argv) > 1 else '15'
env = dict(os.environ, FED_CLIENTS=','.join(ids), FED_ROUNDS=rounds, SERVER_URL='http://127.0.0.1:8765', PYTHONIOENCODING='utf8')
env.pop('PORT', None)
srv = subprocess.Popen([sys.executable, '-I', str(HERE / 'fed_server.py'), '8765'], env=env)
time.sleep(2)
t0 = time.time()
K = int(os.environ.get('MACHINES', '0'))   # 0 = one process per company; K = K machines hosting several companies each
groups = [dict(COMPANY_ID=i) for i in ids] if not K else [dict(COMPANY_GROUP=f'{g}/{K}') for g in range(K)]
cl = [subprocess.Popen([sys.executable, '-I', str(HERE / 'fed_client.py')], env=dict(env, **g), stdout=subprocess.DEVNULL) for g in groups]
srv.wait()
for p in cl: p.wait(timeout=60)
print(f'swarm of {len(ids)} company processes finished {rounds} rounds in {time.time() - t0:.0f}s')
