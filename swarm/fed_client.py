"""One simulated company as a federated client (one process / one VM).
It holds only its own slice (clients/<id>_train.npz, _val.npz), pulls the global model, trains its variant locally,
and pushes back a masked, row-weighted parameter update. No rows leave the machine.
Company id: $COMPANY_ID, or the $MARITIME_SWARM_INDEX-th entry of clients/index.json.
When $PORT is set it also serves /health and /chat, as Maritime agent boxes expect."""
import hashlib, json, os, sys, threading, time, pathlib, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
SERVER = os.environ.get('SERVER_URL', 'http://127.0.0.1:8765').rstrip('/')
IDX = json.loads((HERE / 'clients' / 'index.json').read_text())
# Which companies this machine hosts: COMPANY_ID=a,b  |  COMPANY_GROUP=i/k (every k-th company from i)  |  MARITIME_SWARM_INDEX
if os.environ.get('COMPANY_ID'): CIDS = os.environ['COMPANY_ID'].split(',')
elif os.environ.get('COMPANY_GROUP'):
    gi, gk = map(int, os.environ['COMPANY_GROUP'].split('/')); CIDS = IDX[gi::gk]
else: CIDS = [IDX[int(os.environ.get('MARITIME_SWARM_INDEX', sys.argv[1] if len(sys.argv) > 1 else 0)) % len(IDX)]]
UA = {'User-Agent': 'tender-radar-client/1.0'}  # Maritime's edge returns 403 to Python-urllib's default agent
SECRET = os.environ.get('SWARM_SECRET', 'demo-secret-shared-by-clients-not-server')
EPOCHS, LR, PROX = int(os.environ.get('LOCAL_EPOCHS', '10')), 0.05, 0.01
status = {c: dict(round=0, last_loss=None) for c in CIDS}


def load(CID, split):
    z = np.load(HERE / 'clients' / f'{CID}_{split}.npz', allow_pickle=False)
    return z['X'].astype('float64'), z['c'].astype(int), z['y'].astype('float64')


def get(path):
    with urllib.request.urlopen(urllib.request.Request(SERVER + path, headers=UA), timeout=60) as r: return json.load(r)


def post(path, obj):
    req = urllib.request.Request(SERVER + path, data=json.dumps(obj).encode(), headers={'Content-Type': 'application/json', **UA})
    with urllib.request.urlopen(req, timeout=120) as r: return json.load(r)


def unpack(m, nc):
    return dict(w=np.array(m['w']), b0=float(m['b0']), off=np.array(list(m['country_offset'].values())))


def predict(m, X, c):
    return 1 / (1 + np.exp(-np.clip(m['b0'] + m['off'][c] + X @ m['w'], -30, 30)))


L2 = json.loads((HERE / 'base_model.json').read_text()).get('l2', 1e-3)


def train(m, X, c, y, nonneg):
    """Same optimiser as model.local_train (Adam, L2, FedProx, non-negative rule weights)."""
    a = {k: np.array(v, dtype=float) for k, v in m.items()}; anc = {k: v.copy() for k, v in a.items()}
    n = len(y); nc = len(a['off']); cnt = np.bincount(c, minlength=nc) > 0
    s1 = {k: np.zeros_like(a[k]) for k in a}; s2 = {k: np.zeros_like(a[k]) for k in a}
    for it in range(1, EPOCHS + 1):
        r = (predict(a, X, c) - y) / n
        g = dict(w=X.T @ r + L2 * a['w'] + PROX * (a['w'] - anc['w']), b0=r.sum() + PROX * (a['b0'] - anc['b0']),
                 off=np.bincount(c, weights=r, minlength=nc) + 1e-2 * a['off'] + PROX * (a['off'] - anc['off']) * cnt)
        for k in a:
            s1[k] = 0.9 * s1[k] + 0.1 * g[k]; s2[k] = 0.999 * s2[k] + 0.001 * g[k] ** 2
            a[k] = a[k] - LR * (s1[k] / (1 - 0.9 ** it)) / (np.sqrt(s2[k] / (1 - 0.999 ** it)) + 1e-8)
        a['w'][nonneg] = np.maximum(a['w'][nonneg], 0)
    return a


def mask(CID, rnd, peers, size):
    """Pairwise masks from a secret the clients share and the server does not. Masks cancel in the server's sum."""
    tot = np.zeros(size)
    for p in peers:
        if p == CID: continue
        lo, hi = sorted([CID, p])
        seed = int(hashlib.sha256(f'{SECRET}|{rnd}|{lo}|{hi}'.encode()).hexdigest()[:8], 16)
        mm = np.random.default_rng(seed).normal(0, 1e3, size)
        tot += mm if CID == lo else -mm
    return tot


def loop(CID):
    X, c, y = load(CID, 'train'); Xv, cv, yv = load(CID, 'val')
    nonneg = np.array(json.loads((HERE / 'base_model.json').read_text()).get('nonneg'))
    done_round = 0
    while True:
        try: s = get('/round')
        except Exception as e: print('server not reachable', e, flush=True); time.sleep(3); continue
        if s['done']: print(CID, 'finished', flush=True); return
        if s['round'] == done_round: time.sleep(1); continue
        g = unpack(s['model'], None)
        m = train(g, X, c, y, nonneg)
        vec = lambda d: np.concatenate([d['w'], [d['b0']], d['off']])
        delta = vec(m) - vec(g)
        nf = len(g['w']); cnt = np.bincount(c, minlength=len(g['off'])).astype(float)
        wv = np.concatenate([np.full(nf + 1, len(y)), cnt])
        masked = delta * wv + mask(CID, s['round'], s['participants'], len(delta))
        pv = np.clip(predict(m, Xv, cv), 1e-6, 1 - 1e-6)
        vl = float(-(yv * np.log(pv) + (1 - yv) * np.log(1 - pv)).mean()) if len(yv) else 0.0
        r = post('/update', dict(company=CID, round=s['round'], masked=masked.tolist(), weights=wv.tolist(), n=int(len(y)),
                                 val_loss=vl, val_n=int(len(yv))))
        status[CID].update(round=s['round'], last_loss=vl); done_round = s['round']
        print(f'{CID} round {s["round"]} sent ({len(y)} rows stay local) {r}', flush=True)


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, obj):
        b = json.dumps(obj).encode(); self.send_response(200); self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self): self._send(dict(ok=True, companies=status))
    def do_POST(self): self._send(dict(response=f'Tender Radar clients on this machine: {json.dumps(status)}'))


if __name__ == '__main__':
    if os.environ.get('PORT'):
        srv = ThreadingHTTPServer(('0.0.0.0', int(os.environ['PORT'])), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
    ths = [threading.Thread(target=loop, args=(c,)) for c in CIDS]
    [t.start() for t in ths]; [t.join() for t in ths]
    if os.environ.get('PORT'):
        while True: time.sleep(3600)
