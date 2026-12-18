# r2_ma16_foreign_overnight_gap__for

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: one composite foreign factor (mean of the six countries' log returns, purged of SPY), OLS exposure, times its overnight shock, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.75 |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -2.93 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 13.9% |
| cost-model cost a year | 5.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.24 |
| residual Sharpe after momentum and reversal | 0.58 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.24 |
| rank IC x 100 | 0.19 | 0.19 |
| IC t-stat | 2.02 | 1.23 |
| P&L t-stat, gross, unsmoothed | 1.70 | 0.83 |
| Sharpe, gross, best-net half-life | 0.13 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.90 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.58** | -0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.52 | 0.58 | -0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.06 | -0.01 | 0.00 | -0.16 | 0.05 | 0.15 | 0.03 | 0.07 | 0.01 | -0.12 | -0.07 | -0.08 | -0.01 | 0.07 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.75 | 0.52 | -12.29% | 12.89% | 102.3% |
| 2 | -4.90 | 0.23 | -8.96% | 9.10% | 72.2% |
| 5 | -3.52 | -0.20 | -6.84% | 6.22% | 49.4% |
| 10 | -2.72 | -0.25 | -5.10% | 4.40% | 34.9% |
| 20 | -1.69 | 0.14 | -3.18% | 3.19% | 25.3% |
| 40 | -1.25 | 0.06 | -2.41% | 2.27% | 18.0% |
| 60 | -0.95 | 0.13 | -1.76% | 1.75% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.15 | 0.02 | -0.06 | -0.08 | -0.18 | 0.07 | 0.01 | 0.07 | 0.10 | 0.05 | -0.01 | 0.08 | -0.10 | -0.04 | 0.02 | -0.02 | 0.06 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.66 | -9.09 | 0.66 | -9.09 | -0.47 | -1.59 |
| 2013 | 0.00 | 0.98 | -9.89 | 0.98 | -9.89 | 0.14 | -1.23 |
| 2014 | -0.18 | -0.33 | -10.00 | -0.33 | -10.00 | 0.86 | -0.05 |
| 2015 | 0.26 | 0.37 | -7.54 | 0.37 | -7.54 | 2.30 | 1.06 |
| 2016 | 0.12 | 0.11 | -5.09 | 0.11 | -5.09 | -0.81 | -1.58 |
| 2017 | 0.27 | 0.22 | -7.01 | 0.22 | -7.01 | 0.24 | -1.19 |
| 2018 | 0.36 | 1.40 | -6.86 | 1.40 | -6.86 | 0.25 | -1.32 |
| 2019 | 0.88 | 1.58 | -4.45 | 1.58 | -4.45 | -0.23 | -1.82 |
| 2020 | 0.39 | 1.00 | -4.66 | 1.00 | -4.66 | 1.45 | 0.41 |
| 2021 | -0.36 | -0.92 | -8.40 | -0.92 | -8.40 | -1.40 | -2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.83% against 0.84%).
- Against the market: long side 1.05% a year (Sharpe 0.91), short side -0.20% (Sharpe -0.18; positive = its names lagged the market); long share 124%. Raw: long 8.93%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.42% | 0.52 | 0.30 |
| mid | 16% | 0.13% | 0.16 | 0.32 |
| high | 35% | 0.29% | 0.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELP@2012-03-02 | YELP | 0.035% | 4.2% | 1908 |
| ACM@2007-05-10 | ACM | -0.030% | -3.5% | 2517 |
| TSE@2014-06-12 | TSE | 0.028% | 3.3% | 1152 |
| MELI@2007-08-10 | MELI | 0.027% | 3.2% | 2517 |
| USNA@2004-01-02 | USNA | 0.025% | 3.0% | 2517 |
| JOYG@2004-01-02 |  | 0.024% | 2.8% | 1325 |
| KRA@2009-12-17 | KRA | 0.023% | 2.8% | 2475 |
| BWA@2004-01-02 | BWA | 0.023% | 2.8% | 2517 |
| AA@2004-01-02 | HWM | 0.023% | 2.7% | 2515 |
| HDI@2004-01-02 | HOG | -0.022% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 230.9% | 0.2139% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00123 | 171.6% | 0.2118% | 2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00139 | 121.7% | -0.1694% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00087 | 134.8% | -0.1170% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00055 | 193.5% | -0.1063% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00105 | 92.7% | -0.0974% | -1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00139 | 69.2% | -0.0964% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00056 | 172.2% | 0.0956% | 1.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00154 | -61.3% | 0.0943% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00100 | 89.7% | 0.0898% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.17 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **33,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
