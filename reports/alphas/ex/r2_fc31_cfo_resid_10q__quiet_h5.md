# r2_fc31_cfo_resid_10q__quiet_h5

__h5 where fewer than 40 universe names' 10-Qs became usable on the name's own first session (quiet).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.28 / 1.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.34 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / 27% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 2.34 |
| IC t-stat (Newey-West, 10 lags) | 4.28 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0197 / 3.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.00 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -3.32 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 17.7% |
| cost-model cost a year | 18.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.05% / 1.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.30 | 0.86 |
| residual Sharpe after momentum and reversal | 1.28 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 0.91 |
| rank IC x 100 | 0.31 | 0.26 |
| IC t-stat | 4.28 | 3.62 |
| P&L t-stat, gross, unsmoothed | 4.00 | 2.77 |
| Sharpe, gross, best-net half-life | 1.12 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.12 |
| best-net half-life | 2 | 0 |
| style R² | 0.03 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.30 | **1.28** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.30 | 1.28 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | 0.03 | -0.04 | -0.02 | -0.02 | 0.04 | -0.04 | -0.01 | 0.07 | -0.08 | -0.06 | -0.05 | -0.03 | 0.07 | 0.03 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 1.30 | 0.88% | 3.26% | 25.9% |
| 2 | 0.44 | 1.12 | 1.51% | 2.23% | 17.7% |
| 5 | 0.20 | 0.80 | 0.57% | 1.50% | 11.9% |
| 10 | -0.10 | 0.42 | -0.27% | 1.16% | 9.2% |
| 20 | -0.32 | -0.02 | -0.83% | 0.54% | 4.3% |
| 40 | -0.20 | 0.05 | -0.57% | 0.46% | 3.7% |
| 60 | -0.21 | 0.02 | -0.62% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.22 | 0.11 | 0.21 | 0.07 | 0.10 | 0.09 | 0.09 | 0.14 | 0.16 | 0.07 | -0.06 | 0.02 | 0.04 | -0.06 | -0.17 | -0.07 | 0.01 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | -0.40 | -1.22 | -0.40 | -1.22 | 1.25 | 0.71 |
| 2013 | 0.47 | 2.27 | 0.64 | 2.27 | 0.64 | 0.39 | -0.68 |
| 2014 | 0.17 | 0.81 | -0.60 | 0.81 | -0.60 | 0.57 | -0.52 |
| 2015 | 0.28 | 1.79 | 0.42 | 1.79 | 0.42 | 1.03 | 0.01 |
| 2016 | 0.54 | 2.60 | 1.54 | 2.60 | 1.54 | 3.25 | 2.57 |
| 2017 | 0.19 | 1.53 | 0.05 | 1.53 | 0.05 | 2.05 | 1.11 |
| 2018 | 0.61 | 0.95 | 0.01 | 0.95 | 0.01 | 0.92 | 0.30 |
| 2019 | 0.40 | 0.38 | -0.80 | 0.38 | -0.80 | -0.43 | -1.25 |
| 2020 | 0.13 | 1.72 | 1.01 | 1.72 | 1.01 | 0.89 | 0.45 |
| 2021 | 0.29 | 1.01 | 0.07 | 1.01 | 0.07 | 1.60 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.30

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 4.23% against 4.21%).
- Against the market: long side 1.95% a year (Sharpe 0.72), short side 2.25% (Sharpe 0.87; positive = its names lagged the market); long share 47%. Raw: long 2.52%, short 1.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.86% | 1.22 | 0.08 |
| mid | 25% | 1.07% | 0.47 | 0.09 |
| high | 7% | 0.28% | 0.16 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYGN@2004-01-02 | MYGN | 0.227% | 5.4% | 38 |
| MDR@2004-01-02 | MDR | 0.197% | 4.7% | 18 |
| ZIXI@2004-01-02 | ZIXI | 0.189% | 4.5% | 5 |
| CTRN@2005-05-18 | CTRN | 0.181% | 4.3% | 87 |
| KMRT@2004-01-02 | SHLD | 0.170% | 4.0% | 39 |
| DOMO@2018-06-29 | DOMO | 0.162% | 3.8% | 14 |
| LORL@2005-12-08 | LORL | 0.161% | 3.8% | 27 |
| PI@2016-07-21 | PI | 0.157% | 3.7% | 11 |
| FRAN@2011-07-22 | FRAN | -0.154% | -3.7% | 68 |
| AIMC@2006-12-15 | AIMC | -0.154% | -3.7% | 29 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.03588 | 51.3% | 1.8398% | 4.4% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04804 | -32.2% | 1.5486% | 3.7% |  |
| 2020-08-17 | MYGN@2004-01-02 | MYGN | 0.09172 | 16.5% | 1.5142% | 3.6% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02980 | 46.8% | -1.3957% | -3.3% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04216 | -29.9% | -1.2599% | -3.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.02012 | -61.9% | -1.2462% | -3.0% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04734 | -26.2% | 1.2404% | 2.9% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.05184 | 23.6% | -1.2246% | -2.9% |  |
| 2018-11-01 | PI@2016-07-21 | PI | 0.11270 | 10.8% | 1.2132% | 2.9% |  |
| 2014-11-04 | BAS@2005-12-09 | BAS | 0.10505 | -11.0% | -1.1606% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.38 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **75,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
