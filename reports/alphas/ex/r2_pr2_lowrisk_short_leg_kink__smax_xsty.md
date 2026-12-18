# r2_pr2_lowrisk_short_leg_kink__smax_xsty

SMAX hinge, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.91 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.07 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.78 | 0.60 |
| residual Sharpe after momentum and reversal | 0.91 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.71 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 1.58 | 1.99 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.77 |
| Sharpe, gross, best-net half-life | 0.99 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.29 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.05 | **0.91** | -0.07 | 0.19 | 0.19 |
| unsmoothed (h0) | 0.78 | 0.42 | -0.01 | 0.31 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.13 | 0.03 | -0.10 | 0.05 | 0.14 | -0.23 | -0.30 | 0.05 | -0.36 | 0.09 | 0.15 | 0.08 | 0.06 | 0.04 | 0.29 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.78 | -1.97% | 3.15% | 25.0% |
| 2 | -0.20 | 0.98 | -0.35% | 1.85% | 14.7% |
| 5 | 0.09 | 1.05 | 0.16% | 1.40% | 11.1% |
| 10 | 0.19 | 0.99 | 0.34% | 1.14% | 9.1% |
| 20 | 0.14 | 0.78 | 0.26% | 0.92% | 7.3% |
| 40 | -0.03 | 0.47 | -0.05% | 0.75% | 5.9% |
| 60 | -0.12 | 0.31 | -0.26% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.15 | 0.20 | 0.16 | 0.11 | 0.11 | 0.11 | 0.15 | 0.11 | 0.08 | 0.09 | 0.07 | 0.11 | 0.04 | 0.01 | -0.01 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.92 | 0.68 | 1.74 | -1.10 | 1.99 | 1.01 |
| 2013 | 0.07 | -0.08 | -1.45 | -0.87 | -4.07 | 0.08 | -1.01 |
| 2014 | 0.06 | 1.53 | 0.02 | 0.41 | -2.69 | 1.33 | 0.16 |
| 2015 | 0.15 | -0.10 | -1.35 | -0.18 | -2.66 | 0.05 | -0.94 |
| 2016 | -0.68 | 2.29 | 1.15 | 1.35 | -0.97 | 1.96 | 1.03 |
| 2017 | 0.52 | -0.17 | -1.28 | -0.65 | -2.99 | -0.12 | -1.02 |
| 2018 | 0.36 | -0.16 | -1.23 | 0.15 | -2.25 | -0.13 | -0.97 |
| 2019 | 0.05 | 1.41 | 0.29 | 1.59 | -0.87 | 1.00 | 0.06 |
| 2020 | 0.94 | 2.39 | 1.86 | 2.39 | 1.44 | 2.34 | 1.86 |
| 2021 | -0.42 | 0.62 | -0.21 | 0.04 | -1.52 | 0.66 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.05

- Top 1% of name-days: -4% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.85% against 1.81%).
- Against the market: long side 0.78% a year (Sharpe 0.85), short side 1.07% (Sharpe 0.60; positive = its names lagged the market); long share 42%. Raw: long 8.63%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.01% | 1.11 | 0.33 |
| mid | 28% | 0.50% | 0.58 | 0.32 |
| high | 17% | 0.31% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -3.1% | 2285 |
| TDSC@2004-01-02 | DDD | -0.048% | -2.7% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.038% | -2.1% | 2181 |
| RUBI@2014-04-02 | MGNI | -0.037% | -2.0% | 898 |
| AVII@2004-01-02 | SRPT | 0.035% | 1.9% | 2282 |
| ARRY@2004-01-02 |  | -0.032% | -1.8% | 983 |
| ECYT@2011-02-04 |  | 0.030% | 1.7% | 939 |
| SRNE@2013-10-25 | SRNE | 0.029% | 1.6% | 839 |
| ASF@2004-01-02 | NSP | -0.029% | -1.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.028% | -1.6% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00160 | 193.5% | -0.3092% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00177 | 172.2% | -0.3055% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00151 | 134.8% | -0.2041% | -1.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00265 | 64.4% | -0.1708% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1527% | 0.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00243 | -62.9% | 0.1526% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00151 | 92.7% | -0.1404% | -0.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00185 | 74.1% | -0.1370% | -0.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00156 | 87.7% | -0.1369% | -0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00159 | 84.4% | -0.1339% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -70% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.61% against 1.43%).
- Against the market: long side 0.54% a year (Sharpe 0.50), short side 0.93% (Sharpe 0.41; positive = its names lagged the market); long share 37%. Raw: long 8.39%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.77% | 0.85 | 0.34 |
| mid | 41% | 0.58% | 0.66 | 0.32 |
| high | 5% | 0.08% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.047% | -3.3% | 2434 |
| GME@2004-01-02 | GME | -0.045% | -3.2% | 2285 |
| ZGNX@2010-11-23 | ZGNX | -0.043% | -3.0% | 1528 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.5% | 2181 |
| CARA@2014-01-31 | CARA | 0.035% | 2.5% | 1336 |
| THC@2004-01-02 | THC | 0.034% | 2.4% | 2472 |
| MED@2004-01-02 | MED | -0.032% | -2.2% | 2517 |
| ARRY@2004-01-02 |  | -0.031% | -2.2% | 983 |
| ANGI@2011-11-17 | ANGI | -0.031% | -2.2% | 1988 |
| ECYT@2011-02-04 |  | 0.029% | 2.0% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00187 | 172.2% | -0.3225% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00166 | 193.5% | -0.3213% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2738% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1708% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00150 | 112.4% | -0.1681% | -1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00181 | 87.7% | -0.1588% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00153 | 95.2% | -0.1452% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00152 | 95.1% | -0.1449% | -1.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00217 | 64.4% | -0.1395% | -1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00161 | 85.3% | -0.1378% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.22 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **9,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
