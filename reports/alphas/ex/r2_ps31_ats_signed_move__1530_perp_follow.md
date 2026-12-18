# r2_ps31_ats_signed_move__1530_perp_follow

__1530_perp, large-trade side only: sum 2^-j z max(g, 0).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1602% / 14% / -265% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 11.0% |
| cost-model cost a year | 3.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.19% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.04 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | 0.04 |
| residual Sharpe after momentum and reversal | -0.11 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.01 |
| rank IC x 100 | -0.08 | -0.12 |
| IC t-stat | -0.77 | -0.98 |
| P&L t-stat, gross, unsmoothed | -0.72 | 0.13 |
| Sharpe, gross, best-net half-life | -0.04 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.04 | **-0.11** | 0.47 | -0.25 | 0.69 |
| unsmoothed (h0) | -0.22 | 0.27 | -0.01 | -0.33 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.27 | 0.09 | 0.10 | -0.09 | -0.08 | 0.69 | 0.32 | 0.31 | 0.30 | -0.33 | -0.37 | -0.27 | -0.27 | 0.22 | 0.70 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.77 | -0.22 | -10.47% | 9.73% | 77.2% |
| 2 | -3.17 | -0.59 | -7.78% | 6.08% | 48.2% |
| 5 | -2.46 | -0.65 | -6.10% | 4.23% | 33.6% |
| 10 | -1.96 | -0.61 | -4.85% | 3.09% | 24.5% |
| 20 | -1.41 | -0.42 | -3.55% | 2.23% | 17.7% |
| 40 | -0.88 | -0.18 | -2.36% | 1.63% | 13.0% |
| 60 | -0.62 | -0.04 | -1.75% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.01 | 0.01 | 0.06 | 0.10 | 0.09 | 0.06 | 0.04 | 0.09 | 0.09 | -0.04 | -0.07 | -0.01 | 0.05 | 0.08 | 0.01 | -0.00 | 0.07 | 0.10 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -1.44 | -2.33 | -0.02 | -9.41 | -1.44 | -2.33 |
| 2013 | 0.13 | 0.46 | -0.55 | 0.36 | -9.24 | 0.46 | -0.55 |
| 2014 | 0.03 | -0.25 | -1.28 | 0.66 | -7.05 | -0.25 | -1.28 |
| 2015 | -0.40 | 1.13 | 0.54 | -0.64 | -7.29 | 1.13 | 0.54 |
| 2016 | -0.51 | -1.28 | -2.14 | -1.83 | -7.63 | -1.28 | -2.14 |
| 2017 | -0.24 | 0.06 | -0.73 | -0.35 | -7.73 | 0.06 | -0.73 |
| 2018 | 0.19 | 0.98 | 0.33 | 0.46 | -6.74 | 0.98 | 0.33 |
| 2019 | 0.12 | -0.75 | -1.34 | 0.97 | -5.38 | -0.75 | -1.34 |
| 2020 | -0.29 | -0.03 | -0.33 | -0.99 | -2.99 | -0.03 | -0.33 |
| 2021 | 0.01 | 0.10 | -0.44 | 0.51 | -3.26 | 0.10 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.04

- Top 1% of name-days: 1602% of the gross P&L (14% of the absolute contributions); top 10 names: -265%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.08% against -0.11%).
- Against the market: long side 0.07% a year (Sharpe 0.04), short side -0.19% (Sharpe -0.16; positive = its names lagged the market); long share -60%. Raw: long 7.94%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 392% | -0.45% | -0.35 | 0.34 |
| mid | -237% | 0.27% | 0.20 | 0.34 |
| high | -55% | 0.06% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.102% | -89.6% | 875 |
| SHOP@2015-05-21 | SHOP | 0.049% | -42.9% | 1371 |
| BLNK@2018-02-14 | BLNK | 0.046% | -40.5% | 300 |
| BE@2018-07-25 | BE | -0.039% | 34.0% | 489 |
| ANAC@2010-11-24 |  | 0.038% | -33.2% | 532 |
| MRTX@2013-07-15 | MRTX | 0.037% | -32.9% | 1019 |
| AEGR@2010-10-22 | AEGR | 0.035% | -30.4% | 781 |
| GME@2004-01-02 | GME | 0.033% | -28.8% | 2249 |
| FIVN@2014-04-04 | FIVN | 0.033% | -28.7% | 1264 |
| SGMO@2004-01-02 | SGMO | -0.032% | 28.4% | 1731 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00112 | 295.4% | -0.3310% | 29.2% |  |
| 2014-01-09 | SGMO@2004-01-02 | SGMO | -0.00686 | 38.3% | -0.2627% | 23.2% |  |
| 2013-04-25 | ANGI@2011-11-17 | ANGI | -0.00857 | 28.9% | -0.2475% | 21.8% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | 0.00754 | 29.3% | 0.2207% | -19.5% |  |
| 2019-08-06 | GSKY@2018-05-24 | GSKY | -0.00612 | -34.4% | 0.2106% | -18.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1902% | -16.8% |  |
| 2015-08-06 | RDYN@2006-06-28 | CSII | 0.00841 | -20.9% | -0.1756% | 15.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00119 | 145.0% | -0.1729% | 15.3% |  |
| 2021-03-01 | APPY@2007-08-28 | RIOT | -0.00751 | 22.5% | -0.1694% | 15.0% |  |
| 2014-08-05 | ECOM@2013-05-23 | ECOM | -0.00547 | -29.7% | 0.1628% | -14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -57% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.57% against -0.49%).
- Against the market: long side -0.42% a year (Sharpe -0.25), short side -0.07% (Sharpe -0.06; positive = its names lagged the market); long share 86%. Raw: long 7.46%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | -0.64% | -0.66 | 0.34 |
| mid | -50% | 0.24% | 0.23 | 0.34 |
| high | 18% | -0.09% | -0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.052% | -10.6% | 2213 |
| CORT@2004-04-14 | CORT | -0.025% | 5.2% | 1141 |
| PRTA@2012-12-21 | PRTA | -0.025% | 5.1% | 1896 |
| UIS@2004-01-02 | UIS | 0.024% | -5.0% | 2517 |
| TDW@2004-01-02 | TDW | 0.023% | -4.7% | 1429 |
| STMP@2004-01-02 |  | 0.023% | -4.7% | 2456 |
| ANK@2004-01-02 | ATNI | -0.023% | 4.6% | 2290 |
| VRNT@2004-01-02 | VRNT | -0.022% | 4.6% | 2517 |
| GDOT@2010-07-22 | GDOT | -0.022% | 4.6% | 2517 |
| MTRX@2004-01-02 | MTRX | -0.022% | 4.5% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 230.9% | 0.2384% | -4.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1922% | 3.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1778% | 3.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00113 | 130.0% | 0.1467% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00096 | 151.2% | 0.1451% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1275% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00132 | 95.2% | 0.1256% | -2.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00118 | 89.7% | 0.1058% | -2.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00127 | 80.4% | -0.1022% | 2.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00179 | 55.7% | 0.0999% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.05 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **30,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
