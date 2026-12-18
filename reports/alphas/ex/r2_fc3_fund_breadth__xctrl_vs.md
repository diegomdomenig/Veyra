# r2_fc3_fund_breadth__xctrl_vs

__xctrl sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 10% / 13% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.50 |
| residual Sharpe after momentum and reversal | 0.32 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.53 |
| rank IC x 100 | 0.35 | 0.42 |
| IC t-stat | 4.91 | 5.35 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.53 |
| Sharpe, gross, best-net half-life | 0.24 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.32** | 0.08 | -0.00 | 0.10 |
| unsmoothed (h0) | 0.41 | 0.32 | 0.08 | -0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.08 | -0.11 | 0.01 | 0.03 | -0.16 | 0.22 | 0.01 | -0.08 | 0.14 | 0.03 | 0.01 | 0.11 | 0.06 | 0.07 | 0.15 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.41 | -0.58% | 0.78% | 6.2% |
| 2 | -0.44 | 0.31 | -0.48% | 0.58% | 4.6% |
| 5 | -0.42 | 0.26 | -0.47% | 0.51% | 4.1% |
| 10 | -0.42 | 0.22 | -0.47% | 0.47% | 3.7% |
| 20 | -0.42 | 0.18 | -0.47% | 0.43% | 3.4% |
| 40 | -0.35 | 0.21 | -0.40% | 0.39% | 3.1% |
| 60 | -0.28 | 0.24 | -0.33% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.30 | 0.29 | 0.29 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.93 | 0.98 | 1.93 | 0.98 | 0.83 | 0.29 |
| 2013 | 0.22 | 0.88 | -0.34 | 0.88 | -0.34 | 0.76 | 0.14 |
| 2014 | 0.44 | 0.69 | -0.47 | 0.69 | -0.47 | 0.25 | -0.40 |
| 2015 | 0.51 | 0.85 | -0.17 | 0.85 | -0.17 | 0.81 | 0.20 |
| 2016 | 0.31 | -0.72 | -1.69 | -0.72 | -1.69 | -0.50 | -1.06 |
| 2017 | 1.06 | 2.39 | 1.36 | 2.39 | 1.36 | 2.10 | 1.55 |
| 2018 | 0.28 | 0.32 | -0.56 | 0.32 | -0.56 | 0.19 | -0.35 |
| 2019 | -0.24 | -0.08 | -1.12 | -0.08 | -1.12 | -1.54 | -2.14 |
| 2020 | -0.21 | -2.66 | -3.50 | -2.66 | -3.50 | -2.83 | -3.32 |
| 2021 | 0.42 | 1.49 | 0.77 | 1.49 | 0.77 | 2.48 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -115% of the gross P&L (10% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.47% against 0.45%).
- Against the market: long side 0.56% a year (Sharpe 0.36), short side -0.12% (Sharpe -0.08; positive = its names lagged the market); long share 127%. Raw: long 8.43%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.18% | 0.29 | 0.29 |
| mid | 25% | 0.11% | 0.19 | 0.32 |
| high | 34% | 0.16% | 0.25 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | 0.032% | 7.0% | 1471 |
| NVAX@2004-01-02 | NVAX | 0.027% | 6.1% | 985 |
| REGN@2004-01-02 | REGN | -0.027% | -6.0% | 2517 |
| MSG@2010-02-10 |  | 0.026% | 5.8% | 2411 |
| NFLX@2004-01-02 | NFLX | -0.025% | -5.5% | 2517 |
| VRSN@2004-01-02 | VRSN | 0.024% | 5.4% | 2517 |
| QDEL@2004-01-02 | QDEL | 0.023% | 5.1% | 2473 |
| ALGN@2004-01-02 | ALGN | -0.022% | -4.8% | 2517 |
| BECN@2004-09-23 | BECN | 0.022% | 4.8% | 2517 |
| CAG@2004-01-02 | CAG | -0.021% | -4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1344% | 3.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00167 | 62.9% | 0.1048% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00052 | 172.2% | 0.0898% | 2.0% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00183 | -48.9% | 0.0896% | 2.0% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00148 | -57.8% | 0.0855% | 1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00071 | 120.1% | 0.0852% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00074 | 112.4% | -0.0832% | -1.8% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00193 | -38.6% | -0.0745% | -1.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00160 | -44.4% | 0.0711% | 1.6% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00131 | 51.3% | -0.0672% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.31 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **21,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
