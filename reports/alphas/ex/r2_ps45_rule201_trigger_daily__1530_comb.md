# r2_ps45_rule201_trigger_daily__1530_comb

__1530 plus the after-expiry leg (-1 on names triggered on day t-1 and not again by 15:30 of t).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 56% / 3% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -2.30 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0047 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -2.06 |
| annual return, net of 5 bps | -1.61% |
| daily turnover | 11.2% |
| cost-model cost a year | 9.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 0.32% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.90 |
| residual Sharpe after momentum and reversal | 0.95 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 1.05 |
| rank IC x 100 | -0.51 | -0.06 |
| IC t-stat | -2.30 | -0.36 |
| P&L t-stat, gross, unsmoothed | 2.84 | 2.76 |
| Sharpe, gross, best-net half-life | 0.01 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.95** | -0.01 | -0.12 | 0.00 |
| unsmoothed (h0) | 0.90 | 0.95 | -0.01 | -0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.25 | -0.32 | 0.06 | 0.04 | -0.24 | 0.01 | 0.03 | 0.01 | 0.18 | -0.05 | -0.05 | 0.15 | 0.06 | -0.02 | 0.18 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 0.90 | -13.59% | 20.30% | 161.1% |
| 2 | -1.89 | -0.24 | -9.55% | 8.09% | 64.2% |
| 5 | -1.33 | -0.25 | -5.78% | 4.46% | 35.4% |
| 10 | -0.87 | -0.12 | -3.65% | 2.88% | 22.9% |
| 20 | -0.57 | -0.04 | -2.41% | 2.00% | 15.9% |
| 40 | -0.40 | 0.01 | -1.76% | 1.55% | 12.3% |
| 60 | -0.35 | 0.01 | -1.61% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.29 | -0.16 | -0.49 | -0.38 | -0.59 | -0.59 | -0.68 | -0.47 | -0.44 | -0.55 | -0.69 | -0.43 | -0.44 | -0.56 | -0.63 | -0.52 | -0.67 | -0.47 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.48 | 0.17 | -2.61 | 0.17 | -2.61 | -0.99 | -1.14 |
| 2013 | -0.27 | 0.51 | -2.23 | 0.51 | -2.23 | 0.31 | -0.18 |
| 2014 | -1.85 | 1.85 | -0.82 | 1.85 | -0.82 | 0.46 | 0.09 |
| 2015 | -0.63 | 2.16 | -0.71 | 2.16 | -0.71 | 0.66 | 0.24 |
| 2016 | 1.64 | 0.62 | -1.98 | 0.62 | -1.98 | 0.13 | -0.30 |
| 2017 | -0.41 | 1.85 | -0.84 | 1.85 | -0.84 | -0.49 | -1.05 |
| 2018 | -0.47 | 1.31 | -2.09 | 1.31 | -2.09 | -0.03 | -0.59 |
| 2019 | 0.17 | 0.93 | -1.59 | 0.93 | -1.59 | 0.63 | 0.13 |
| 2020 | -0.21 | -0.99 | -3.77 | -0.99 | -3.77 | -0.07 | -0.64 |
| 2021 | -1.61 | 0.77 | -1.34 | 0.77 | -1.34 | 0.51 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 70% of the gross P&L (56% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 7.34% against 6.95%).
- Against the market: long side -5.54% a year (Sharpe -0.91), short side 12.50% (Sharpe 1.56; positive = its names lagged the market); long share -80%. Raw: long 2.01%, short 4.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 1.31% | 0.28 | 0.35 |
| mid | 52% | 3.61% | 0.74 | 0.35 |
| high | 29% | 2.03% | 0.50 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.841% | -12.1% | 2314 |
| BBIO@2019-06-27 | BBIO | 0.560% | 8.1% | 293 |
| MGNX@2013-10-10 | MGNX | -0.492% | -7.1% | 1739 |
| APPY@2007-08-28 | RIOT | 0.440% | 6.3% | 439 |
| MNKD@2004-07-28 | MNKD | 0.319% | 4.6% | 459 |
| ITEK@2015-02-18 | RCKT | -0.315% | -4.5% | 469 |
| MDXG@2013-04-25 | MDXG | -0.286% | -4.1% | 945 |
| CARA@2014-01-31 | CARA | 0.285% | 4.1% | 1381 |
| CLVS@2011-11-16 | CLVS | 0.261% | 3.8% | 1903 |
| NVAX@2004-01-02 | NVAX | 0.261% | 3.8% | 981 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.07366 | 73.9% | -5.4398% | -7.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.06809 | -72.0% | 4.9017% | 7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01733 | 199.7% | -3.4618% | -5.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.03757 | 83.4% | -3.1328% | -4.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02320 | 130.4% | -3.0261% | -4.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.02290 | 109.7% | -2.5116% | -3.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03243 | 74.1% | 2.4044% | 3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.02488 | 96.0% | -2.3876% | -3.4% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.03710 | -45.4% | 1.6861% | 2.4% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | -0.04900 | -34.2% | 1.6776% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.48 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **46,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
