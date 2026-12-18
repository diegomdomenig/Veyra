# r2_pm59_seasonality_resid__hit_large

Hit rate over years 1-4, more liquid half only.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -155% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | 0.0051 / 4.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.32 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.17 |
| residual Sharpe after momentum and reversal | 0.17 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.22 |
| rank IC x 100 | 0.20 | 0.20 |
| IC t-stat | 3.47 | 3.09 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.54 |
| Sharpe, gross, best-net half-life | 0.18 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.17** | 0.14 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.30 | 0.17 | 0.14 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.12 | 0.09 | -0.05 | -0.03 | 0.47 | -0.07 | 0.64 | 0.00 | -0.40 | -0.41 | -0.27 | -0.34 | 0.36 | 0.60 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | 0.30 | -6.14% | 6.44% | 51.1% |
| 2 | -1.34 | 0.10 | -2.73% | 2.69% | 21.4% |
| 5 | -0.88 | 0.01 | -1.93% | 1.71% | 13.6% |
| 10 | -0.64 | -0.00 | -1.50% | 1.24% | 9.9% |
| 20 | -0.42 | 0.04 | -1.07% | 0.91% | 7.2% |
| 40 | -0.21 | 0.13 | -0.57% | 0.67% | 5.3% |
| 60 | -0.10 | 0.18 | -0.29% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.14 | 0.12 | 0.06 | 0.10 | 0.10 | 0.06 | 0.00 | 0.06 | -0.01 | 0.04 | 0.01 | 0.01 | -0.04 | -0.01 | -0.03 | -0.08 | -0.13 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.41 | -3.23 | 1.41 | -3.23 | -0.51 | -0.95 |
| 2013 | 0.10 | 1.21 | -3.85 | 1.21 | -3.85 | -0.75 | -1.24 |
| 2014 | 0.01 | 0.29 | -4.39 | 0.29 | -4.39 | 0.18 | -0.32 |
| 2015 | 0.47 | 1.97 | -2.34 | 1.97 | -2.34 | 1.70 | 1.34 |
| 2016 | 0.33 | -0.01 | -3.12 | -0.01 | -3.12 | -1.09 | -1.34 |
| 2017 | 0.66 | 2.77 | -2.02 | 2.77 | -2.02 | 0.73 | 0.29 |
| 2018 | 0.07 | 0.92 | -3.45 | 0.92 | -3.45 | -0.28 | -0.64 |
| 2019 | -0.17 | -1.76 | -5.82 | -1.76 | -5.82 | 0.80 | 0.50 |
| 2020 | 0.26 | 0.30 | -2.24 | 0.30 | -2.24 | 1.38 | 1.18 |
| 2021 | -0.07 | -1.69 | -4.25 | -1.69 | -4.25 | -0.50 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -155% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.70% against 0.56%).
- Against the market: long side 0.23% a year (Sharpe 0.11), short side 0.31% (Sharpe 0.17; positive = its names lagged the market); long share 42%. Raw: long 8.10%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 14% | 0.08% | 0.07 | 0.33 |
| high | 86% | 0.48% | 0.35 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.147% | -26.5% | 2249 |
| W@2014-10-02 | W | 0.073% | 13.1% | 1325 |
| PCG@2004-01-02 | PCG | -0.054% | -9.7% | 2517 |
| AMC@2013-12-18 | AMC | -0.053% | -9.6% | 559 |
| DXCM@2005-04-14 | DXCM | 0.051% | 9.1% | 1976 |
| CDLX@2018-02-09 | CDLX | 0.050% | 9.0% | 378 |
| PVH@2004-01-02 | PVH | -0.045% | -8.0% | 2517 |
| WFR@2004-01-02 | SUNE | -0.045% | -8.0% | 669 |
| SDRL@2010-04-15 | SDRL | 0.043% | 7.8% | 940 |
| FANG@2012-10-12 | FANG | 0.043% | 7.7% | 1819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2396% | -4.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00233 | 98.0% | -0.2287% | -4.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00310 | 67.6% | -0.2094% | -3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00199 | 95.2% | -0.1893% | -3.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00215 | -86.4% | -0.1859% | -3.3% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00180 | -92.8% | 0.1666% | 3.0% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00160 | 103.9% | -0.1665% | -3.0% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.00378 | -42.8% | -0.1618% | -2.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00261 | 61.9% | 0.1617% | 2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00144 | 108.0% | 0.1552% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.14 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **45,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
