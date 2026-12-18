# r2_pa25_cluster_rel_rev__ctrl_sic

Control (doubt test): minus the 5-session sum of e^mkt less its sic2 leave-one-out mean (at least 5 others, same names) over sd x sqrt 5.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.84% / 1.01% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.70 |
| residual Sharpe after momentum and reversal | 0.43 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.72 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.27 | 0.23 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.73 |
| Sharpe, gross, best-net half-life | 0.77 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.10 |
| best-net half-life | 10 | 20 |
| style R² | 0.56 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.43** | 0.01 | 0.91 | 0.96 |
| unsmoothed (h0) | 0.86 | 0.43 | 0.01 | 0.91 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.01 | -0.11 | 0.07 | 0.27 | -0.26 | -0.60 | -0.05 | -0.29 | 0.15 | 0.27 | 0.17 | 0.19 | -0.02 | 0.56 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.86 | -4.60% | 7.32% | 58.1% |
| 2 | -0.43 | 0.83 | -1.51% | 4.16% | 33.0% |
| 5 | -0.10 | 0.81 | -0.37% | 2.99% | 23.8% |
| 10 | 0.09 | 0.77 | 0.33% | 2.26% | 17.9% |
| 20 | 0.08 | 0.58 | 0.31% | 1.68% | 13.4% |
| 40 | -0.03 | 0.33 | -0.13% | 1.27% | 10.1% |
| 60 | -0.12 | 0.19 | -0.52% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.01 | -0.03 | -0.07 | -0.09 | -0.06 | 0.01 | 0.05 | 0.07 | 0.06 | 0.03 | -0.02 | -0.06 | -0.02 | 0.05 | -0.04 | -0.09 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.36 | -2.84 | 2.36 | -2.84 | 2.25 | 1.03 |
| 2013 | 0.29 | 2.78 | -3.09 | 2.78 | -3.09 | 0.43 | -1.08 |
| 2014 | -0.20 | -0.50 | -3.99 | -0.50 | -3.99 | -0.17 | -1.10 |
| 2015 | -0.34 | 0.20 | -2.94 | 0.20 | -2.94 | -0.78 | -1.56 |
| 2016 | -0.53 | -0.84 | -4.10 | -0.84 | -4.10 | 1.34 | 0.38 |
| 2017 | 0.36 | 1.25 | -2.78 | 1.25 | -2.78 | 1.22 | 0.09 |
| 2018 | 0.21 | 1.35 | -2.31 | 1.35 | -2.31 | 0.00 | -1.04 |
| 2019 | -0.61 | -0.81 | -4.16 | -0.81 | -4.16 | 1.92 | 0.96 |
| 2020 | 0.72 | 2.15 | 1.20 | 2.15 | 1.20 | 1.04 | 0.73 |
| 2021 | 0.25 | 0.99 | -0.83 | 0.99 | -0.83 | 1.41 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.01% against 2.98%).
- Against the market: long side 1.94% a year (Sharpe 1.05), short side 1.04% (Sharpe 0.60; positive = its names lagged the market); long share 65%. Raw: long 9.81%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.58% | 0.44 | 0.33 |
| mid | 44% | 1.32% | 0.95 | 0.33 |
| high | 36% | 1.08% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -2.2% | 2279 |
| CWEI@2004-01-02 |  | -0.034% | -1.1% | 1338 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.031% | -1.0% | 901 |
| BWS@2004-01-02 | CAL | 0.030% | 1.0% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.0% | 1501 |
| TEX@2004-01-02 | TEX | 0.029% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2008 |
| CHRS@2014-11-06 | CHRS | 0.027% | 0.9% | 1488 |
| GTHX@2017-05-17 | GTHX | -0.026% | -0.9% | 858 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2497% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1654% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1604% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00139 | 92.7% | -0.1288% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1251% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1248% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1200% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1087% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00093 | 108.0% | -0.1005% | -0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00089 | 112.4% | -0.0997% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.04 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **45,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
