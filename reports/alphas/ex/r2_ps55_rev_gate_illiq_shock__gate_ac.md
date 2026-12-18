# r2_ps55_rev_gate_illiq_shock__gate_ac

Path control: -Z_3 * 2 R(-autocovariance of x over the last 5 days).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1884% / 15% / 473% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.67 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / -0.10% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.56 | -0.51 |
| residual Sharpe after momentum and reversal | 0.13 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.13 |
| rank IC x 100 | 0.08 | 0.02 |
| IC t-stat | 1.09 | 0.16 |
| P&L t-stat, gross, unsmoothed | -1.62 | -1.60 |
| Sharpe, gross, best-net half-life | 0.03 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.03 | **0.13** | 0.41 | -0.28 | 0.61 |
| unsmoothed (h0) | -0.56 | 0.01 | 0.00 | -0.35 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.29 | 0.02 | 0.10 | -0.05 | -0.17 | 0.61 | 0.36 | 0.22 | 0.30 | -0.27 | -0.34 | -0.23 | -0.25 | 0.16 | 0.62 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.46 | -0.56 | -13.20% | 11.96% | 94.9% |
| 2 | -3.75 | -0.46 | -8.33% | 7.06% | 56.0% |
| 5 | -2.66 | -0.48 | -6.18% | 4.81% | 38.2% |
| 10 | -2.03 | -0.44 | -4.82% | 3.51% | 27.9% |
| 20 | -1.42 | -0.28 | -3.51% | 2.56% | 20.3% |
| 40 | -0.90 | -0.08 | -2.36% | 1.89% | 15.0% |
| 60 | -0.65 | 0.03 | -1.78% | 1.62% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.14 | 0.14 | 0.03 | 0.03 | 0.02 | 0.02 | -0.01 | -0.06 | -0.02 | -0.05 | -0.00 | 0.04 | -0.02 | 0.00 | 0.08 | 0.05 | 0.05 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.03 | -0.84 | -0.29 | -12.54 | 0.03 | -0.84 |
| 2013 | 0.17 | 0.62 | -0.46 | -0.43 | -13.02 | 0.62 | -0.46 |
| 2014 | 0.17 | 0.54 | -0.35 | 0.14 | -9.80 | 0.54 | -0.35 |
| 2015 | -0.13 | 1.46 | 0.81 | -1.03 | -10.36 | 1.46 | 0.81 |
| 2016 | 0.12 | -1.79 | -2.74 | 0.21 | -9.61 | -1.79 | -2.74 |
| 2017 | 0.34 | -0.21 | -1.11 | 0.96 | -10.06 | -0.21 | -1.11 |
| 2018 | 0.06 | 0.77 | -0.07 | -0.74 | -10.80 | 0.77 | -0.07 |
| 2019 | 0.32 | -0.84 | -1.64 | 0.84 | -8.38 | -0.84 | -1.64 |
| 2020 | -0.68 | -0.25 | -0.62 | -2.59 | -5.78 | -0.25 | -0.62 |
| 2021 | 0.21 | 0.10 | -0.57 | 0.26 | -5.40 | 0.10 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.03

- Top 1% of name-days: -1884% of the gross P&L (15% of the absolute contributions); top 10 names: 473%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.17% against 0.09%).
- Against the market: long side 0.18% a year (Sharpe 0.12), short side -0.10% (Sharpe -0.07; positive = its names lagged the market); long share 230%. Raw: long 8.05%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -193% | -0.17% | -0.17 | 0.34 |
| mid | 165% | 0.15% | 0.12 | 0.34 |
| high | 127% | 0.12% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.115% | 126.7% | 2014 |
| AVII@2004-01-02 | SRPT | 0.085% | 93.5% | 2328 |
| AMC@2013-12-18 | AMC | 0.081% | 89.9% | 1491 |
| GME@2004-01-02 | GME | 0.071% | 78.7% | 2285 |
| OMI@2004-01-02 | OMI | -0.056% | -61.5% | 2367 |
| IPOC@2020-06-12 | CLOV | 0.048% | 52.8% | 128 |
| TSLA@2010-06-29 | TSLA | 0.046% | 50.8% | 2517 |
| MARA@2014-07-28 | MARA | -0.046% | -50.6% | 251 |
| ALLK@2018-07-19 | ALLK | 0.044% | 48.9% | 610 |
| CSIQ@2006-11-09 | CSIQ | 0.039% | 43.6% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00363 | 281.1% | 1.0217% | 113.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00429 | 199.7% | 0.8569% | 94.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00657 | 85.8% | 0.5638% | 62.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00467 | 110.5% | 0.5157% | 57.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01073 | -41.2% | 0.4422% | 49.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00679 | 37.8% | -0.2564% | -28.4% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00609 | 41.2% | -0.2507% | -27.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00172 | 140.1% | -0.2412% | -26.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00236 | 95.2% | 0.2243% | 24.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00233 | -91.8% | 0.2143% | 23.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.56

- Top 1% of name-days: 78% of the gross P&L (11% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.63 (return a year -1.06% against -0.99%).
- Against the market: long side -0.40% a year (Sharpe -0.42), short side -0.60% (Sharpe -0.61; positive = its names lagged the market); long share 40%. Raw: long 7.48%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.02% | -0.03 | 0.33 |
| mid | 46% | -0.46% | -0.54 | 0.33 |
| high | 52% | -0.51% | -0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVAN@2008-04-07 | CLDX | 0.038% | -3.9% | 921 |
| GME@2004-01-02 | GME | 0.038% | -3.8% | 2285 |
| WPXw@2011-12-12 |  | 0.029% | -2.9% | 1955 |
| IPOA@2017-09-29 | SPCE | 0.025% | -2.5% | 545 |
| AMC@2013-12-18 | AMC | 0.025% | -2.5% | 1491 |
| STMP@2004-01-02 |  | 0.024% | -2.4% | 2458 |
| HAL@2004-01-02 | HAL | 0.023% | -2.4% | 2517 |
| ATRO@2004-01-02 | ATRO | -0.023% | 2.3% | 1890 |
| CDIS@2004-01-02 | HLX | -0.023% | 2.3% | 1968 |
| REXX@2007-07-25 | REXX | -0.022% | 2.2% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00108 | 134.8% | 0.1463% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00074 | 193.5% | 0.1440% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00150 | 95.2% | 0.1426% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00116 | 121.7% | 0.1417% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1369% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00067 | 199.7% | 0.1333% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1300% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00084 | 145.0% | -0.1213% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00111 | 99.8% | 0.1107% | -1.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00173 | -60.0% | 0.1035% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.03 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **58,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
