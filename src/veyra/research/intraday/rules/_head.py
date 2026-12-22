"""Result figures and the estimates in the same headlines (``r4_headlines``) as events of the year.

``+n_eps``, ``+n_rev``, ``+n_geps``, ``+n_grev``: ``x`` the figure, ``y`` the estimate next to it, ``value`` the
difference as a share of the estimate, ``side`` its sign, ``flag`` a full year, ``tag`` how the headline compares
(``est``, ``inline``, ``nc``, ``yoy``). ``+n_bar``: an EPS headline of a quarter whose outlook was in a
headline 40 to 120 days before: ``x`` its difference to today's estimate, ``y`` to the estimate quoted then,
``value`` to the middle of the company's own range then. They go into ``Data.ev``: the look-ahead test
sees them."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r4_headlines

from . import _events as E
from . import _more as M

KINDS = ("eps", "rev", "geps", "grev")


def _bars(x):
    est = x.filter((pl.col("what") == "eps") & (pl.col("cmp") == "est")).sort("ts")
    old = x.filter((pl.col("what") == "geps") & ~pl.col("fy") & (pl.col("cmp") == "est")).sort("ts")
    old = old.select("security_id", ts2="ts", mid="a", then="b", at=pl.col("ts").dt.offset_by("40d")).sort("at")
    e = est.join_asof(old, left_on="ts", right_on="at", by="security_id", tolerance="80d", check_sortedness=False)
    e = e.drop_nulls("then")
    return e.select("security_id", "ts", "id", "fy", kind=pl.lit("+n_bar"), x=pl.col("a") - pl.col("b"),
                    y=pl.col("a") - pl.col("then"), value=pl.col("a") - pl.col("mid"), tag=pl.lit("est"))  # fmt: skip


def _add(D):
    if D.ev is None:
        return
    x = pl.read_parquet(r4_headlines.OUT)
    big = pl.col("b").abs().clip(pl.when(pl.col("what").str.ends_with("eps")).then(0.05).otherwise(1e5), None)
    v = (pl.col("a") - pl.col("b")) / big
    v = pl.when(pl.col("what").str.ends_with("rev") & (v.abs() > 1)).then(None).otherwise(v)
    e = x.with_columns(kind="+n_" + pl.col("what"), value=v, x=pl.col("a"), y=pl.col("b"), tag=pl.col("cmp"))
    e = pl.concat([e, _bars(x)], how="diagonal_relaxed").filter(
        pl.col("ts").dt.year().is_between(D.year - 1, D.year))  # fmt: skip
    e = RD._on_session(e.with_columns(flag=pl.col("fy"), side=pl.col("value").sign().fill_nan(0).fill_null(0),
                                      ref=pl.col("id").cast(pl.String), day=pl.lit(None)))  # fmt: skip
    e = e.join(pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id")
    e = e.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    e = e.select([pl.col(k).cast(v) for k, v in D.ev.schema.items()])
    D.ev = pl.concat([D.ev, e]).sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)


def first(D, what, how=("est", "inline")):
    """(D, N) the first such figure of the session's window (difference to the estimate), and its minute
    (9999: none)."""
    key = f"_head_{what}_{how}"
    if key not in D.__dict__:
        e = E.once(M.ev(D, "+n_" + what, q=pl.col("tag").is_in(list(how)) & pl.col("value").is_finite()))
        v, t = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), 9999)
        d, j = E.cols(e, "d", "j")
        v[d, j], t[d, j] = e["value"].to_numpy(), e["t"].to_numpy()
        D.__dict__[key] = v, t
    return D.__dict__[key]


def upto(D, d, j, at, what, how=("est", "inline")):
    v, t = (x[d, j] for x in first(D, what, how))
    return np.where(t <= at, v, np.nan)


def signs(D, d, j, at, eps=0.02, rev=0.01, g=0.01):
    """(n, 3) signs of EPS, sales and outlook against the estimate in the headline, as known at ``at``: 0
    within ``eps``, ``rev``, ``g`` of it, NaN if not given. The outlook is that for EPS, else for sales."""
    out = []
    a = upto(D, d, j, at, "geps")
    look = np.where(np.isfinite(a), a, upto(D, d, j, at, "grev"))
    for v, least in ((upto(D, d, j, at, "eps"), eps), (upto(D, d, j, at, "rev"), rev), (look, g)):
        with np.errstate(invalid="ignore"):
            out.append(np.where(np.isfinite(v), np.sign(v) * (np.abs(v) >= least), np.nan))
    return np.column_stack(out)


def agree(s, least=2):
    """+1 / -1 where at least ``least`` figures are given and all have that sign, else 0; and whether two of
    them have opposite signs."""
    n = np.isfinite(s).sum(axis=1)
    up, dn = (np.nansum(s > 0, axis=1), np.nansum(s < 0, axis=1))
    a = np.where((n >= least) & (up == n), 1, np.where((n >= least) & (dn == n), -1, 0))
    return a, (up > 0) & (dn > 0)


def reporters(D):
    """Names with results, and an EPS or sales headline, before 09:25: d, j."""
    t = np.minimum(first(D, "eps")[1], first(D, "rev")[1])
    return np.nonzero(t <= -5)
