import sys, time, json, numpy as np, polars as pl, logging
logging.basicConfig(level=logging.WARNING)
from veyra.research import relations
from veyra.research.alphas.ix import _ix_sig as S
neutral = sys.argv[1]
names = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else list(S.SIGNALS)
out_path = sys.argv[3] if len(sys.argv) > 3 else None
p, ctx = relations.session()
rows = []
for i, n in enumerate(names):
    t = time.time()
    raw = S.SIGNALS[n](p, ctx)
    r = relations.screen(raw, ctx, "ix_" + n, neutral=neutral)
    r["neutral"] = neutral
    rows.append(r)
    print(f"{n:24s} ic1={r['ic1']:+.4f} t1={r['t1']:+.1f} t5={r['t5']:+.1f} t21={r['t21']:+.1f} rt1={r['rt1']:+.1f} rt5={r['rt5']:+.1f} ac={r['autocorr']:.2f} cov={r['coverage']:.0f} "
          f"c_rev1={r['corr_rev1']:+.2f} c_rev5={r['corr_rev5']:+.2f} ({time.time()-t:.0f}s)", flush=True)
    for k in [k for k in ctx._cache if k.startswith("ix_")]:
        if len(ctx._cache) > 0 and i % 5 == 4:
            del ctx._cache[k]
relations.log_screen(rows, {"family": "J", "area": "ix", "round": "ix1"})
if out_path:
    pl.DataFrame(rows).write_parquet(out_path)
