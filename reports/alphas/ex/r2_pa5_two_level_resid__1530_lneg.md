# r2_pa5_two_level_resid__1530_lneg

__1530 with lambda -0.5 (fade both parts, partial day t included).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.33 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 13.3% |
| cost-model cost a year | 3.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.34% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.13 |
| residual Sharpe after momentum and reversal | 1.13 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.18 |
| rank IC x 100 | 0.36 | 0.37 |
| IC t-stat | 2.70 | 2.63 |
| P&L t-stat, gross, unsmoothed | 3.16 | 2.86 |
| Sharpe, gross, best-net half-life | 1.03 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.13** | 0.00 | 0.63 | 0.68 |
| unsmoothed (h0) | 1.29 | 1.13 | 0.00 | 0.63 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | -0.02 | -0.10 | 0.08 | 0.26 | -0.42 | -0.55 | -0.09 | -0.31 | 0.20 | 0.31 | 0.20 | 0.22 | -0.08 | 0.62 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 1.29 | -4.15% | 7.55% | 60.0% |
| 2 | -0.30 | 1.25 | -0.85% | 4.21% | 33.5% |
| 5 | 0.12 | 1.23 | 0.36% | 3.02% | 24.0% |
| 10 | 0.36 | 1.21 | 1.08% | 2.28% | 18.1% |
| 20 | 0.39 | 1.03 | 1.17% | 1.68% | 13.3% |
| 40 | 0.26 | 0.74 | 0.82% | 1.27% | 10.1% |
| 60 | 0.15 | 0.56 | 0.50% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.04 | 0.04 | 0.08 | 0.03 | -0.01 | -0.03 | 0.05 | 0.07 | 0.10 | 0.06 | 0.03 | 0.01 | -0.02 | -0.05 | -0.06 | -0.00 | -0.09 | -0.18 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.98 | -3.60 | 1.98 | -3.60 | 2.26 | 1.36 |
| 2013 | 0.19 | 1.50 | -5.11 | 1.50 | -5.11 | 0.62 | -0.49 |
| 2014 | 0.34 | 1.26 | -3.71 | 1.26 | -3.71 | 0.84 | -0.23 |
| 2015 | 0.39 | 1.32 | -3.34 | 1.32 | -3.34 | -0.34 | -1.11 |
| 2016 | 0.17 | 1.38 | -2.63 | 1.38 | -2.63 | 2.20 | 1.28 |
| 2017 | 0.75 | 2.03 | -4.35 | 2.03 | -4.35 | 0.69 | -0.36 |
| 2018 | 0.46 | 2.52 | -2.31 | 2.52 | -2.31 | -0.28 | -1.11 |
| 2019 | 0.01 | 0.39 | -4.41 | 0.39 | -4.41 | 1.49 | 0.63 |
| 2020 | 0.89 | 2.15 | 1.01 | 2.15 | 1.01 | 1.58 | 1.28 |
| 2021 | 0.11 | 0.83 | -1.55 | 0.83 | -1.55 | 1.63 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 3.62% against 3.65%).
- Against the market: long side 1.86% a year (Sharpe 1.22), short side 1.79% (Sharpe 1.24; positive = its names lagged the market); long share 51%. Raw: long 9.75%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.33% | 1.20 | 0.32 |
| mid | 37% | 1.36% | 1.08 | 0.34 |
| high | 26% | 0.97% | 0.83 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.042% | 1.1% | 2501 |
| CWEI@2004-01-02 |  | -0.039% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.035% | 1.0% | 2452 |
| CSTM@2013-05-23 | CSTM | 0.032% | 0.9% | 1487 |
| TGTX@2013-05-30 | TGTX | -0.030% | -0.8% | 1232 |
| SGMS@2004-01-02 | SGMS | -0.029% | -0.8% | 2517 |
| WTW@2004-01-02 | WW | -0.029% | -0.8% | 2246 |
| PETS@2004-01-23 | PETS | 0.026% | 0.7% | 2460 |
| EBIX@2004-01-02 | EBIX | -0.024% | -0.7% | 2492 |
| ZAGG@2009-11-10 | ZAGG | 0.024% | 0.7% | 900 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1763% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1443% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1406% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1272% | 0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1258% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00121 | 99.8% | 0.1206% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1186% | 0.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00106 | 108.3% | 0.1145% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00114 | 89.7% | -0.1020% | -0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00106 | 96.0% | -0.1019% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.25 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **10,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
