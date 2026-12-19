# r2_fc31_cfo_resid_10q__quiet120_h5

__h5 where fewer than 120 universe names' 10-Qs became usable on the name's own first session (below the median day).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.76** |
| Sharpe, gross, unsmoothed | 1.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.74 / 1.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.79 / 1.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 18% / 19% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 3.19 |
| IC t-stat (Newey-West, 10 lags) | 6.91 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0253 / 7.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -3.31 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 20.0% |
| cost-model cost a year | 13.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.37% / 1.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.76 | 1.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.76 | 1.13 |
| residual Sharpe after momentum and reversal | 1.74 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.79 | 1.18 |
| rank IC x 100 | 0.42 | 0.37 |
| IC t-stat | 6.91 | 5.82 |
| P&L t-stat, gross, unsmoothed | 5.38 | 3.79 |
| Sharpe, gross, best-net half-life | 1.40 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.15 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.76 | **1.74** | 0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.76 | 1.74 | 0.03 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.03 | -0.03 | -0.02 | -0.02 | 0.05 | -0.06 | -0.01 | 0.04 | -0.07 | -0.06 | -0.04 | -0.06 | 0.08 | 0.03 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 1.76 | 1.10% | 4.26% | 33.8% |
| 2 | 0.39 | 1.40 | 1.02% | 2.52% | 20.0% |
| 5 | -0.11 | 0.91 | -0.19% | 1.68% | 13.3% |
| 10 | -0.41 | 0.51 | -0.65% | 1.26% | 10.0% |
| 20 | -0.14 | 0.42 | -0.21% | 0.60% | 4.8% |
| 40 | -0.22 | 0.24 | -0.32% | 0.43% | 3.4% |
| 60 | -0.18 | 0.24 | -0.28% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.23 | 0.19 | 0.19 | 0.03 | 0.09 | 0.12 | 0.13 | 0.10 | 0.08 | 0.06 | -0.02 | 0.04 | -0.02 | 0.02 | -0.07 | 0.01 | 0.04 | -0.08 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 1.75 | 0.25 | 1.75 | 0.25 | 0.91 | 0.06 |
| 2013 | 0.48 | 2.31 | 0.24 | 2.31 | 0.24 | 1.29 | -0.27 |
| 2014 | 0.10 | 1.46 | -0.59 | 1.46 | -0.59 | 1.19 | -0.40 |
| 2015 | 0.51 | 3.02 | 1.25 | 3.02 | 1.25 | 1.20 | -0.12 |
| 2016 | 0.64 | 2.59 | 1.27 | 2.59 | 1.27 | 3.22 | 2.10 |
| 2017 | 0.62 | 2.18 | 0.31 | 2.18 | 0.31 | 1.72 | 0.51 |
| 2018 | 0.70 | 2.02 | 0.69 | 2.02 | 0.69 | 2.26 | 1.17 |
| 2019 | 0.28 | 0.42 | -1.20 | 0.42 | -1.20 | -0.18 | -1.28 |
| 2020 | 0.24 | 1.69 | 0.80 | 1.69 | 0.80 | 1.60 | 1.00 |
| 2021 | 0.20 | 1.26 | -0.15 | 1.26 | -0.15 | 1.14 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.76

- Top 1% of name-days: 39% of the gross P&L (18% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.79 (return a year 5.43% against 5.47%).
- Against the market: long side 3.20% a year (Sharpe 1.20), short side 2.26% (Sharpe 0.89; positive = its names lagged the market); long share 59%. Raw: long 4.49%, short 0.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 3.12% | 1.36 | 0.12 |
| mid | 21% | 1.15% | 0.54 | 0.13 |
| high | 22% | 1.21% | 0.73 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYGN@2004-01-02 | MYGN | 0.196% | 3.6% | 60 |
| ZIXI@2004-01-02 | ZIXI | 0.189% | 3.4% | 5 |
| CTRN@2005-05-18 | CTRN | 0.181% | 3.3% | 87 |
| KMRT@2004-01-02 | SHLD | 0.169% | 3.1% | 40 |
| DOMO@2018-06-29 | DOMO | 0.162% | 3.0% | 14 |
| LORL@2005-12-08 | LORL | 0.160% | 2.9% | 37 |
| FRAN@2011-07-22 | FRAN | -0.154% | -2.8% | 68 |
| DDS@2004-01-02 | DDS | 0.151% | 2.8% | 117 |
| JWN@2004-01-02 | JWN | 0.143% | 2.6% | 119 |
| CAP@2007-05-16 | CAI | -0.141% | -2.6% | 30 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.03588 | 51.3% | 1.8398% | 3.4% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04804 | -32.2% | 1.5486% | 2.8% |  |
| 2020-08-17 | MYGN@2004-01-02 | MYGN | 0.09172 | 16.5% | 1.5142% | 2.8% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02980 | 46.8% | -1.3957% | -2.6% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04216 | -29.9% | -1.2599% | -2.3% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04734 | -26.2% | 1.2404% | 2.3% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.05184 | 23.6% | -1.2246% | -2.2% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.04811 | -20.7% | 0.9954% | 1.8% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.06238 | -15.5% | 0.9676% | 1.8% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04570 | 20.8% | 0.9522% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.28 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **75,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
