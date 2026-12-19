# r2_fc34_tenq_news_composite__z_h5

__h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.37 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.42 / 1.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 21% / 12% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 3.33 |
| IC t-stat (Newey-West, 10 lags) | 6.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0173 / 5.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.03 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.21 |
| residual Sharpe after momentum and reversal | 1.37 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.24 |
| rank IC x 100 | 0.46 | 0.44 |
| IC t-stat | 6.36 | 5.92 |
| P&L t-stat, gross, unsmoothed | 4.03 | 3.54 |
| Sharpe, gross, best-net half-life | 0.76 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.33 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.37** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.39 | 1.37 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.07 | 0.01 | -0.02 | -0.03 | -0.00 | 0.10 | -0.21 | 0.03 | 0.06 | 0.03 | 0.07 | 0.07 | 0.06 | 0.08 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 1.39 | -0.61% | 4.23% | 33.6% |
| 2 | -0.07 | 1.07 | -0.16% | 2.53% | 20.1% |
| 5 | -0.16 | 0.92 | -0.29% | 1.77% | 14.1% |
| 10 | -0.20 | 0.86 | -0.32% | 1.51% | 12.0% |
| 20 | 0.13 | 0.72 | 0.20% | 0.63% | 5.0% |
| 40 | 0.33 | 0.76 | 0.51% | 0.42% | 3.3% |
| 60 | 0.31 | 0.71 | 0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.21 | 0.23 | 0.18 | 0.12 | 0.17 | 0.18 | 0.07 | 0.07 | 0.07 | 0.07 | 0.05 | 0.09 | 0.09 | -0.03 | -0.08 | -0.05 | 0.03 | -0.05 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.34 | -1.66 | 0.34 | -1.66 | 2.38 | 2.02 |
| 2013 | 0.31 | 1.02 | -0.87 | 1.02 | -0.87 | 1.34 | 0.82 |
| 2014 | 0.38 | 1.09 | -0.66 | 1.09 | -0.66 | 1.90 | 1.37 |
| 2015 | 0.36 | 2.04 | 0.29 | 2.04 | 0.29 | 2.37 | 1.89 |
| 2016 | 0.45 | 1.63 | -0.10 | 1.63 | -0.10 | 0.47 | -0.03 |
| 2017 | 0.84 | 3.46 | 1.44 | 3.46 | 1.44 | 0.50 | 0.05 |
| 2018 | 0.74 | 3.39 | 1.83 | 3.39 | 1.83 | 0.75 | 0.31 |
| 2019 | 0.58 | 1.17 | -0.76 | 1.17 | -0.76 | -0.17 | -0.62 |
| 2020 | 0.25 | -0.92 | -1.94 | -0.92 | -1.94 | -2.41 | -2.79 |
| 2021 | 0.48 | 2.47 | 0.61 | 2.47 | 0.61 | 1.59 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 15% of the gross P&L (21% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 3.73% against 3.72%).
- Against the market: long side 3.07% a year (Sharpe 1.44), short side 0.66% (Sharpe 0.28; positive = its names lagged the market); long share 82%. Raw: long 4.41%, short -0.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 2.59% | 1.39 | 0.11 |
| mid | 7% | 0.27% | 0.15 | 0.12 |
| high | 23% | 0.86% | 0.61 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.272% | 7.3% | 64 |
| OMER@2009-10-08 | OMER | 0.166% | 4.5% | 133 |
| ICHR@2016-12-09 | ICHR | 0.162% | 4.4% | 54 |
| EXPR@2010-05-13 | EXPR | -0.156% | -4.2% | 54 |
| REVG@2017-01-27 | REVG | -0.141% | -3.8% | 27 |
| CLB@2004-01-02 | CLB | -0.139% | -3.7% | 145 |
| MIK@2014-06-27 | MIK | 0.137% | 3.7% | 53 |
| ENTA@2013-03-21 | ENTA | 0.127% | 3.4% | 107 |
| JWN@2004-01-02 | JWN | 0.125% | 3.4% | 90 |
| LE@2014-04-07 | LE | -0.124% | -3.3% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.09741 | 21.4% | -2.0848% | -5.6% |  |
| 2020-03-12 | COHU@2004-01-02 | COHU | 0.08077 | -16.5% | -1.3361% | -3.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01665 | 72.0% | 1.1993% | 3.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02318 | 46.8% | -1.0857% | -2.9% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | -0.04250 | 22.9% | -0.9743% | -2.6% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.05379 | 16.4% | -0.8833% | -2.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00908 | 95.9% | -0.8708% | -2.3% |  |
| 2020-03-12 | ICHR@2016-12-09 | ICHR | -0.07272 | -11.7% | 0.8524% | 2.3% |  |
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.08786 | -9.2% | 0.8066% | 2.2% |  |
| 2019-09-09 | MIK@2014-06-27 | MIK | 0.04597 | 16.5% | 0.7583% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.32 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **83,365**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
