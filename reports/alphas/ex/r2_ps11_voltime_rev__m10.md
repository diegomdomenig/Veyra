# r2_ps11_voltime_rev__m10

PS11 main with m = 10 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 13.0% |
| cost-model cost a year | 3.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 1.02% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.57 |
| residual Sharpe after momentum and reversal | 0.32 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.60 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.10 | 0.20 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.59 |
| Sharpe, gross, best-net half-life | 0.68 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.52 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.32** | -0.03 | 0.84 | 0.82 |
| unsmoothed (h0) | 0.80 | 0.32 | -0.03 | 0.84 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | 0.06 | -0.14 | 0.06 | 0.26 | -0.31 | -0.52 | -0.10 | -0.27 | 0.16 | 0.28 | 0.18 | 0.08 | -0.05 | 0.52 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.80 | -2.59% | 5.11% | 40.6% |
| 2 | -0.18 | 0.73 | -0.62% | 2.84% | 22.5% |
| 5 | 0.04 | 0.72 | 0.14% | 2.10% | 16.7% |
| 10 | 0.15 | 0.68 | 0.53% | 1.63% | 13.0% |
| 20 | 0.08 | 0.48 | 0.30% | 1.25% | 9.9% |
| 40 | -0.08 | 0.21 | -0.34% | 0.96% | 7.6% |
| 60 | -0.18 | 0.07 | -0.78% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | -0.00 | -0.06 | -0.03 | -0.01 | -0.03 | -0.03 | -0.04 | 0.03 | 0.05 | -0.01 | -0.05 | -0.13 | -0.09 | -0.02 | -0.04 | -0.05 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.64 | -1.71 | 1.64 | -1.71 | 1.85 | 0.97 |
| 2013 | 0.03 | 1.12 | -2.76 | 1.12 | -2.76 | -0.32 | -1.36 |
| 2014 | -0.35 | -0.85 | -3.17 | -0.85 | -3.17 | -0.79 | -1.47 |
| 2015 | -0.28 | 0.05 | -2.07 | 0.05 | -2.07 | -0.62 | -1.22 |
| 2016 | 0.07 | 0.42 | -1.93 | 0.42 | -1.93 | 1.84 | 1.12 |
| 2017 | 0.52 | 1.17 | -1.77 | 1.17 | -1.77 | 0.98 | 0.07 |
| 2018 | 0.22 | 1.81 | -0.98 | 1.81 | -0.98 | 0.06 | -0.72 |
| 2019 | -0.12 | 0.61 | -1.75 | 0.61 | -1.75 | 2.03 | 1.32 |
| 2020 | 0.28 | 1.81 | 1.14 | 1.81 | 1.14 | 0.86 | 0.61 |
| 2021 | -0.15 | 0.57 | -0.76 | 0.57 | -0.76 | 1.46 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.80% against 2.78%).
- Against the market: long side 1.43% a year (Sharpe 0.77), short side 1.34% (Sharpe 0.79; positive = its names lagged the market); long share 52%. Raw: long 9.29%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.41% | 0.33 | 0.33 |
| mid | 46% | 1.28% | 0.93 | 0.34 |
| high | 39% | 1.08% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | 0.030% | 1.1% | 650 |
| CLF@2004-01-02 | CLF | -0.026% | -0.9% | 2223 |
| PLCE@2004-01-02 | PLCE | -0.025% | -0.9% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.9% | 2517 |
| VECO@2004-01-02 | VECO | 0.025% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 0.9% | 2054 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.9% | 901 |
| GME@2004-01-02 | GME | -0.024% | -0.9% | 2285 |
| CSTM@2013-05-23 | CSTM | 0.024% | 0.9% | 1702 |
| FATE@2013-10-01 | FATE | 0.023% | 0.8% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00077 | 281.1% | -0.2161% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1473% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1188% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1127% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00056 | 199.7% | -0.1114% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00098 | 108.0% | -0.1063% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00106 | 95.1% | -0.1008% | -0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00117 | -84.5% | 0.0992% | 0.4% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00094 | 99.8% | 0.0934% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00073 | 124.5% | 0.0909% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | 0.06 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **3,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
