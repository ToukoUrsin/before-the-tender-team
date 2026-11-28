"""Federated aggregation server (stdlib only). Holds the global Tender Radar model and runs FedAvg rounds.
Clients pull the current round, train locally, and push a MASKED, row-weighted update plus row counts.
The server never receives data rows, only the sum of masked vectors (masks cancel when all clients report).
Endpoints: GET /health, GET /round, POST /update, GET /status, POST /chat (Maritime agent contract)."""
import re, json, os, sys, threading, time, pathlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
BASE = json.loads((HERE / 'base_model.json').read_text())
NF = len(BASE['features']); COUNTRIES = list(BASE['country_offset'])
EXPECT = [c.strip() for c in re.split(r'[,;\s]+', os.environ.get('FED_CLIENTS', '')) if c.strip()]
OUT = pathlib.Path('/data/radar') if pathlib.Path('/data').is_dir() else HERE / 'out'  # /data persists on Maritime
ROUNDS = int(os.environ.get('FED_ROUNDS', '20')); TIMEOUT = float(os.environ.get('FED_ROUND_TIMEOUT', '600'))
NONNEG = np.array(BASE.get('nonneg', [True] * NF))
state = dict(round=1, vec=np.concatenate([BASE['w'], [BASE['b0']], [BASE['country_offset'][c] for c in COUNTRIES]]),
             got={}, started=time.time(), log=[], done=False)
lock = threading.Lock()


def model_json():
    v = state['vec']
    return dict(features=BASE['features'], w=v[:NF].tolist(), b0=float(v[NF]), country_offset=dict(zip(COUNTRIES, v[NF + 1:].tolist())))


def aggregate():
    got = state['got']
    S = np.sum([np.array(g['masked']) for g in got.values()], axis=0)
    Wt = np.sum([np.array(g['weights']) for g in got.values()], axis=0)
    step = np.where(Wt > 0, S / np.maximum(Wt, 1e-9), 0)
    v = state['vec'] + step
    v[:NF][NONNEG] = np.maximum(v[:NF][NONNEG], 0)
    vl = sum(g['val_loss'] * g['val_n'] for g in got.values()) / max(sum(g['val_n'] for g in got.values()), 1)
    state['log'].append(dict(round=state['round'], clients=len(got), rows=int(sum(g['n'] for g in got.values())), val_loss=vl,
                             secs=round(time.time() - state['started'], 1)))
    print(f"round {state['round']} aggregated from {len(got)} clients, val_loss {vl:.4f}", flush=True)
    state['vec'] = v; state['got'] = {}; state['round'] += 1; state['started'] = time.time()
    if state['round'] > ROUNDS:
        state['done'] = True
        OUT.mkdir(exist_ok=True)
        (OUT / 'swarm_global.json').write_text(json.dumps(dict(model_json(), log=state['log']), indent=1))


def watchdog():
    while not state['done']:
        time.sleep(2)
        with lock:
            if state['got'] and time.time() - state['started'] > TIMEOUT:
                print('timeout: aggregating the clients that reported (masks of missing clients would not cancel; '
                      'use unmasked mode for partial rounds)', flush=True)
                aggregate()


class H(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        b = json.dumps(obj).encode(); self.send_response(code); self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a): pass

    def do_GET(self):
        if self.path == '/health': return self._send(200, dict(ok=True))
        if self.path == '/round':
            with lock: return self._send(200, dict(round=state['round'], done=state['done'], participants=EXPECT, model=model_json()))
        if self.path == '/status':
            with lock: return self._send(200, dict(round=state['round'], done=state['done'], waiting_for=[c for c in EXPECT if c not in state['got']],
                                                   log=state['log']))
        self._send(404, dict(error='not found'))

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'{}')
        if self.path == '/update':
            with lock:
                if body.get('round') != state['round'] or state['done']: return self._send(409, dict(error='stale round', round=state['round']))
                state['got'][body['company']] = body
                if EXPECT and all(c in state['got'] for c in EXPECT): aggregate()
            return self._send(200, dict(ok=True))
        if self.path == '/chat':
            with lock: s = dict(round=state['round'], done=state['done'], last=state['log'][-1:] or None)
            return self._send(200, dict(response=f'Tender Radar aggregator: {json.dumps(s)}'))
        self._send(404, dict(error='not found'))


if __name__ == '__main__':
    port = int(os.environ.get('PORT', sys.argv[1] if len(sys.argv) > 1 else '8765'))
    threading.Thread(target=watchdog, daemon=True).start()
    print(f'aggregator on :{port}, expecting {len(EXPECT)} clients, {ROUNDS} rounds', flush=True)
    srv = ThreadingHTTPServer(('0.0.0.0', port), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    while not state['done']: time.sleep(1)
    time.sleep(3); print('ALL ROUNDS DONE', flush=True)
    if os.environ.get('PORT'):  # on Maritime a process exit counts as a crash: keep serving /status and /round
        while True: time.sleep(3600)
