# r2_pa25_cluster_rel_rev__1530_p3

(b) with the partial day t against the top 3 residual-correlation peers.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.21 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.64 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 0.89% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.06 |
| residual Sharpe after momentum and reversal | 1.21 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.10 |
| rank IC x 100 | 0.35 | 0.35 |
| IC t-stat | 3.04 | 2.76 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.84 |
| Sharpe, gross, best-net half-life | 0.88 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.21** | 0.00 | 0.61 | 0.74 |
| unsmoothed (h0) | 1.29 | 1.21 | 0.00 | 0.61 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.01 | -0.12 | 0.07 | 0.24 | -0.41 | -0.57 | -0.11 | -0.34 | 0.20 | 0.31 | 0.19 | 0.23 | -0.08 | 0.64 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 1.29 | -4.35% | 7.53% | 59.7% |
| 2 | -0.50 | 1.16 | -1.34% | 4.23% | 33.6% |
| 5 | -0.09 | 1.15 | -0.23% | 3.04% | 24.1% |
| 10 | 0.14 | 1.09 | 0.37% | 2.29% | 18.2% |
| 20 | 0.17 | 0.88 | 0.47% | 1.70% | 13.5% |
| 40 | 0.09 | 0.61 | 0.26% | 1.28% | 10.2% |
| 60 | 0.01 | 0.45 | 0.04% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.02 | 0.01 | 0.01 | -0.02 | -0.05 | -0.09 | -0.01 | 0.01 | 0.03 | 0.07 | 0.07 | 0.06 | 0.04 | 0.00 | -0.02 | 0.02 | -0.09 | -0.14 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.67 | -3.48 | 2.67 | -3.48 | 3.38 | 2.34 |
| 2013 | 0.61 | 3.08 | -4.53 | 3.08 | -4.53 | 0.33 | -0.94 |
| 2014 | 0.41 | 0.73 | -3.95 | 0.73 | -3.95 | -0.55 | -1.41 |
| 2015 | 0.50 | 1.65 | -3.24 | 1.65 | -3.24 | -0.77 | -1.56 |
| 2016 | 0.12 | 0.97 | -3.76 | 0.97 | -3.76 | 2.57 | 1.55 |
| 2017 | 0.42 | 1.44 | -5.04 | 1.44 | -5.04 | 0.58 | -0.56 |
| 2018 | 0.29 | 2.38 | -2.98 | 2.38 | -2.98 | -0.24 | -1.27 |
| 2019 | -0.21 | -0.45 | -5.38 | -0.45 | -5.38 | 1.57 | 0.62 |
| 2020 | 0.87 | 2.29 | 1.07 | 2.29 | 1.07 | 1.60 | 1.25 |
| 2021 | 0.03 | 0.87 | -1.58 | 0.87 | -1.58 | 0.70 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.42% against 3.43%).
- Against the market: long side 1.68% a year (Sharpe 1.20), short side 1.75% (Sharpe 1.30; positive = its names lagged the market); long share 49%. Raw: long 9.56%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.56% | 1.37 | 0.32 |
| mid | 35% | 1.20% | 1.06 | 0.34 |
| high | 20% | 0.67% | 0.72 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.037% | 1.1% | 1501 |
| GCO@2004-01-02 | GCO | 0.035% | 1.0% | 2496 |
| ICPT@2012-10-11 | ICPT | -0.032% | -0.9% | 2007 |
| WYNw@2006-07-19 | TNL | 0.029% | 0.8% | 2511 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.8% | 1695 |
| CWEI@2004-01-02 |  | -0.025% | -0.7% | 1336 |
| PCYC@2004-01-02 | PCYC | -0.024% | -0.7% | 810 |
| ITRI@2004-01-02 | ITRI | 0.023% | 0.7% | 2515 |
| LZB@2004-01-02 | LZB | 0.023% | 0.7% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.022% | -0.7% | 1422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1625% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00054 | 281.1% | -0.1527% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1280% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1254% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00100 | 121.7% | 0.1222% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1176% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1167% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00108 | 99.8% | 0.1075% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00110 | 95.2% | -0.1047% | -0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00053 | 193.5% | 0.1021% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.32 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **47,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
