"""Pilot analysis: do Jev's answers line up with abnormal returns? And does naming the company
change that (leak test)?"""

import numpy as np
import polars as pl

from veyra.news import jev
from veyra.research import panel as P

p = P.cached()
dates = np.asarray(p.dates).astype("datetime64[D]")
col = {s: i for i, s in enumerate(p.ids)}
ret = np.asarray(p.ret, dtype=np.float64)
mem = np.asarray(p.member) > 0
with np.errstate(invalid="ignore"):
    xs = np.nanmean(np.where(mem, ret, np.nan), axis=1)
abn = ret - xs[:, None]


def attach(df: pl.DataFrame) -> pl.DataFrame:
    ny = df["published"].dt.convert_time_zone("America/New_York")
    d = ny.dt.date().to_numpy().astype("datetime64[D]")
    after = (ny.dt.hour() >= 16).to_numpy()
    k = np.searchsorted(dates, d, side="left")  # first session on/after the publication day
    k = np.where(after & (k < len(dates)) & (dates[np.minimum(k, len(dates) - 1)] == d), k + 1, k)
    j = np.array([col.get(s, -1) for s in df["security_id"]])
    ok = (j >= 0) & (k + 6 < len(dates))
    kk, jj = np.where(ok, k, 0), np.where(ok, j, 0)

    def g(off):
        return np.where(ok, abn[kk + off, jj], np.nan)

    pre = np.where(ok, abn[np.maximum(kk - 1, 0), jj], np.nan)
    post5 = sum(g(o) for o in range(1, 6))
    return df.with_columns(pl.Series("r_pre", pre), pl.Series("r_event", g(0)),
                           pl.Series("r_next", g(1)), pl.Series("r_post5", post5))  # fmt: skip


def scores(df: pl.DataFrame) -> pl.DataFrame:
    f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
    return df.with_columns(
        (f("direction_p_up") - f("direction_p_down")).alias("s_dir"),
        (f("sentiment_p_positive") - f("sentiment_p_negative")).alias("s_sent"),
        (pl.col("surprise") - 2).alias("s_surp"),
    )


def table(df: pl.DataFrame, label: str) -> None:
    print(f"\n== {label}: {df.height} units")
    for s in ("s_dir", "s_sent", "s_surp"):
        row = [s]
        for r in ("r_pre", "r_event", "r_next", "r_post5"):
            x = df.select(s, r).drop_nulls().drop_nans()
            c = np.corrcoef(x[s].to_numpy(), x[r].to_numpy())[0, 1]
            row.append(f"{r} {c:+.3f}")
        print("  ", *row)
    # bucket means of next-day / event abnormal return by direction call (bp)
    b = df.group_by("direction").agg(
        pl.len(),
        (pl.col("r_event").mean() * 1e4).round(1).alias("event_bp"),
        (pl.col("r_next").mean() * 1e4).round(1).alias("next_bp"),
        (pl.col("r_post5").mean() * 1e4).round(1).alias("post5_bp"),
    ).sort("direction")
    print(b)


a = scores(attach(jev.cached(False)))
n = scores(attach(jev.cached(True)))
print("cost anon $%.4f named $%.4f" % (a["cost"].sum(), n["cost"].sum()))
print(a.group_by("category").len().sort("len", descending=True))
table(a, "anonymised, all")
hi = a.filter(pl.col("materiality") >= 1.5)
table(hi, "anonymised, materiality >= 1.5")
both = a.join(n, on=["id", "security_id"], suffix="_n")
print("\nleak test overlap", both.height,
      " direction agree %.2f" % (both["direction"] == both["direction_n"]).mean(),
      " corr s_dir %.3f" % np.corrcoef(both["s_dir"], both["s_dir_n"])[0, 1])  # fmt: skip
sub = a.join(n.select("id", "security_id"), on=["id", "security_id"], how="semi")
table(sub, "anonymised, leak-test subset")
table(n, "named, leak-test subset")
