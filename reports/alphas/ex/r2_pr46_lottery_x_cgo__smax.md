# r2_pr46_lottery_x_cgo__smax

xr(SMAX) x xr(CGO): the MAX component alone.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4613% / 15% / -2015% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.21 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.41 | -0.43 |
| residual Sharpe after momentum and reversal | -0.10 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | -0.23 |
| rank IC x 100 | -0.00 | -0.09 |
| IC t-stat | -0.03 | -1.48 |
| P&L t-stat, gross, unsmoothed | -1.17 | -1.29 |
| Sharpe, gross, best-net half-life | 0.01 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **-0.10** | 0.06 | 0.02 | 0.03 |
| unsmoothed (h0) | -0.41 | -0.67 | 0.04 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.06 | 0.03 | -0.01 | 0.06 | 0.11 | -0.03 | 0.17 | 0.05 | -0.10 | -0.07 | 0.02 | 0.02 | 0.13 | 0.07 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.10 | -0.41 | -4.16% | 3.36% | 26.7% |
| 2 | -1.90 | -0.37 | -2.56% | 1.81% | 14.3% |
| 5 | -1.55 | -0.34 | -2.08% | 1.37% | 10.9% |
| 10 | -1.21 | -0.20 | -1.65% | 1.13% | 8.9% |
| 20 | -0.90 | -0.07 | -1.27% | 0.92% | 7.3% |
| 40 | -0.67 | -0.01 | -1.00% | 0.75% | 5.9% |
| 60 | -0.56 | 0.01 | -0.90% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.00 | -0.01 | 0.01 | -0.01 | -0.02 | -0.04 | -0.06 | -0.04 | -0.02 | 0.01 | -0.00 | -0.01 | -0.01 | 0.02 | 0.05 | 0.07 | 0.06 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.11 | 0.50 | 0.72 | -2.54 | 1.11 | 0.50 |
| 2013 | 0.08 | -0.65 | -1.31 | -0.98 | -4.28 | -0.65 | -1.31 |
| 2014 | 0.16 | -1.20 | -1.88 | 0.10 | -3.50 | -1.20 | -1.88 |
| 2015 | 0.12 | 0.95 | 0.34 | 0.15 | -2.67 | 0.95 | 0.34 |
| 2016 | -0.13 | -0.65 | -1.23 | -0.21 | -3.18 | -0.65 | -1.23 |
| 2017 | -0.15 | -1.00 | -1.67 | -1.74 | -5.29 | -1.00 | -1.67 |
| 2018 | -0.10 | -0.09 | -0.73 | -0.45 | -3.87 | -0.09 | -0.73 |
| 2019 | 0.06 | 0.61 | 0.04 | 0.16 | -2.93 | 0.61 | 0.04 |
| 2020 | -0.31 | 0.13 | -0.30 | -1.09 | -2.73 | 0.13 | -0.30 |
| 2021 | 0.11 | 0.35 | -0.16 | -0.38 | -2.85 | 0.35 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -4613% of the gross P&L (15% of the absolute contributions); top 10 names: -2015%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.21% against 0.01%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share -383%. Raw: long 7.88%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -259% | -0.03% | -0.03 | 0.36 |
| mid | 1461% | 0.20% | 0.19 | 0.33 |
| high | -1102% | -0.15% | -0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.081% | -606.6% | 2328 |
| GME@2004-01-02 | GME | -0.073% | -543.4% | 2285 |
| MARA@2014-07-28 | MARA | -0.070% | -523.7% | 251 |
| NVAX@2004-01-02 | NVAX | -0.056% | -422.0% | 985 |
| ICPT@2012-10-11 | ICPT | 0.050% | 375.6% | 2014 |
| GPAC@2015-10-29 | PRPL | 0.047% | 352.8% | 442 |
| WTW@2004-01-02 | WW | -0.045% | -337.5% | 2411 |
| FTSV@2018-06-28 |  | -0.041% | -304.3% | 62 |
| UBNT@2011-10-14 | UI | -0.037% | -279.0% | 2307 |
| ESPR@2013-06-26 | ESPR | 0.037% | 273.5% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00441 | 199.7% | -0.8804% | -659.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00133 | 281.1% | 0.3752% | 281.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00315 | -91.8% | 0.2890% | 216.6% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00238 | 110.5% | 0.2626% | 196.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00420 | 61.9% | -0.2600% | -194.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00176 | 145.0% | -0.2544% | -190.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00486 | 51.3% | -0.2491% | -186.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00176 | 140.1% | 0.2461% | 184.4% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00494 | 47.2% | -0.2330% | -174.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00249 | 86.9% | -0.2164% | -162.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 98% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.50% against -0.55%).
- Against the market: long side -0.25% a year (Sharpe -0.29), short side -0.30% (Sharpe -0.35; positive = its names lagged the market); long share 46%. Raw: long 7.64%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | -0.53% | -0.49 | 0.35 |
| mid | -14% | 0.07% | 0.10 | 0.33 |
| high | 17% | -0.09% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HEES@2006-01-31 | HEES | -0.030% | 5.5% | 2412 |
| TLRY@2018-07-19 | TLRY | -0.030% | 5.5% | 588 |
| EHTH@2006-10-13 | EHTH | -0.029% | 5.4% | 1824 |
| ACAD@2004-05-27 | ACAD | -0.029% | 5.3% | 2244 |
| IMMU@2004-01-02 |  | 0.029% | -5.3% | 921 |
| AXK@2004-01-02 | AXDX | -0.028% | 5.2% | 1302 |
| INSP@2004-01-02 | BCOR | -0.028% | 5.2% | 2517 |
| UIS@2004-01-02 | UIS | 0.028% | -5.1% | 2517 |
| CRBP@2015-04-16 | CRBP | -0.027% | 4.9% | 859 |
| ICPT@2012-10-11 | ICPT | 0.026% | -4.8% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00124 | 199.7% | -0.2468% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 230.9% | -0.2093% | 3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00102 | 172.2% | -0.1758% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1619% | -3.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00057 | 281.1% | 0.1591% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1430% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1326% | -2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00102 | 119.6% | -0.1214% | 2.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00127 | 95.1% | -0.1205% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00084 | 140.1% | 0.1173% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.06 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **27,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
