# r2_ea19_streak_break__xsz

EA19 among the names with a live release (see __rel), less its cross-sectional fit on SZ (clipped at +-3): the break beyond a same-sized surprise; held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.11 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.23 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -585% / 14% / -151% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -1.97 |
| IC t-stat (Newey-West, 10 lags) | -5.47 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | -0.0044 / -5.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.93 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.11 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | -0.32 | -0.21 |
| residual Sharpe after momentum and reversal | -0.11 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | -0.23 |
| rank IC x 100 | -0.34 | -0.41 |
| IC t-stat | -5.47 | -5.01 |
| P&L t-stat, gross, unsmoothed | -0.93 | -0.59 |
| Sharpe, gross, best-net half-life | -0.19 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.50 |
| best-net half-life | 20 | 20 |
| style R² | 0.16 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.15 | **-0.11** | -0.06 | 0.02 | 0.06 |
| unsmoothed (h0) | -0.32 | -0.29 | -0.07 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.13 | 0.22 | -0.02 | -0.02 | 0.10 | -0.21 | -0.07 | -0.06 | -0.12 | 0.14 | 0.12 | -0.09 | 0.03 | -0.08 | 0.16 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | -0.32 | -2.43% | 1.74% | 13.8% |
| 2 | -1.19 | -0.15 | -1.56% | 1.13% | 9.0% |
| 5 | -0.98 | -0.15 | -1.16% | 0.76% | 6.0% |
| 10 | -0.81 | -0.15 | -0.94% | 0.54% | 4.3% |
| 20 | -0.72 | -0.19 | -0.87% | 0.42% | 3.3% |
| 40 | -0.82 | -0.37 | -1.05% | 0.35% | 2.7% |
| 60 | -0.90 | -0.49 | -1.19% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.30 | -0.31 | -0.30 | -0.29 | -0.31 | -0.32 | -0.32 | -0.33 | -0.32 | -0.34 | -0.33 | -0.31 | -0.31 | -0.31 | -0.31 | -0.29 | -0.29 | -0.29 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 1.79 | 1.30 | 1.83 | 1.29 | 1.86 | 1.40 |
| 2013 | -0.47 | -0.27 | -1.59 | -2.44 | -4.58 | -0.82 | -1.74 |
| 2014 | -0.20 | -0.22 | -1.37 | 0.39 | -1.46 | -0.44 | -1.15 |
| 2015 | -0.62 | -2.04 | -2.92 | -2.04 | -3.44 | -2.07 | -2.61 |
| 2016 | -0.17 | 1.13 | 0.30 | 0.65 | -0.86 | 1.39 | 0.89 |
| 2017 | -0.65 | -1.07 | -2.04 | -1.80 | -3.38 | -0.75 | -1.33 |
| 2018 | -0.25 | -0.16 | -1.10 | -0.02 | -1.47 | 0.08 | -0.53 |
| 2019 | 0.17 | 2.57 | 1.64 | 1.94 | 0.56 | 2.13 | 1.53 |
| 2020 | -0.16 | 0.25 | -0.50 | 0.60 | -0.56 | 0.55 | 0.05 |
| 2021 | -0.81 | -1.50 | -2.11 | -1.14 | -2.17 | -1.91 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.15

- Top 1% of name-days: -585% of the gross P&L (14% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.27% against -0.17%).
- Against the market: long side 0.26% a year (Sharpe 0.23), short side -0.41% (Sharpe -0.42; positive = its names lagged the market); long share -161%. Raw: long 7.44%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.05% | -0.07 | 0.30 |
| mid | 71% | -0.12% | -0.16 | 0.30 |
| high | -2% | 0.00% | 0.01 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.042% | -24.4% | 2051 |
| SGMS@2004-01-02 | SGMS | 0.039% | -22.6% | 2283 |
| TSLA@2010-06-29 | TSLA | 0.036% | -20.9% | 2283 |
| ZONA@2004-01-02 | RPRX | 0.032% | -18.4% | 663 |
| NX@2008-04-24 | NX | 0.032% | -18.3% | 2272 |
| INSM@2004-01-02 | INSM | 0.028% | -16.1% | 2053 |
| RAD@2004-01-02 | RAD | -0.028% | 16.1% | 1488 |
| AZZ@2004-01-02 | AZZ | 0.027% | -15.8% | 2260 |
| W@2014-10-02 | W | 0.027% | -15.6% | 1574 |
| HTI@2004-11-01 | HALO | 0.027% | -15.5% | 2283 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00381 | 76.3% | 0.2907% | -16.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00191 | 134.8% | 0.2572% | -14.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00164 | 114.4% | 0.1880% | -10.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00434 | 42.6% | -0.1848% | 10.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1812% | 10.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00184 | 92.7% | 0.1710% | -9.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00217 | 78.6% | -0.1705% | 9.9% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00363 | 43.4% | 0.1579% | -9.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00163 | 92.6% | -0.1507% | 8.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1492% | 8.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: -131% of the gross P&L (14% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.59% against -0.46%).
- Against the market: long side 0.37% a year (Sharpe 0.24), short side -0.82% (Sharpe -0.62; positive = its names lagged the market); long share -81%. Raw: long 7.54%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.18% | -0.20 | 0.30 |
| mid | 19% | -0.09% | -0.09 | 0.30 |
| high | 43% | -0.20% | -0.25 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.096% | -20.7% | 1364 |
| SIG@2004-11-16 | SIG | -0.045% | 9.8% | 1484 |
| TSRO@2012-06-28 | TSRO | 0.043% | -9.3% | 924 |
| SGMS@2004-01-02 | SGMS | 0.042% | -9.1% | 1352 |
| AZZ@2004-01-02 | AZZ | 0.041% | -8.8% | 1384 |
| PETS@2004-01-23 | PETS | 0.040% | -8.7% | 1336 |
| RAD@2004-01-02 | RAD | -0.040% | 8.7% | 926 |
| ZUMZ@2005-05-06 | ZUMZ | -0.040% | 8.5% | 1443 |
| NX@2008-04-24 | NX | 0.039% | -8.4% | 1429 |
| BBBY@2004-01-02 | BBBY | 0.037% | -7.9% | 1389 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00251 | 134.8% | 0.3383% | -7.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00297 | 92.7% | 0.2753% | -5.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00261 | 96.0% | 0.2506% | -5.4% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00552 | 43.4% | 0.2399% | -5.2% |  |
| 2021-01-27 | PETS@2004-01-23 | PETS | 0.00686 | 33.6% | 0.2307% | -5.0% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.01364 | -16.7% | 0.2281% | -4.9% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.00751 | 28.3% | 0.2124% | -4.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00212 | 92.6% | -0.1960% | 4.2% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.00948 | 20.6% | -0.1953% | 4.2% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00382 | 51.1% | 0.1951% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.36 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **49,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
