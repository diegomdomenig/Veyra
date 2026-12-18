# r2_ps56_rev_gate_ac_lag__1530_rnow

__1530 with rho_1 read at 15:30 (adds the partial pair of t).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 5.71 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 5.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.81 |
| Sharpe, net, traded one session later | -1.48 |
| Sharpe, net of the cost model ($100M) | -3.86 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.82 |
| residual Sharpe after momentum and reversal | 1.17 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.85 |
| rank IC x 100 | 0.27 | 0.31 |
| IC t-stat | 5.71 | 5.68 |
| P&L t-stat, gross, unsmoothed | 3.23 | 3.57 |
| Sharpe, gross, best-net half-life | 0.31 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 | -1.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **1.17** | -0.02 | -0.15 | 0.13 |
| unsmoothed (h0) | 0.79 | 1.17 | -0.02 | -0.15 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.11 | -0.04 | 0.08 | -0.03 | -0.10 | 0.00 | 0.22 | -0.00 | 0.04 | -0.04 | -0.06 | -0.07 | -0.07 | 0.00 | 0.08 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.81 | 0.79 | -14.86% | 15.81% | 125.5% |
| 2 | -6.09 | 0.15 | -10.31% | 10.32% | 81.9% |
| 5 | -4.76 | -0.07 | -7.47% | 7.11% | 56.4% |
| 10 | -3.58 | -0.02 | -5.45% | 5.17% | 41.0% |
| 20 | -2.45 | 0.14 | -3.76% | 3.73% | 29.6% |
| 40 | -1.58 | 0.28 | -2.52% | 2.72% | 21.6% |
| 60 | -1.22 | 0.31 | -2.03% | 2.31% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | -0.06 | -0.07 | -0.03 | -0.06 | -0.09 | 0.06 | -0.03 | 0.05 | -0.05 | 0.00 | -0.09 | 0.03 | 0.01 | 0.04 | -0.02 | -0.01 | 0.03 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.88 | -17.50 | 0.88 | -17.50 | 2.22 | 0.39 |
| 2013 | 0.53 | 3.39 | -16.46 | 3.39 | -16.46 | 0.88 | -1.51 |
| 2014 | 0.20 | 1.87 | -15.18 | 1.87 | -15.18 | 1.47 | 0.09 |
| 2015 | 0.25 | 1.98 | -15.37 | 1.98 | -15.37 | 0.73 | -1.05 |
| 2016 | 0.23 | 0.70 | -13.36 | 0.70 | -13.36 | 0.15 | -1.79 |
| 2017 | 0.11 | -0.56 | -19.96 | -0.56 | -19.96 | 0.19 | -1.86 |
| 2018 | 0.12 | 0.72 | -15.65 | 0.72 | -15.65 | 1.92 | -0.23 |
| 2019 | 0.48 | 2.70 | -13.68 | 2.70 | -13.68 | -0.70 | -2.13 |
| 2020 | 0.18 | -0.08 | -4.38 | -0.08 | -4.38 | -0.04 | -0.96 |
| 2021 | 0.26 | 1.09 | -10.48 | 1.09 | -10.48 | -2.06 | -3.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.11% against 1.20%).
- Against the market: long side 0.33% a year (Sharpe 0.42), short side 0.87% (Sharpe 0.99; positive = its names lagged the market); long share 27%. Raw: long 8.21%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.99% | 1.28 | 0.33 |
| mid | 28% | 0.33% | 0.40 | 0.33 |
| high | -10% | -0.12% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.037% | 3.1% | 1383 |
| NLNK@2011-11-11 | NLNK | 0.035% | 2.9% | 1049 |
| AVII@2004-01-02 | SRPT | 0.031% | 2.6% | 2327 |
| PETD@2004-01-02 | PDCE | 0.030% | 2.5% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.030% | 2.5% | 1742 |
| SWIR@2004-01-02 | SWIR | -0.029% | -2.4% | 1870 |
| PENN@2004-01-02 | PENN | 0.028% | 2.3% | 2517 |
| OVAS@2013-04-30 | OVAS | 0.026% | 2.1% | 463 |
| SCL@2004-01-02 | SCL | 0.025% | 2.1% | 2517 |
| HLF@2004-12-16 | HLF | 0.025% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00073 | 281.1% | 0.2056% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1828% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1625% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1578% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00076 | 199.7% | 0.1524% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1292% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1234% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1195% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1144% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1089% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.29 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **66,551**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
