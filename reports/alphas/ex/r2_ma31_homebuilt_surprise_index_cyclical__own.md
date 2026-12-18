# r2_ma31_homebuilt_surprise_index_cyclical__own

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: exposure from the stock's own response to past surprises (slope of the 5-session residual return from the release day on the day's surprise sum).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.42 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.32 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 10% / -46% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.98 |
| Sharpe, net, traded one session later | -1.38 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.32 | -0.37 |
| residual Sharpe after momentum and reversal | -0.42 | -0.38 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.37 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.56 | -0.39 |
| P&L t-stat, gross, unsmoothed | -1.00 | -1.17 |
| Sharpe, gross, best-net half-life | -0.37 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 | -1.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.32 | **-0.42** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.32 | -0.42 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | 0.08 | -0.05 | 0.02 | -0.02 | 0.06 | -0.07 | 0.05 | 0.04 | -0.06 | 0.01 | -0.03 | -0.01 | 0.07 | 0.03 | -1.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | -0.32 | -2.36% | 1.74% | 13.8% |
| 2 | -2.00 | -0.52 | -2.49% | 1.61% | 12.8% |
| 5 | -1.86 | -0.53 | -2.23% | 1.35% | 10.7% |
| 10 | -1.52 | -0.35 | -1.79% | 1.13% | 9.0% |
| 20 | -1.30 | -0.37 | -1.50% | 0.82% | 6.5% |
| 40 | -1.36 | -0.61 | -1.63% | 0.66% | 5.2% |
| 60 | -1.35 | -0.67 | -1.63% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.07 | -0.03 | -0.12 | -0.12 | -0.11 | -0.09 | -0.09 | -0.07 | -0.07 | -0.09 | -0.03 | -0.06 | -0.05 | -0.04 | 0.01 | -0.00 | 0.00 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.42 | -2.10 | -0.42 | -2.10 | 0.13 | -1.04 |
| 2013 | -0.13 | -0.92 | -2.89 | -0.92 | -2.89 | -0.10 | -1.40 |
| 2014 | -0.07 | -0.55 | -3.02 | -0.55 | -3.02 | -0.77 | -2.27 |
| 2015 | -0.47 | -1.56 | -2.89 | -1.56 | -2.89 | 0.48 | -0.36 |
| 2016 | -0.02 | 0.07 | -1.58 | 0.07 | -1.58 | -2.37 | -3.28 |
| 2017 | -0.10 | -0.50 | -2.25 | -0.50 | -2.25 | -0.76 | -1.75 |
| 2018 | 0.16 | 0.27 | -2.74 | 0.27 | -2.74 | -0.81 | -1.98 |
| 2019 | 0.19 | 1.18 | -0.99 | 1.18 | -0.99 | 1.37 | 0.29 |
| 2020 | 0.16 | -0.12 | -0.63 | -0.12 | -0.63 | -0.75 | -1.20 |
| 2021 | -0.17 | -0.52 | -2.10 | -0.52 | -2.10 | 0.17 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.32

- Top 1% of name-days: 38% of the gross P&L (10% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.36% against -0.36%).
- Against the market: long side 0.29% a year (Sharpe 0.25), short side -0.64% (Sharpe -0.53; positive = its names lagged the market); long share -82%. Raw: long 8.16%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | 0.33% | 0.42 | 0.30 |
| mid | 62% | -0.22% | -0.35 | 0.32 |
| high | 128% | -0.47% | -0.67 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | -0.035% | 9.6% | 1679 |
| HAL@2004-01-02 | HAL | 0.031% | -8.5% | 2517 |
| DAR@2004-01-02 | DAR | 0.030% | -8.3% | 2517 |
| UNM@2004-01-02 | UNM | 0.030% | -8.2% | 2517 |
| RUTH@2005-08-09 | RUTH | 0.029% | -7.9% | 756 |
| FCX@2004-01-02 | FCX | 0.028% | -7.7% | 2497 |
| PTEN@2004-01-02 | PTEN | 0.028% | -7.6% | 2096 |
| SSNC@2010-03-31 | SSNC | 0.026% | -7.2% | 2097 |
| SM@2004-01-02 | SM | 0.026% | -7.1% | 2307 |
| FTI@2004-01-02 | FTI | -0.026% | 7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00077 | 121.7% | 0.0932% | -2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 130.4% | -0.0893% | 2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00085 | 98.0% | -0.0834% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00060 | 134.8% | 0.0815% | -2.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00096 | 80.4% | -0.0770% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00039 | 193.5% | -0.0761% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00044 | 171.6% | -0.0760% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00050 | 145.0% | -0.0727% | 2.0% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00111 | -64.9% | 0.0724% | -2.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00111 | 62.9% | 0.0699% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.02 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **71,101**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
