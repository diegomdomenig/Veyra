# r2_ps6_rev_ex_jump__all

Benchmark: minus the sum of z over all of the last 5 days over sqrt 5 (PS6 without the split, same per-day scaling).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.40 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.73% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.65 |
| residual Sharpe after momentum and reversal | 0.22 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.67 |
| rank IC x 100 | 0.04 | 0.15 |
| IC t-stat | 0.25 | 0.72 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.63 |
| Sharpe, gross, best-net half-life | 0.49 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.22** | 0.00 | 0.92 | 0.98 |
| unsmoothed (h0) | 0.78 | 0.22 | 0.00 | 0.92 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.01 | -0.11 | 0.05 | 0.21 | -0.47 | -0.48 | -0.15 | -0.31 | 0.20 | 0.32 | 0.23 | 0.10 | -0.11 | 0.59 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.78 | -4.89% | 7.36% | 58.4% |
| 2 | -0.53 | 0.70 | -1.90% | 4.16% | 33.0% |
| 5 | -0.20 | 0.68 | -0.73% | 2.99% | 23.8% |
| 10 | 0.00 | 0.66 | 0.00% | 2.26% | 17.9% |
| 20 | 0.01 | 0.49 | 0.02% | 1.68% | 13.4% |
| 40 | -0.12 | 0.23 | -0.51% | 1.27% | 10.1% |
| 60 | -0.20 | 0.09 | -0.92% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | -0.01 | -0.06 | -0.09 | -0.11 | -0.08 | -0.01 | 0.04 | 0.07 | 0.06 | 0.04 | -0.02 | -0.07 | -0.01 | 0.05 | -0.05 | -0.08 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.45 | -2.36 | 2.45 | -2.36 | 2.03 | 1.30 |
| 2013 | 0.37 | 2.27 | -3.17 | 2.27 | -3.17 | -0.36 | -1.25 |
| 2014 | -0.26 | -0.85 | -4.24 | -0.85 | -4.24 | -0.87 | -1.46 |
| 2015 | -0.29 | 0.16 | -2.92 | 0.16 | -2.92 | -1.09 | -1.59 |
| 2016 | -0.49 | -0.62 | -3.82 | -0.62 | -3.82 | 1.42 | 0.75 |
| 2017 | 0.33 | 0.93 | -3.02 | 0.93 | -3.02 | 0.68 | -0.07 |
| 2018 | 0.21 | 1.30 | -2.38 | 1.30 | -2.38 | -0.23 | -0.90 |
| 2019 | -0.56 | -0.72 | -4.04 | -0.72 | -4.04 | 1.81 | 1.16 |
| 2020 | 0.58 | 1.99 | 1.04 | 1.99 | 1.04 | 0.73 | 0.50 |
| 2021 | 0.18 | 0.89 | -0.89 | 0.89 | -0.89 | 1.11 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.75% against 2.72%).
- Against the market: long side 1.46% a year (Sharpe 0.78), short side 1.26% (Sharpe 0.73; positive = its names lagged the market); long share 54%. Raw: long 9.31%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.56% | 0.43 | 0.34 |
| mid | 41% | 1.11% | 0.79 | 0.34 |
| high | 38% | 1.05% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -2.1% | 2285 |
| CWEI@2004-01-02 |  | -0.032% | -1.2% | 1338 |
| NAHC@2005-04-21 | HOLI | 0.029% | 1.1% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.0% | 901 |
| GCO@2004-01-02 | GCO | 0.028% | 1.0% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.0% | 1491 |
| BWS@2004-01-02 | CAL | 0.027% | 1.0% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.027% | 1.0% | 1740 |
| ICPT@2004-01-02 | ICPT | -0.026% | -0.9% | 2013 |
| PLNT@2015-08-06 | PLNT | 0.024% | 0.9% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00076 | 281.1% | -0.2133% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1551% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1549% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1450% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00057 | 229.0% | -0.1305% | -0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00133 | 92.7% | -0.1236% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00087 | 140.1% | 0.1214% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1168% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00077 | 145.0% | 0.1120% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00056 | 199.7% | -0.1112% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.00 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
