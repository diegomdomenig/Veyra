# Intraday spreads from NBBO quotes, and the bar estimator's calibration (2012-2021)

**What was done.** For one randomly drawn regular session per month of 2012-2021 (120 sessions, fixed seed, no 13:00 closes), Massive's full NBBO quote file and trade file were streamed from S3 and reduced on the fly to the universe members of that session plus the 33 ETFs. Nothing raw was kept.

The reduction produced, per name, session and 5-minute bucket of the regular session (and for the whole session):
- the **quoted half-spread**, time-weighted, in bps of the mid;
- the **effective half-spread**: volume-weighted |trade price − mid| / mid over lit continuous trades, using the quote in force 1 ms before the trade;
- depth, locked and crossed time, quote count, and trades.

Output: `data/clean/intraday/quote_spreads.parquet`, built by `veyra.intraday.quotes`. These measures were then compared with the Abdi-Ranaldo half-spread that the intraday backtester uses (`costs.half_spread`, floored at half a tick, with the session median as fallback). The comparison is per name, session and half hour, using the estimate known before the session. The comparison code is in `veyra.intraday.quote_calibration`.

**The short answer.**
- The bar estimate is right for the *median* name in 2012-2014.
- It is increasingly too low after that.
- It is far too low for high-priced stocks.
- It is too high for stocks under $20, where the half-tick floor binds.
- On average it understates the effective half-spread by 21% in 2012-2019 and by 32% in 2020-2021.

A log-linear correction fitted on 2012-2019 brings the mean cost within 5% out of sample (2020-2021). It also cuts the typical error by a third. The correction uses the estimate, the half tick, the liquidity group and the half hour.

## Coverage

| year | sessions | quotes GB (gz) | trades GB (gz) | quotes per day (M) | share in scope | names | minutes per day |
|---|---|---|---|---|---|---|---|
| 2012 | 12 | 14.0 | 2.1 | 136 | 0.51 | 1,029 | 3.0 |
| 2013 | 12 | 10.6 | 2.0 | 101 | 0.51 | 1,030 | 2.7 |
| 2014 | 12 | 15.0 | 2.9 | 143 | 0.50 | 1,029 | 3.4 |
| 2015 | 12 | 18.3 | 4.3 | 124 | 0.49 | 1,029 | 4.6 |
| 2016 | 12 | 28.1 | 6.9 | 148 | 0.49 | 1,029 | 6.0 |
| 2017 | 12 | 17.9 | 5.8 | 94 | 0.49 | 1,030 | 4.5 |
| 2018 | 12 | 33.3 | 8.6 | 165 | 0.48 | 1,031 | 5.0 |
| 2019 | 12 | 29.0 | 8.2 | 136 | 0.46 | 1,030 | 5.2 |
| 2020 | 12 | 43.7 | 12.7 | 204 | 0.42 | 1,031 | 6.2 |
| 2021 | 12 | 51.6 | 15.1 | 245 | 0.43 | 1,032 | 7.9 |

- **Data streamed:** 261 GB of quotes and 69 GB of trades, about 17.9 billion quote rows.
- **Run time:** 101 minutes with 6 sessions in flight. Minutes per day is the wall time of one session.
- **Rows kept:** 9.76M, a 300 MB file.
- **Errors:** none.

## Measured spreads (members, whole session, median over names and sessions)

| year | quoted bps | effective bps | effective, no lag | locked % of time | crossed % (p99) | quotes per minute | lit share of volume |
|---|---|---|---|---|---|---|---|
| 2012 | 2.81 | 2.10 | 1.99 | 0.073 | 0.023 | 109 | 0.73 |
| 2013 | 2.62 | 1.81 | 1.60 | 0.039 | 0.008 | 82 | 0.68 |
| 2014 | 2.66 | 1.83 | 1.52 | 0.029 | 0.006 | 105 | 0.63 |
| 2015 | 2.72 | 1.93 | 1.61 | 0.020 | 0.001 | 89 | 0.61 |
| 2016 | 2.97 | 2.13 | 1.77 | 0.023 | 0.006 | 101 | 0.60 |
| 2017 | 2.81 | 1.96 | 1.56 | 0.008 | 0.001 | 63 | 0.59 |
| 2018 | 3.33 | 2.33 | 1.79 | 0.004 | 0.002 | 90 | 0.59 |
| 2019 | 3.14 | 2.18 | 1.68 | 0.002 | 0.000 | 74 | 0.53 |
| 2020 | 4.42 | 2.97 | 2.37 | 0.000 | 0.000 | 85 | 0.49 |
| 2021 | 3.99 | 2.77 | 2.20 | 0.000 | 0.000 | 96 | 0.45 |

- **Effective versus quoted:** the effective half-spread is about 0.70-0.80 of the quoted one. Lit trades often print inside the NBBO.
- **Locked and crossed quotes:** rare as a share of *time*, and close to zero after 2018. In a raw 2016 sample, 4-13% of the quote *updates* of liquid names were locked, but they last microseconds.
- **Lag sensitivity:** matching each trade to the quote at its own timestamp ("no lag") gives a 5-23% lower effective spread. The quote stamped in the same nanosecond already reflects the trade. The 1 ms lag is the conservative choice and is used throughout.
- **Lit share of volume:** falls from 73% to 45%. The rest is off-exchange (TRF) volume, which is left out of the effective spread.

Measured medians by liquidity group (rank of 21-session dollar volume among the session's members) and year, half-hour rows:

| quoted bps | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| top 100 | 1.43 | 1.29 | 1.25 | 1.21 | 1.22 | 1.10 | 1.32 | 1.17 | 1.70 | 1.54 |
| 100-300 | 1.78 | 1.54 | 1.67 | 1.65 | 1.78 | 1.71 | 2.08 | 1.90 | 2.85 | 2.60 |
| 300-600 | 2.48 | 2.19 | 2.19 | 2.27 | 2.44 | 2.34 | 2.82 | 2.45 | 3.65 | 3.29 |
| 600+ | 3.68 | 3.28 | 3.21 | 3.30 | 3.68 | 3.60 | 4.17 | 3.90 | 5.26 | 5.11 |

| effective bps | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| top 100 | 1.25 | 1.08 | 1.00 | 1.03 | 1.07 | 0.95 | 1.09 | 0.97 | 1.31 | 1.19 |
| 100-300 | 1.45 | 1.22 | 1.26 | 1.29 | 1.42 | 1.33 | 1.59 | 1.44 | 1.99 | 1.88 |
| 300-600 | 1.91 | 1.59 | 1.58 | 1.72 | 1.88 | 1.80 | 2.14 | 1.88 | 2.57 | 2.35 |
| 600+ | 2.64 | 2.22 | 2.30 | 2.52 | 2.85 | 2.73 | 3.12 | 2.84 | 3.66 | 3.45 |

| bar estimate bps | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| top 100 | 1.33 | 1.19 | 1.06 | 1.08 | 1.04 | 0.94 | 0.99 | 0.86 | 1.27 | 1.01 |
| 100-300 | 1.40 | 1.25 | 1.22 | 1.15 | 1.19 | 1.14 | 1.17 | 1.04 | 1.42 | 1.24 |
| 300-600 | 1.69 | 1.51 | 1.37 | 1.41 | 1.50 | 1.45 | 1.52 | 1.35 | 1.80 | 1.51 |
| 600+ | 2.08 | 1.86 | 1.75 | 1.84 | 2.05 | 1.88 | 2.06 | 1.90 | 2.44 | 2.13 |

## How the bar estimate compares

Members only. "est" is the estimate as the backtester uses it. The ratios are medians of the per-row ratio, which describes the typical name. "Cost ratio" is the mean of est over the mean of the measured value, which is what total costs depend on. "corr" is the pooled correlation of the logs.

**By year**

| year | est | quoted | effective | quoted / est | effective / est | corr | effective / quoted |
|---|---|---|---|---|---|---|---|
| 2012 | 1.72 | 2.62 | 1.99 | 1.24 | 1.00 | 0.80 | 0.79 |
| 2013 | 1.56 | 2.34 | 1.67 | 1.26 | 0.96 | 0.83 | 0.74 |
| 2014 | 1.45 | 2.36 | 1.70 | 1.45 | 1.02 | 0.80 | 0.73 |
| 2015 | 1.47 | 2.41 | 1.82 | 1.47 | 1.08 | 0.80 | 0.77 |
| 2016 | 1.58 | 2.61 | 2.01 | 1.43 | 1.09 | 0.80 | 0.79 |
| 2017 | 1.46 | 2.49 | 1.89 | 1.55 | 1.13 | 0.81 | 0.78 |
| 2018 | 1.55 | 2.96 | 2.25 | 1.85 | 1.32 | 0.74 | 0.76 |
| 2019 | 1.40 | 2.67 | 2.00 | 1.88 | 1.30 | 0.75 | 0.74 |
| 2020 | 1.90 | 3.85 | 2.71 | 2.05 | 1.35 | 0.72 | 0.71 |
| 2021 | 1.64 | 3.54 | 2.52 | 2.31 | 1.53 | 0.77 | 0.72 |

**By liquidity group**

| group | est | quoted | effective | quoted / est | effective / est | cost ratio, effective | corr |
|---|---|---|---|---|---|---|---|
| top 100 | 1.06 | 1.30 | 1.09 | 1.06 | 0.96 | 0.98 | 0.73 |
| 100-300 | 1.22 | 1.90 | 1.46 | 1.43 | 1.06 | 0.87 | 0.76 |
| 300-600 | 1.51 | 2.57 | 1.93 | 1.61 | 1.12 | 0.82 | 0.76 |
| 600+ | 1.99 | 3.83 | 2.79 | 1.90 | 1.25 | 0.73 | 0.71 |

**By half hour** (0 = 09:30-10:00, 12 = 15:30-16:00)

| half hour | est | quoted | effective | quoted / est | effective / est |
|---|---|---|---|---|---|
| 0 | 3.82 | 7.05 | 4.47 | 1.89 | 1.15 |
| 1 | 1.86 | 3.77 | 2.72 | 2.01 | 1.34 |
| 2 | 1.58 | 3.21 | 2.35 | 2.01 | 1.34 |
| 3 | 1.52 | 2.95 | 2.16 | 1.86 | 1.26 |
| 4 | 1.49 | 2.82 | 2.07 | 1.80 | 1.23 |
| 5 | 1.44 | 2.68 | 1.99 | 1.76 | 1.21 |
| 6 | 1.41 | 2.59 | 1.92 | 1.71 | 1.18 |
| 7 | 1.40 | 2.53 | 1.87 | 1.66 | 1.16 |
| 8 | 1.40 | 2.47 | 1.84 | 1.61 | 1.14 |
| 9 | 1.43 | 2.39 | 1.80 | 1.50 | 1.09 |
| 10 | 1.41 | 2.29 | 1.73 | 1.44 | 1.06 |
| 11 | 1.40 | 2.08 | 1.59 | 1.28 | 1.01 |
| 12 | 1.50 | 1.77 | 1.44 | 1.04 | 0.93 |

**By price** (previous close). This is where the estimator goes wrong most.

| price | rows | effective | est | floor binds | cost ratio (est / effective) |
|---|---|---|---|---|---|
| under $10 | 49,127 | 5.78 | 6.53 | 92% | 1.14 |
| $10-20 | 152,014 | 3.14 | 3.37 | 88% | 1.05 |
| $20-50 | 505,809 | 1.78 | 1.65 | 67% | 0.82 |
| $50-100 | 494,890 | 1.50 | 1.06 | 29% | 0.66 |
| $100-200 | 241,736 | 2.18 | 1.30 | 5% | 0.58 |
| $200-500 | 79,503 | 2.77 | 1.56 | 0% | 0.55 |
| over $500 | 20,470 | 3.33 | 1.76 | 0% | 0.49 |

The estimate ranks names well: its median cross-sectional Spearman correlation with the effective half-spread, per session and half hour, is 0.79. Its errors have four sources:

1. **The half-tick floor binds 44% of the time.** For stocks under $20 the floor is larger than what trades actually pay (many fills at or inside the mid), so costs are too high there.
2. **Too low for high-priced stocks.** Above $100, a one-cent tick is a fraction of a bp, and Abdi-Ranaldo on minute bars picks up only part of the spread.
3. **Too flat across the day.** From 10:00 to 12:00 the estimate is 25-35% too low, while 15:30-16:00 is slightly too high. The first half hour is about right, because the estimate's own profile carries it.
4. **A drift over time.** The effective/est ratio rises from about 1.0 in 2012-2014 to about 1.3-1.5 in 2018-2021, while the estimate itself does not rise. Some of this is price drift: more of the universe trades above $100 in later years.

## Corrections compared

Each was fitted on members' half hours of 2012-2019 (1.25M rows) and checked on 2020-2021 (0.31M rows):
- least squares on log effective half-spread;
- then a smearing factor, so the mean predicted cost equals the mean measured cost in 2012-2019.

Measures:
- R² of the log;
- the median log error (positive means the prediction is too low);
- the mean absolute log error;
- the cost ratio: mean predicted over mean measured.

| model | sample | R² (log) | median log error | mean abs. log error | cost ratio |
|---|---|---|---|---|---|
| current estimate (no correction) | 2012-2019 | 0.59 | +0.07 | 0.34 | 0.79 |
| current estimate (no correction) | 2020-2021 | 0.51 | +0.37 | 0.50 | 0.68 |
| one multiplier | 2012-2019 | 0.59 | -0.16 | 0.35 | 1.00 |
| one multiplier | 2020-2021 | 0.51 | +0.13 | 0.42 | 0.86 |
| multiplier by group | 2012-2019 | 0.60 | -0.12 | 0.34 | 1.00 |
| multiplier by group | 2020-2021 | 0.52 | +0.15 | 0.42 | 0.86 |
| multiplier by group and half hour | 2012-2019 | 0.63 | -0.10 | 0.33 | 1.00 |
| multiplier by group and half hour | 2020-2021 | 0.55 | +0.16 | 0.41 | 0.86 |
| log-linear: group, half hour, log est | 2012-2019 | 0.67 | -0.17 | 0.33 | 1.00 |
| log-linear: group, half hour, log est | 2020-2021 | 0.61 | +0.10 | 0.37 | 0.82 |
| **log-linear: group, half hour, log est, log half tick** | 2012-2019 | **0.72** | -0.11 | **0.28** | 1.00 |
| **log-linear: group, half hour, log est, log half tick** | 2020-2021 | **0.67** | +0.01 | **0.31** | **0.95** |

The last model is the one to use. Out of sample:
- it is within 5% on mean cost;
- it is unbiased for the median row;
- it has a third less typical error than the current estimate;
- its cross-sectional Spearman correlation is 0.85 (current estimate: 0.79).

Its residual cost ratio is shown below by cut, over all ten years, with 2020-2021 out of sample. A replacement of the AR input by raw (unfloored) AR fits worse (out-of-sample R² 0.60, cost ratio 0.83), so the floor stays as an input.

| year | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| cost ratio | 1.03 | 1.13 | 1.07 | 1.03 | 0.97 | 0.99 | 0.89 | 0.95 | 0.97 | 0.92 |

| group | top 100 | 100-300 | 300-600 | 600+ |
|---|---|---|---|---|
| cost ratio | 1.05 | 1.00 | 0.99 | 0.97 |

| price | <$10 | $10-20 | $20-50 | $50-100 | $100-200 | $200-500 | >$500 |
|---|---|---|---|---|---|---|---|
| cost ratio | 0.94 | 1.06 | 1.02 | 0.95 | 0.93 | 0.96 | 1.19 |

By half hour the cost ratio is 0.97-1.02 throughout.

## Proposed change to `costs.py` (not applied)

Replace the scalar `spread_mult` for **members** with the fitted model. All quantities are in bps inside the formula:

```
log hs = a[group] + b[half hour] + 0.908 * log(est) - 0.216 * log(half_tick) + log(1.077)
```

- `est`: today's estimate as used now, max(AR or the session median, half tick).
- `half_tick`: `tick_floor`, i.e. 0.5 cent over the previous close.
- `group`: rank of the 21-session dollar volume through the previous session (`daily_risk`'s ADV) among that session's members.
- The term log(1.077) is the smearing factor.

| a[group] | top 100 | 100-300 | 300-600 | 600+ |
|---|---|---|---|---|
| | -0.064 | 0.105 | 0.232 | 0.402 |

| b[half hour] | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | 0 | 0.129 | 0.124 | 0.081 | 0.059 | 0.041 | 0.027 | 0.020 | 0.008 | -0.034 | -0.050 | -0.113 | -0.264 |

Sketch:

```python
# Calibrated on NBBO effective half-spreads, 2012-2019 (reports/intraday_spreads.md)
Q_GROUP_EDGES = (100, 300, 600)  # liquidity rank among members (ADV through d-1)
Q_GROUP = np.array([-0.064, 0.105, 0.232, 0.402])
Q_HH = np.array([0, 0.129, 0.124, 0.081, 0.059, 0.041, 0.027, 0.020, 0.008,
                 -0.034, -0.050, -0.113, -0.264])
Q_EST, Q_TICK, Q_SMEAR = 0.908, -0.216, 1.077


def calibrated(est: np.ndarray, floor: np.ndarray, rank: np.ndarray, hh: np.ndarray) -> np.ndarray:
    """Effective half-spread (return units) from the floored bar estimate ``est`` and half
    tick ``floor`` (return units), the liquidity rank and the half hour (all broadcastable)."""
    g = np.searchsorted(Q_GROUP_EDGES, rank, side="right")
    log_bps = (Q_GROUP[g] + Q_HH[hh] + Q_EST * np.log(est * 1e4)
               + Q_TICK * np.log(floor * 1e4))
    return np.exp(log_bps) * Q_SMEAR / 1e4
```

In `events.py` this would apply after `_spread(...)`, with `spread_mult` left at 1, to stock legs only.

**ETFs: keep the current estimate.** Its median is close to the measured effective half-spread for most ETFs, and the member model overstates them. There are three exceptions:
- SPY, QQQ and IWM are overstated by the estimate. A fixed measured value is better there: SPY 0.26 bps, QQQ 0.44, IWM 0.44, DIA 0.35.
- IBB, XBI and MDY are understated: about 0.6 of the measured value.

If a single number is wanted instead, `spread_mult` ≈ 1.27 matches mean effective costs in 2012-2019. It still leaves large errors by price (about 25-40% too low above $100, 35-45% too high under $20), so the log-linear version is much better for any alpha that trades a non-random slice of the universe. That includes, for example, high-priced or low-priced names, or morning entries.

For passive or limit-order thinking, the same model fitted to the **quoted** half-spread gives:
- a = (0.188, 0.445, 0.618, 0.845) by group;
- b by half hour: 0, 0.025, 0.015, -0.035, -0.061, -0.083, -0.100, -0.108, -0.125, -0.175, -0.198, -0.271, -0.478;
- coefficients 0.952 on log est and -0.348 on log half tick;
- smearing 1.071.

Out of sample it has R² 0.73 and a cost ratio of 0.96.

## ETFs (whole session, median over the 120 sessions)

| ETF | quoted bps | effective bps | bar estimate (median half hour) |
|---|---|---|---|
| SPY | 0.23 | 0.26 | 0.32 |
| DIA | 0.36 | 0.37 | 0.32 |
| TLT | 0.41 | 0.45 | 0.41 |
| GLD | 0.42 | 0.46 | 0.41 |
| IWM | 0.42 | 0.44 | 0.48 |
| QQQ | 0.42 | 0.45 | 0.59 |
| LQD | 0.45 | 0.38 | 0.42 |
| HYG | 0.57 | 0.50 | 0.57 |
| XLY | 0.62 | 0.59 | 0.68 |
| IYR | 0.67 | 0.67 | 0.68 |
| XLV | 0.68 | 0.65 | 0.78 |
| XLE | 0.74 | 0.76 | 0.75 |
| MDY | 0.81 | 0.56 | 0.31 |
| XLI | 0.82 | 0.77 | 0.92 |
| SMH | 0.84 | 0.82 | 0.98 |
| XLC (42 sessions) | 0.93 | 0.92 | 1.02 |
| XLP | 0.95 | 0.88 | 0.98 |
| XLB | 0.98 | 0.93 | 1.04 |
| XLU | 1.02 | 0.99 | 1.06 |
| XLK | 1.02 | 0.92 | 1.18 |
| XRT | 1.17 | 1.08 | 1.10 |
| KRE | 1.21 | 1.15 | 1.24 |
| XOP | 1.43 | 1.28 | 1.33 |
| XHB | 1.43 | 1.37 | 1.43 |
| KBE | 1.53 | 1.43 | 1.51 |
| XLRE (75 sessions) | 1.54 | 1.41 | 1.50 |
| ITB | 1.77 | 1.66 | 1.77 |
| OIH | 1.88 | 1.78 | 1.54 |
| GDX | 1.99 | 1.86 | 2.09 |
| XLF | 2.07 | 1.85 | 2.09 |
| XBI | 2.27 | 1.75 | 1.01 |
| IBB | 2.46 | 1.63 | 0.97 |
| USO | 2.68 | 2.65 | 2.87 |

## Data notes and gotchas

- **The two files are in different orders.** The quotes file is sorted by ticker in byte order. The trades file uses a different ticker order: `AGOpF` comes before `AGOL`, and `BACpZ` before `BAC.WS.A`. The two cannot be merged ticker by ticker, so each day's in-scope regular-session trades are read first (about 32 bytes a trade in memory), then the quotes are streamed. `trades.py` only assumes each ticker's rows are contiguous, which still holds, so it needs no change.
- **Condition 81 on CTA quotes from November 2017.** Every CTA (tape A/B) quote carries condition codes "1,81" from November 2017 on; the switch falls between the 2017-10-13 and 2017-11-07 samples. Massive names 81 "Corrected Price Indication", but here it marks the new CTA format. The first run treated these quotes as irregular and lost two thirds of the names from late 2017 on. 81 is now accepted, and the run was redone.
- **Remaining irregular quotes.** These are mostly one-sided (condition 2) and come to about 1% of quotes in 2021. They are counted per day in the manifest (`n_bad_cond`, `bad_codes`), and a warning fires above 1%. None fired.
- **Timestamp precision** varies by year: milliseconds in 2012, microseconds in 2016, nanoseconds by 2021. The effective spread uses `sip_timestamp` for both quotes and trades, with the quote in force 1 ms before the trade. At a 0 ms lag the effective spread is 5-23% lower, because the quote already reflects the trade.
- **Placeholder and stub quotes** are not valid quotes: ask 199,999.99, bid 0.01, or one side at zero (any half-spread above 500 bps). The last pre-open quote is taken as in force from 09:30.
- **Odd-lot orders are not in the NBBO** before the 2025 market-data rules. For high-priced names the quoted spread therefore overstates what trades pay, which is one reason to calibrate to the effective spread.
- **The Tick Size Pilot (October 2016 to September 2018)** used 5-cent ticks for small caps, some of them near the bottom of the universe. It may contribute to the 2018 bump; no pilot list was used.
- **Sample size.** One session per month means calendar effects (index rebalances, month ends) appear only by chance.
