"""Packs each simulated company's own slice for the swarm (one file pair per company, numeric arrays only),
plus the base model the server ships in round 0."""
import json, pathlib, sys
import numpy as np, pandas as pd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from features import FEATURES, TRIGGERS
from model import W, design
from companies import COMPANIES, slice_mask
OUT = pathlib.Path(__file__).resolve().parent
(OUT / 'clients').mkdir(exist_ok=True)
tr, va = pd.read_parquet(W / 'panel_train.parquet'), pd.read_parquet(W / 'panel_val.parquet')
ids = []
for co in COMPANIES:
    a, b = tr[slice_mask(tr, co)], va[slice_mask(va, co)]
    if not len(a): print('skip (no legal market data):', co['id']); continue
    for name, df in (('train', a), ('val', b)):
        X, c, y = design(df)
        np.savez_compressed(OUT / 'clients' / f'{co["id"]}_{name}.npz', X=X.astype('float32'), c=c.astype('int16'), y=y.astype('int8'))
    ids.append(co['id']); print(co['id'], len(a), len(b))
(OUT / 'clients' / 'index.json').write_text(json.dumps(ids))
base = json.loads((W / 'base_model.json').read_text())
base['nonneg'] = [f in TRIGGERS for f in FEATURES]
ar = W / 'active_rules.json'
base['l2'] = json.loads(ar.read_text()).get('l2', 1e-3) if ar.exists() else 1e-3
(OUT / 'base_model.json').write_text(json.dumps(base, indent=1))
print(len(ids), 'clients exported')
