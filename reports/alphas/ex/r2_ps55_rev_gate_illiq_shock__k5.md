# r2_ps55_rev_gate_illiq_shock__k5

PS55 main with k = 5.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.48 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.86% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.71 |
| residual Sharpe after momentum and reversal | 0.68 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.73 |
| rank IC x 100 | 0.06 | 0.16 |
| IC t-stat | 0.40 | 0.82 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.79 |
| Sharpe, gross, best-net half-life | 0.57 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.68** | 0.00 | 0.88 | 0.98 |
| unsmoothed (h0) | 0.88 | 0.68 | 0.00 | 0.88 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.01 | -0.12 | 0.06 | 0.24 | -0.46 | -0.47 | -0.14 | -0.32 | 0.23 | 0.32 | 0.23 | 0.23 | -0.10 | 0.59 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.88 | -4.96% | 7.65% | 60.7% |
| 2 | -0.50 | 0.82 | -1.72% | 4.29% | 34.0% |
| 5 | -0.16 | 0.78 | -0.55% | 3.07% | 24.4% |
| 10 | 0.05 | 0.75 | 0.18% | 2.32% | 18.4% |
| 20 | 0.06 | 0.57 | 0.23% | 1.72% | 13.7% |
| 40 | -0.05 | 0.32 | -0.22% | 1.30% | 10.3% |
| 60 | -0.14 | 0.18 | -0.60% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.09 | 0.01 | -0.06 | -0.10 | -0.14 | -0.10 | -0.03 | 0.01 | 0.05 | 0.04 | 0.03 | -0.02 | -0.07 | -0.01 | 0.05 | -0.02 | -0.07 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.69 | -2.40 | 2.69 | -2.40 | 2.24 | 1.46 |
| 2013 | 0.44 | 2.64 | -3.11 | 2.64 | -3.11 | -0.30 | -1.24 |
| 2014 | -0.33 | -0.88 | -4.51 | -0.88 | -4.51 | -0.72 | -1.34 |
| 2015 | -0.30 | 0.17 | -3.06 | 0.17 | -3.06 | -1.17 | -1.67 |
| 2016 | -0.46 | -0.52 | -3.92 | -0.52 | -3.92 | 1.57 | 0.87 |
| 2017 | 0.31 | 1.02 | -3.22 | 1.02 | -3.22 | 0.82 | 0.02 |
| 2018 | 0.24 | 1.36 | -2.56 | 1.36 | -2.56 | -0.11 | -0.82 |
| 2019 | -0.53 | -0.44 | -4.02 | -0.44 | -4.02 | 1.98 | 1.28 |
| 2020 | 0.63 | 2.12 | 1.08 | 2.12 | 1.08 | 0.86 | 0.61 |
| 2021 | 0.22 | 0.98 | -0.97 | 0.98 | -0.97 | 1.13 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.94% against 2.94%).
- Against the market: long side 1.68% a year (Sharpe 0.90), short side 1.26% (Sharpe 0.79; positive = its names lagged the market); long share 57%. Raw: long 9.56%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.65% | 0.51 | 0.33 |
| mid | 41% | 1.20% | 0.89 | 0.34 |
| high | 37% | 1.09% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -2.0% | 2285 |
| CWEI@2004-01-02 |  | -0.031% | -1.1% | 1338 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.9% | 2390 |
| GCO@2004-01-02 | GCO | 0.027% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |
| BWS@2004-01-02 | CAL | 0.026% | 0.9% | 2517 |
| GTHX@2017-05-17 | GTHX | -0.025% | -0.9% | 861 |
| SLCA@2012-02-01 | SLCA | 0.024% | 0.8% | 1740 |
| PCG@2004-01-02 | PCG | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1719% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1455% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1435% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1291% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00134 | 92.7% | -0.1241% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1199% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00103 | 109.7% | 0.1133% | 0.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00126 | 88.3% | 0.1111% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00045 | 230.9% | 0.1030% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00083 | 124.5% | 0.1027% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **56,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
