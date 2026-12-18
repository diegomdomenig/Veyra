# r2_ps6_rev_ex_jump__k10

PS6 main over the last 10 days.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 0% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.89% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.55 |
| residual Sharpe after momentum and reversal | 0.29 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.56 |
| rank IC x 100 | -0.00 | 0.02 |
| IC t-stat | -0.00 | 0.12 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.64 |
| Sharpe, gross, best-net half-life | 0.66 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.42 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.29** | -0.02 | 0.65 | 0.69 |
| unsmoothed (h0) | 0.80 | 0.29 | -0.02 | 0.65 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.03 | -0.13 | 0.07 | 0.23 | -0.27 | -0.47 | -0.09 | -0.27 | 0.17 | 0.25 | 0.19 | 0.19 | -0.05 | 0.42 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.80 | -2.96% | 5.06% | 40.1% |
| 2 | -0.24 | 0.79 | -0.68% | 2.65% | 21.0% |
| 5 | -0.05 | 0.75 | -0.15% | 1.98% | 15.7% |
| 10 | 0.02 | 0.66 | 0.07% | 1.53% | 12.2% |
| 20 | -0.02 | 0.47 | -0.06% | 1.17% | 9.3% |
| 40 | -0.12 | 0.25 | -0.37% | 0.89% | 7.1% |
| 60 | -0.19 | 0.13 | -0.61% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.04 | 0.05 | 0.02 | 0.06 | 0.04 | 0.04 | 0.05 | 0.07 | 0.11 | 0.04 | -0.07 | -0.11 | -0.16 | -0.12 | -0.09 | -0.11 | -0.10 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 0.46 | -3.44 | 0.46 | -3.44 | 1.38 | 0.28 |
| 2013 | 0.10 | 2.20 | -2.33 | 2.20 | -2.33 | 0.76 | -0.57 |
| 2014 | -0.12 | -0.18 | -2.99 | -0.18 | -2.99 | -0.88 | -1.70 |
| 2015 | -0.20 | 0.13 | -2.39 | 0.13 | -2.39 | -0.17 | -0.88 |
| 2016 | -0.10 | -0.02 | -2.77 | -0.02 | -2.77 | 1.56 | 0.69 |
| 2017 | 0.64 | 2.26 | -0.99 | 2.26 | -0.99 | 1.72 | 0.63 |
| 2018 | -0.04 | 0.84 | -2.43 | 0.84 | -2.43 | 0.08 | -0.88 |
| 2019 | 0.10 | 1.13 | -1.72 | 1.13 | -1.72 | 2.25 | 1.40 |
| 2020 | 0.09 | 1.58 | 0.79 | 1.58 | 0.79 | 0.50 | 0.21 |
| 2021 | -0.04 | 0.59 | -0.98 | 0.59 | -0.98 | 1.15 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.36% against 2.35%).
- Against the market: long side 1.14% a year (Sharpe 0.76), short side 1.21% (Sharpe 0.78; positive = its names lagged the market); long share 48%. Raw: long 9.02%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.36% | 0.32 | 0.33 |
| mid | 44% | 1.04% | 0.84 | 0.34 |
| high | 40% | 0.95% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.035% | 1.5% | 1742 |
| INSM@2004-01-02 | INSM | 0.031% | 1.3% | 2054 |
| TLRY@2018-07-19 | TLRY | -0.029% | -1.2% | 588 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.2% | 2013 |
| NBL@2004-01-02 |  | 0.028% | 1.2% | 2206 |
| CLF@2004-01-02 | CLF | -0.027% | -1.2% | 2223 |
| FIZ@2004-01-02 | FIZZ | -0.027% | -1.1% | 1471 |
| SABR@2014-04-17 | SABR | 0.026% | 1.1% | 1701 |
| RETA@2016-05-26 | RETA | 0.024% | 1.0% | 837 |
| RH@2012-11-02 | RH | -0.024% | -1.0% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2552% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 172.2% | 0.1770% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00133 | 121.7% | -0.1622% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1569% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1565% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1433% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00081 | 134.8% | 0.1093% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 130.4% | 0.1066% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1065% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00120 | -87.3% | 0.1047% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.08 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **9,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
