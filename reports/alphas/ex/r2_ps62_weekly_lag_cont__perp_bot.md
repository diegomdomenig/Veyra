# r2_ps62_weekly_lag_cont__perp_bot

__perp within the less liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.46 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.73 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.76 |
| Sharpe, net, traded one session later | -2.22 |
| Sharpe, net of the cost model ($100M) | -10.77 |
| annual return, net of 5 bps | -4.10% |
| daily turnover | 37.5% |
| cost-model cost a year | 23.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.19% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.80 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.30 | 0.30 |
| residual Sharpe after momentum and reversal | 0.46 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.79 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.33 | 0.98 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.93 |
| Sharpe, gross, best-net half-life | 0.43 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.99 | -1.73 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.46** | 0.03 | 0.19 | 0.10 |
| unsmoothed (h0) | 0.30 | 0.20 | 0.04 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.16 | 0.01 | -0.09 | 0.02 | 0.06 | -0.13 | -0.22 | -0.01 | -0.14 | 0.07 | 0.09 | 0.06 | 0.06 | -0.01 | 0.11 | -2.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.31 | 0.30 | -18.74% | 19.08% | 151.4% |
| 2 | -6.76 | 0.70 | -15.07% | 16.39% | 130.0% |
| 5 | -5.43 | 0.67 | -12.10% | 13.35% | 105.9% |
| 10 | -4.33 | 0.69 | -9.11% | 10.30% | 81.7% |
| 20 | -3.33 | 0.62 | -6.58% | 7.57% | 60.0% |
| 40 | -2.44 | 0.49 | -4.83% | 5.56% | 44.1% |
| 60 | -1.99 | 0.43 | -4.10% | 4.72% | 37.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.02 | -0.03 | -0.18 | 0.01 | 0.03 | 0.13 | -0.01 | -0.15 | -0.00 | 0.05 | 0.12 | 0.06 | -0.14 | -0.02 | -0.05 | 0.16 | 0.12 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 2.72 | -8.45 | 2.28 | -11.09 | -0.45 | -3.16 |
| 2013 | 0.00 | -0.30 | -12.22 | -0.31 | -15.48 | -0.76 | -4.26 |
| 2014 | -0.06 | 0.46 | -9.44 | -0.93 | -13.10 | 0.48 | -2.00 |
| 2015 | 0.14 | 1.25 | -6.39 | 0.86 | -8.54 | 1.14 | -1.54 |
| 2016 | 0.09 | 0.51 | -6.91 | 0.36 | -8.73 | 0.88 | -1.74 |
| 2017 | 0.02 | 0.15 | -9.37 | 1.13 | -10.37 | -0.77 | -3.40 |
| 2018 | -0.10 | 0.48 | -8.78 | -0.46 | -11.51 | 0.93 | -1.68 |
| 2019 | -0.03 | 0.28 | -8.11 | 0.19 | -10.55 | 1.36 | -0.61 |
| 2020 | 0.14 | 1.69 | -2.34 | -0.08 | -5.72 | 2.07 | 0.26 |
| 2021 | 0.21 | -0.55 | -7.80 | 0.38 | -8.53 | -1.71 | -4.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: 46% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.55% against 1.57%).
- Against the market: long side 1.04% a year (Sharpe 0.50), short side 0.53% (Sharpe 0.27; positive = its names lagged the market); long share 66%. Raw: long 8.92%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.03% | 0.60 | 0.66 |
| mid | 34% | 0.53% | 0.42 | 0.34 |
| high | 1% | 0.01% | 0.48 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.060% | 3.9% | 1594 |
| AERI@2013-10-25 | AERI | 0.054% | 3.5% | 1722 |
| OMER@2009-10-08 | OMER | -0.054% | -3.4% | 1741 |
| PRTA@2012-12-21 | PRTA | 0.048% | 3.1% | 1910 |
| CVI@2007-10-23 | CVI | 0.048% | 3.1% | 2415 |
| LJPC@2004-01-02 | LJPC | 0.046% | 2.9% | 651 |
| QURE@2014-02-05 | QURE | 0.042% | 2.7% | 1301 |
| CSTM@2013-05-23 | CSTM | 0.042% | 2.7% | 1694 |
| TRHC@2016-09-29 | TRHC | -0.041% | -2.6% | 924 |
| CWH@2016-10-07 | CWH | 0.040% | 2.5% | 1064 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00288 | 193.5% | 0.5572% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00221 | 230.9% | -0.5099% | -3.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00339 | 110.5% | 0.3747% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00331 | 103.9% | -0.3441% | -2.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00255 | 109.7% | -0.2799% | -1.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00369 | 74.3% | -0.2741% | -1.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00288 | -87.3% | -0.2512% | -1.6% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00280 | 88.3% | 0.2473% | 1.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00281 | -81.4% | -0.2291% | -1.5% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00130 | 172.2% | 0.2242% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.49% against 0.59%).
- Against the market: long side 0.56% a year (Sharpe 0.29), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 94%. Raw: long 8.44%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.56% | 0.35 | 0.67 |
| mid | 6% | 0.04% | 0.03 | 0.33 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADTN@2004-01-02 | ADTN | 0.051% | 8.5% | 2176 |
| DPII@2004-01-02 | INFI | 0.046% | 7.8% | 784 |
| ITCI@2014-01-31 | ITCI | 0.046% | 7.7% | 1395 |
| SGMO@2004-01-02 | SGMO | -0.046% | -7.7% | 1674 |
| FLXN@2014-02-12 |  | 0.046% | 7.7% | 1176 |
| ICHR@2016-12-09 | ICHR | 0.043% | 7.3% | 924 |
| TRHC@2016-09-29 | TRHC | -0.043% | -7.2% | 924 |
| SNCR@2006-06-15 | SNCR | 0.043% | 7.2% | 1486 |
| CRR@2004-01-02 | CRR | 0.042% | 7.0% | 858 |
| CWH@2016-10-07 | CWH | 0.041% | 6.8% | 621 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00198 | 230.9% | -0.4570% | -7.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00199 | 193.5% | 0.3857% | 6.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00221 | 172.2% | 0.3802% | 6.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00187 | 170.8% | 0.3190% | 5.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00210 | 106.0% | -0.2230% | -3.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00272 | 74.3% | -0.2020% | -3.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00189 | 103.9% | -0.1959% | -3.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00191 | 95.9% | -0.1833% | -3.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00196 | 92.6% | 0.1816% | 3.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00211 | 83.4% | 0.1757% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.02 | 3.02 |

## Trials

Trials in this window, every evaluation counted: **72,879**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
