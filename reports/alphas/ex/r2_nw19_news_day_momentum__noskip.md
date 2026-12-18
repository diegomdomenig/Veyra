# r2_nw19_news_day_momentum__noskip

Main over rows t-252 .. t-1 (no skip month: no-news moves of the last month revert, news-day moves should not).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.33 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.38 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -237% / 16% / -25% |
| rank IC (1 session ahead), mean | -0.0065 |
| IC information ratio, annualised | -2.08 |
| IC t-stat (Newey-West, 10 lags) | -6.73 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0065 / -6.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.85% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.35 | -0.39 |
| residual Sharpe after momentum and reversal | -0.33 | -0.63 |
| Sharpe, gross, returns clipped at ±30% | -0.38 | -0.45 |
| rank IC x 100 | -0.65 | -0.76 |
| IC t-stat | -6.73 | -6.50 |
| P&L t-stat, gross, unsmoothed | -1.01 | -1.10 |
| Sharpe, gross, best-net half-life | -0.45 | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.69 |
| best-net half-life | 5 | 60 |
| style R² | 0.42 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.35 | **-0.33** | -0.34 | 0.12 | 0.34 |
| unsmoothed (h0) | -0.35 | -0.33 | -0.34 | 0.12 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.09 | 0.11 | -0.03 | 0.00 | 0.27 | -0.51 | -0.08 | -0.19 | -0.24 | 0.21 | 0.20 | 0.09 | 0.12 | -0.09 | 0.42 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.35 | -2.38% | 1.18% | 9.3% |
| 2 | -0.74 | -0.41 | -2.01% | 0.63% | 5.0% |
| 5 | -0.73 | -0.45 | -1.98% | 0.50% | 4.0% |
| 10 | -0.73 | -0.48 | -1.99% | 0.43% | 3.4% |
| 20 | -0.79 | -0.56 | -2.14% | 0.38% | 3.0% |
| 40 | -0.73 | -0.50 | -1.95% | 0.35% | 2.8% |
| 60 | -0.73 | -0.51 | -1.94% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.65 | -0.65 | -0.65 | -0.66 | -0.66 | -0.67 | -0.67 | -0.68 | -0.68 | -0.66 | -0.66 | -0.66 | -0.67 | -0.69 | -0.69 | -0.68 | -0.67 | -0.68 | -0.67 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -0.67 | -1.45 | -0.67 | -1.45 | -1.01 | -1.42 |
| 2013 | -0.39 | -0.05 | -0.84 | -0.05 | -0.84 | 0.04 | -0.36 |
| 2014 | -0.48 | -0.35 | -1.15 | -0.35 | -1.15 | 0.10 | -0.31 |
| 2015 | -1.12 | -2.74 | -3.23 | -2.74 | -3.23 | -2.87 | -3.12 |
| 2016 | -0.72 | -0.89 | -1.43 | -0.89 | -1.43 | -0.89 | -1.20 |
| 2017 | -0.59 | -0.46 | -1.14 | -0.46 | -1.14 | -0.25 | -0.61 |
| 2018 | -1.06 | -1.18 | -1.73 | -1.18 | -1.73 | -1.29 | -1.58 |
| 2019 | -0.47 | -0.14 | -0.60 | -0.14 | -0.60 | -0.06 | -0.31 |
| 2020 | -0.44 | 1.59 | 1.19 | 1.59 | 1.19 | 0.97 | 0.75 |
| 2021 | -0.84 | 0.21 | -0.17 | 0.21 | -0.17 | -0.04 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.35

- Top 1% of name-days: -237% of the gross P&L (16% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -1.01% against -0.95%).
- Against the market: long side -0.77% a year (Sharpe -0.27), short side -0.11% (Sharpe -0.04; positive = its names lagged the market); long share 87%. Raw: long 7.03%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.45% | -0.44 | 0.16 |
| mid | 55% | -0.52% | -0.35 | 0.33 |
| high | -2% | 0.02% | 0.01 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.161% | -16.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.112% | -11.7% | 985 |
| PTCT@2013-06-20 | PTCT | -0.099% | 10.4% | 1826 |
| MRNA@2018-12-07 | MRNA | 0.090% | -9.5% | 525 |
| SHOP@2015-05-21 | SHOP | -0.089% | 9.4% | 1407 |
| VRX@2004-01-02 | BHC | 0.081% | -8.5% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.080% | 8.4% | 1913 |
| WFR@2004-01-02 | SUNE | -0.078% | 8.2% | 671 |
| MNK@2013-07-01 | MNK | 0.071% | -7.4% | 1302 |
| TSLA@2010-06-29 | TSLA | 0.070% | -7.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00298 | 134.8% | 0.4012% | -4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00186 | 193.5% | -0.3602% | 3.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00405 | 87.3% | 0.3531% | -3.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00125 | 281.1% | -0.3525% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00173 | 199.7% | 0.3463% | -3.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00391 | 88.3% | -0.3451% | 3.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00284 | 120.1% | -0.3405% | 3.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00289 | 112.4% | -0.3252% | 3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00221 | 145.0% | 0.3207% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00187 | 168.1% | 0.3142% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | -0.67 | -0.66 |

## Trials

Trials in this window, every evaluation counted: **70,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
