# r2_an1_rc_quiet_signed__muted0

As muted with the stricter cut sign(x) * z1530[k] < 0 (moved against the change).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.03 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.00 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -430% / 23% / 415% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0095 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 8.9% |
| cost-model cost a year | 5.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.47% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.67 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.67 |
| residual Sharpe after momentum and reversal | -0.03 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.72 |
| rank IC x 100 | 0.07 | 0.14 |
| IC t-stat | 1.06 | 2.04 |
| P&L t-stat, gross, unsmoothed | -0.16 | 1.84 |
| Sharpe, gross, best-net half-life | 0.06 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | 0.33 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.06 | **-0.03** | -0.07 | 0.20 | 0.02 |
| unsmoothed (h0) | -0.05 | -0.11 | -0.02 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | 0.05 | -0.02 | 0.05 | 0.03 | -0.05 | -0.13 | -0.01 | -0.09 | 0.05 | 0.05 | 0.02 | -0.01 | -0.03 | 0.04 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.05 | -3.49% | 3.13% | 24.9% |
| 2 | -0.68 | -0.31 | -4.21% | 2.15% | 17.0% |
| 5 | -0.45 | -0.15 | -2.67% | 1.58% | 12.5% |
| 10 | -0.19 | 0.06 | -1.01% | 1.13% | 8.9% |
| 20 | -0.42 | -0.18 | -1.86% | 0.81% | 6.4% |
| 40 | -0.75 | -0.51 | -2.36% | 0.51% | 4.0% |
| 60 | -0.70 | -0.45 | -1.93% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.01 | -0.01 | 0.03 | -0.02 | 0.05 | 0.08 | -0.07 | 0.03 | 0.04 | 0.00 | 0.02 | -0.02 | -0.06 | -0.06 | -0.04 | -0.04 | 0.04 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -1.47 | -1.71 | 0.22 | -0.59 | -1.47 | -1.71 |
| 2013 | 0.05 | -0.57 | -0.97 | 0.68 | -0.36 | -0.57 | -0.97 |
| 2014 | -0.26 | -1.77 | -2.03 | -1.78 | -2.46 | -1.77 | -2.03 |
| 2015 | 0.17 | 1.32 | 1.08 | 0.18 | -0.40 | 1.32 | 1.08 |
| 2016 | 0.09 | 0.72 | 0.47 | 0.23 | -0.47 | 0.72 | 0.47 |
| 2017 | -0.30 | -0.11 | -0.28 | 0.81 | 0.34 | -0.11 | -0.28 |
| 2018 | 0.23 | -0.11 | -0.38 | -1.02 | -1.73 | -0.11 | -0.38 |
| 2019 | 0.28 | -0.29 | -0.56 | -0.96 | -1.50 | -0.29 | -0.56 |
| 2020 | 0.03 | 0.96 | 0.73 | 0.49 | -0.00 | 0.96 | 0.73 |
| 2021 | 0.30 | 1.00 | 0.77 | 0.57 | 0.04 | 1.00 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.06

- Top 1% of name-days: -430% of the gross P&L (23% of the absolute contributions); top 10 names: 415%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.32%).
- Against the market: long side 0.68% a year (Sharpe 0.13), short side -0.47% (Sharpe -0.09; positive = its names lagged the market); long share 324%. Raw: long 7.22%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.13% | 0.07 | 0.06 |
| mid | 410% | 1.32% | 0.34 | 0.23 |
| high | -349% | -1.12% | -0.24 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EV@2004-01-02 |  | 0.567% | 176.6% | 462 |
| VRX@2004-01-02 | BHC | -0.369% | -115.0% | 397 |
| FTI@2004-01-02 | FTI | 0.362% | 112.7% | 830 |
| NBL@2004-01-02 | NBL | 0.331% | 103.0% | 612 |
| WYNN@2004-01-02 | WYNN | -0.315% | -98.2% | 561 |
| TCK@2006-06-29 | TECK | -0.313% | -97.5% | 355 |
| ESPR@2013-06-26 | ESPR | 0.279% | 87.0% | 65 |
| STM@2004-01-02 | STM | 0.275% | 85.7% | 598 |
| ISIS@2004-01-02 | IONS | 0.262% | 81.6% | 124 |
| C@2004-01-02 | C | 0.255% | 79.3% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | EV@2004-01-02 | EV | 0.09078 | 48.1% | 4.3703% | 136.3% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.13229 | 17.1% | -2.2634% | -70.6% |  |
| 2016-11-09 | ISIS@2004-01-02 | IONS | 0.10134 | 22.0% | 2.2291% | 69.5% |  |
| 2015-12-23 | OAS@2010-06-17 | OAS | -0.10666 | 19.9% | -2.1175% | -66.0% |  |
| 2020-11-09 | WYNN@2004-01-02 | WYNN | -0.07615 | 27.7% | -2.1085% | -65.8% |  |
| 2020-11-09 | PKw@2016-12-13 | PK | 0.05227 | 40.3% | 2.1061% | 65.7% |  |
| 2016-11-07 | ISIS@2004-01-02 | IONS | 0.09708 | 18.4% | 1.7856% | 55.7% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.03736 | -46.9% | 1.7503% | 54.6% |  |
| 2015-06-29 | ESPR@2013-06-26 | ESPR | -0.31102 | -5.5% | 1.7085% | 53.3% |  |
| 2014-12-19 | DNR@2004-01-02 | DNR | 0.11878 | 13.7% | 1.6226% | 50.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 108% of the gross P&L (13% of the absolute contributions); top 10 names: 289%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.18% against -0.27%).
- Against the market: long side 2.01% a year (Sharpe 0.41), short side -2.32% (Sharpe -0.44; positive = its names lagged the market); long share -644%. Raw: long 7.17%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | 0.21% | 0.10 | 0.02 |
| mid | -611% | 1.68% | 0.40 | 0.09 |
| high | 786% | -2.16% | -0.50 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EV@2004-01-02 | EV | 0.644% | -234.4% | 39 |
| APC@2004-01-02 | APC | -0.544% | 198.0% | 69 |
| DLPH@2017-12-05 | DLPH | -0.470% | 171.0% | 13 |
| CREE@2004-01-02 | CREE | 0.427% | -155.5% | 28 |
| SM@2004-01-02 | SM | -0.418% | 152.1% | 35 |
| EQT@2004-01-02 | EQT | -0.411% | 149.7% | 33 |
| COMM@2013-10-25 | COMM | -0.344% | 125.1% | 12 |
| WLL@2004-01-02 | WLL | -0.333% | 121.2% | 59 |
| DNR@2004-01-02 | DNR | 0.330% | -120.3% | 10 |
| PAYC@2014-04-15 | PAYC | 0.325% | -118.4% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | EV@2004-01-02 | EV | 0.11398 | 48.1% | 5.4874% | -200.0% |  |
| 2020-03-13 | CXO@2007-08-03 | CXO | 0.19329 | 18.6% | 3.5890% | -130.8% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | -0.08376 | 39.1% | -3.2716% | 119.3% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.08679 | 37.3% | -3.2391% | 118.1% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.04880 | 59.8% | -2.9179% | 106.4% |  |
| 2019-04-02 | IRWD@2010-02-03 | IRWD | 0.23160 | -12.2% | -2.8248% | 103.0% |  |
| 2019-04-12 | APC@2004-01-02 | APC | -0.08164 | 32.0% | -2.6132% | 95.3% |  |
| 2016-04-12 | SM@2004-01-02 | SM | -0.10671 | 23.4% | -2.5024% | 91.2% |  |
| 2020-03-19 | TWOU@2014-03-28 | TWOU | 0.09306 | 25.8% | 2.4028% | -87.6% |  |
| 2020-03-16 | CXO@2007-08-03 | CXO | 0.15704 | -14.5% | -2.2716% | 82.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.22 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **87,243**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
