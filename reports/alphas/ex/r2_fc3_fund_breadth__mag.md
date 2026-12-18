# r2_fc3_fund_breadth__mag

Magnitude composite (control for breadth): mean of the centred cross-sectional ranks of the ten underlying changes (at least 6).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -128% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 6.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 6.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.41 |
| residual Sharpe after momentum and reversal | 0.37 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.43 |
| rank IC x 100 | 0.83 | 0.85 |
| IC t-stat | 6.89 | 6.48 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.29 |
| Sharpe, gross, best-net half-life | 0.45 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.14 |
| best-net half-life | 60 | 0 |
| style R² | 0.63 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.37** | 0.41 | 0.00 | 0.60 |
| unsmoothed (h0) | 0.53 | 0.37 | 0.41 | 0.00 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.09 | 0.04 | -0.02 | -0.00 | 0.65 | -0.05 | 0.33 | 0.15 | -0.35 | -0.34 | -0.18 | -0.23 | 0.52 | 0.63 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.53 | 0.47% | 0.54% | 4.3% |
| 2 | 0.12 | 0.41 | 0.29% | 0.45% | 3.6% |
| 5 | 0.09 | 0.36 | 0.22% | 0.42% | 3.3% |
| 10 | 0.10 | 0.36 | 0.25% | 0.39% | 3.1% |
| 20 | 0.14 | 0.39 | 0.36% | 0.37% | 2.9% |
| 40 | 0.21 | 0.44 | 0.55% | 0.34% | 2.7% |
| 60 | 0.23 | 0.45 | 0.59% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.78 | 0.75 | 0.74 | 0.73 | 0.71 | 0.70 | 0.71 | 0.69 | 0.68 | 0.69 | 0.68 | 0.68 | 0.67 | 0.66 | 0.66 | 0.66 | 0.66 | 0.65 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 0.90 | 0.44 | 0.90 | 0.44 | 0.75 | 0.43 |
| 2013 | 0.76 | 0.81 | 0.24 | 0.81 | 0.24 | 0.37 | 0.00 |
| 2014 | 0.75 | 1.52 | 0.94 | 1.52 | 0.94 | 1.53 | 1.16 |
| 2015 | 1.46 | 1.07 | 0.75 | 1.07 | 0.75 | 1.11 | 0.88 |
| 2016 | 0.34 | -1.10 | -1.43 | -1.10 | -1.43 | -1.31 | -1.51 |
| 2017 | 1.87 | 2.75 | 2.41 | 2.75 | 2.41 | 1.91 | 1.71 |
| 2018 | 0.83 | 0.72 | 0.29 | 0.72 | 0.29 | 0.72 | 0.46 |
| 2019 | -0.07 | -0.71 | -1.11 | -0.71 | -1.11 | -1.09 | -1.35 |
| 2020 | 0.39 | -0.46 | -0.66 | -0.46 | -0.66 | -0.07 | -0.23 |
| 2021 | 1.07 | 1.79 | 1.45 | 1.79 | 1.45 | 1.50 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -128% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.32% against 1.27%).
- Against the market: long side 0.84% a year (Sharpe 0.46), short side 0.42% (Sharpe 0.31; positive = its names lagged the market); long share 67%. Raw: long 8.71%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.06 | 0.33 |
| mid | 65% | 0.83% | 0.78 | 0.33 |
| high | 30% | 0.37% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.086% | -6.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.046% | 3.7% | 985 |
| NVCR@2015-10-02 | NVCR | 0.044% | 3.4% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.043% | 3.4% | 2480 |
| ENPH@2012-03-30 | ENPH | 0.041% | 3.2% | 989 |
| IMGN@2004-01-02 | IMGN | 0.038% | 3.0% | 1340 |
| CLVS@2011-11-16 | CLVS | -0.038% | -3.0% | 739 |
| LE@2014-04-07 | LE | 0.036% | 2.9% | 1701 |
| WLL@2004-01-02 | WLL | 0.036% | 2.8% | 1985 |
| WTW@2004-01-02 | WW | 0.036% | 2.8% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00165 | 172.2% | 0.2845% | 2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 230.9% | 0.2810% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00175 | 134.8% | -0.2360% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00202 | 103.9% | -0.2099% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00193 | -92.8% | 0.1787% | 1.4% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00174 | 92.7% | -0.1615% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00144 | 112.2% | -0.1612% | -1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00148 | 95.1% | -0.1405% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00103 | 130.0% | 0.1342% | 1.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00144 | 92.5% | 0.1330% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.85 | 0.97 |

## Trials

Trials in this window, every evaluation counted: **59,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
