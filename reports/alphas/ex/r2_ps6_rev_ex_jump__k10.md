# r2_ps6_rev_ex_jump__k10

PS6 main over the last 10 days.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.89% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.53 |
| residual Sharpe after momentum and reversal | 0.31 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.55 |
| rank IC x 100 | 0.00 | 0.02 |
| IC t-stat | 0.01 | 0.13 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.61 |
| Sharpe, gross, best-net half-life | 0.67 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.42 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.31** | -0.02 | 0.66 | 0.69 |
| unsmoothed (h0) | 0.79 | 0.31 | -0.02 | 0.66 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | 0.03 | -0.13 | 0.06 | 0.21 | -0.28 | -0.48 | -0.11 | -0.24 | 0.15 | 0.25 | 0.18 | 0.07 | -0.06 | 0.42 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.79 | -2.98% | 5.06% | 40.2% |
| 2 | -0.25 | 0.78 | -0.71% | 2.65% | 21.0% |
| 5 | -0.05 | 0.75 | -0.15% | 1.98% | 15.7% |
| 10 | 0.03 | 0.67 | 0.10% | 1.53% | 12.2% |
| 20 | -0.01 | 0.48 | -0.02% | 1.17% | 9.3% |
| 40 | -0.11 | 0.25 | -0.36% | 0.89% | 7.1% |
| 60 | -0.19 | 0.13 | -0.61% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.04 | 0.04 | 0.02 | 0.05 | 0.03 | 0.03 | 0.04 | 0.06 | 0.11 | 0.04 | -0.07 | -0.10 | -0.15 | -0.11 | -0.08 | -0.12 | -0.10 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | 0.47 | -3.43 | 0.47 | -3.43 | 1.18 | 0.11 |
| 2013 | 0.10 | 2.15 | -2.36 | 2.15 | -2.36 | 0.86 | -0.45 |
| 2014 | -0.16 | -0.18 | -2.99 | -0.18 | -2.99 | -0.92 | -1.75 |
| 2015 | -0.20 | 0.09 | -2.45 | 0.09 | -2.45 | -0.16 | -0.88 |
| 2016 | 0.02 | 0.20 | -2.57 | 0.20 | -2.57 | 1.64 | 0.76 |
| 2017 | 0.64 | 2.13 | -1.16 | 2.13 | -1.16 | 1.80 | 0.70 |
| 2018 | -0.08 | 0.79 | -2.47 | 0.79 | -2.47 | -0.14 | -1.09 |
| 2019 | 0.12 | 1.23 | -1.58 | 1.23 | -1.58 | 2.28 | 1.43 |
| 2020 | 0.09 | 1.54 | 0.76 | 1.54 | 0.76 | 0.55 | 0.25 |
| 2021 | -0.07 | 0.52 | -1.03 | 0.52 | -1.03 | 1.22 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.34% against 2.34%).
- Against the market: long side 1.14% a year (Sharpe 0.76), short side 1.19% (Sharpe 0.77; positive = its names lagged the market); long share 49%. Raw: long 9.00%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.38% | 0.33 | 0.33 |
| mid | 44% | 1.04% | 0.85 | 0.34 |
| high | 39% | 0.92% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.035% | 1.5% | 1742 |
| INSM@2004-01-02 | INSM | 0.031% | 1.3% | 2054 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.2% | 2013 |
| TLRY@2018-07-19 | TLRY | -0.028% | -1.2% | 588 |
| NBL@2004-01-02 |  | 0.028% | 1.2% | 2206 |
| CLF@2004-01-02 | CLF | -0.028% | -1.2% | 2223 |
| SABR@2014-04-17 | SABR | 0.026% | 1.1% | 1701 |
| IRWD@2010-02-03 | IRWD | 0.024% | 1.0% | 2454 |
| RH@2012-11-02 | RH | -0.024% | -1.0% | 2055 |
| FIZ@2004-01-02 | FIZZ | -0.024% | -1.0% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00092 | 281.1% | -0.2588% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1606% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00131 | 121.7% | -0.1599% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1581% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1419% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00124 | -87.3% | 0.1083% | 0.5% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1062% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00079 | 134.8% | 0.1061% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 130.4% | 0.1060% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00060 | 170.8% | -0.1025% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | 0.09 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **2,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
