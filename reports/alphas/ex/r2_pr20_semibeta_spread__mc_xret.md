# r2_pr20_semibeta_spread__mc_xret

As __mc, ⟂ [β, 252- and 21-session returns] (cross-sectional OLS).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.01 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.07 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.08 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.07 | -0.08 |
| residual Sharpe after momentum and reversal | 0.01 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.00 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.11 | -0.22 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.22 |
| Sharpe, gross, best-net half-life | 0.15 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.15 | **0.01** | 0.06 | 0.06 | 0.03 |
| unsmoothed (h0) | -0.07 | -0.16 | 0.06 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.09 | 0.23 | 0.12 | -0.12 | 0.22 | 0.16 | -0.13 | 0.38 | -0.11 | -0.18 | -0.16 | -0.22 | -0.15 | 0.29 | 0.27 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.07 | -1.22% | 0.83% | 6.6% |
| 2 | -0.42 | -0.02 | -0.81% | 0.51% | 4.1% |
| 5 | -0.30 | 0.05 | -0.58% | 0.43% | 3.4% |
| 10 | -0.23 | 0.10 | -0.43% | 0.37% | 3.0% |
| 20 | -0.18 | 0.13 | -0.33% | 0.34% | 2.7% |
| 40 | -0.15 | 0.15 | -0.29% | 0.31% | 2.5% |
| 60 | -0.18 | 0.12 | -0.33% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.02 | 0.01 | -0.00 | 0.01 | -0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | -0.01 | -0.01 | -0.00 | 0.00 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.03 | -0.38 | 0.26 | -0.32 | -0.03 | -0.38 |
| 2013 | 0.36 | 1.39 | 0.99 | 1.01 | 0.28 | 1.39 | 0.99 |
| 2014 | -0.36 | 0.22 | -0.15 | -0.20 | -0.88 | 0.22 | -0.15 |
| 2015 | -0.33 | -0.46 | -0.85 | -0.53 | -1.25 | -0.46 | -0.85 |
| 2016 | -0.03 | -1.21 | -1.46 | -0.95 | -1.48 | -1.21 | -1.46 |
| 2017 | 0.79 | 1.59 | 1.29 | 1.53 | 0.86 | 1.59 | 1.29 |
| 2018 | -0.58 | -1.38 | -1.78 | -2.10 | -2.87 | -1.38 | -1.78 |
| 2019 | 0.07 | 0.65 | 0.26 | 0.49 | -0.19 | 0.65 | 0.26 |
| 2020 | 0.26 | 1.35 | 1.06 | 0.56 | 0.10 | 1.35 | 1.06 |
| 2021 | -0.07 | -0.34 | -0.53 | -0.40 | -0.85 | -0.34 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.15

- Top 1% of name-days: 24% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.12% against 0.27%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side 0.24% (Sharpe 0.20; positive = its names lagged the market); long share 16%. Raw: long 7.90%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -175% | -0.48% | -0.43 | 0.36 |
| mid | 95% | 0.26% | 0.25 | 0.34 |
| high | 180% | 0.49% | 0.58 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.039% | 14.2% | 1742 |
| BOOT@2014-10-30 | BOOT | 0.038% | 14.0% | 1471 |
| AMC@2013-12-18 | AMC | -0.034% | -12.4% | 1491 |
| MOXC@2016-11-15 | MOXC | 0.034% | 12.4% | 85 |
| SHOP@2015-05-21 | SHOP | 0.034% | 12.3% | 1407 |
| SDRL@2010-04-15 | SDRL | 0.033% | 12.2% | 1151 |
| SSYS@2004-01-02 | SSYS | -0.033% | -11.9% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.033% | -11.9% | 1471 |
| ARRY@2004-01-02 |  | -0.032% | -11.7% | 1023 |
| NAV@2004-01-02 |  | -0.032% | -11.6% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 230.9% | 0.3416% | 12.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3332% | 12.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1659% | -6.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00075 | 199.7% | -0.1496% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1468% | -5.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1447% | -5.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00119 | 120.1% | -0.1426% | -5.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00139 | 101.1% | 0.1410% | 5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1407% | -5.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00143 | 98.0% | -0.1402% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 1% of the gross P&L (13% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.25% against -0.13%).
- Against the market: long side -0.04% a year (Sharpe -0.03), short side -0.08% (Sharpe -0.07; positive = its names lagged the market); long share 33%. Raw: long 7.82%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 352% | -0.47% | -0.43 | 0.36 |
| mid | -22% | 0.03% | 0.03 | 0.34 |
| high | -230% | 0.31% | 0.34 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.041% | 30.4% | 2517 |
| CDIS@2004-01-02 | HLX | 0.039% | -29.2% | 1968 |
| AMC@2013-12-18 | AMC | -0.035% | 26.4% | 1491 |
| TDSC@2004-01-02 | DDD | -0.035% | 26.4% | 2434 |
| SPWRA@2008-09-30 | SPWR | 0.035% | -26.1% | 2331 |
| SDRL@2010-04-15 | SDRL | 0.033% | -24.8% | 1151 |
| BCEI@2011-12-15 |  | -0.033% | 24.4% | 1578 |
| TRUE@2014-05-16 | TRUE | -0.032% | 23.8% | 1092 |
| GIII@2004-01-02 | GIII | 0.031% | -23.4% | 2517 |
| GME@2004-01-02 | GME | -0.031% | 23.4% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2197% | -16.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1526% | -11.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00150 | 98.0% | -0.1465% | 10.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1457% | 10.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00146 | 95.2% | -0.1390% | 10.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1370% | -10.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00089 | 151.2% | 0.1347% | -10.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00129 | 101.1% | 0.1300% | -9.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1272% | -9.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00110 | 110.5% | 0.1219% | -9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.03 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **9,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
