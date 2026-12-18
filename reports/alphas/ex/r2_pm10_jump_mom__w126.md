# r2_pm10_jump_mom__w126

Jumps of the last six months (t-126..t-3).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 14% / 77% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.12 |
| residual Sharpe after momentum and reversal | -0.07 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.06 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 0.73 | 1.05 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.34 |
| Sharpe, gross, best-net half-life | 0.25 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **-0.07** | 0.43 | -0.02 | 0.66 |
| unsmoothed (h0) | -0.03 | 0.01 | 0.31 | -0.20 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.25 | -0.03 | -0.01 | 0.02 | 0.79 | 0.01 | 0.23 | 0.14 | -0.27 | -0.31 | -0.32 | -0.32 | 0.16 | 0.69 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.03 | -1.03% | 0.72% | 5.7% |
| 2 | -0.34 | 0.01 | -0.77% | 0.53% | 4.2% |
| 5 | -0.29 | 0.03 | -0.63% | 0.46% | 3.6% |
| 10 | -0.20 | 0.09 | -0.45% | 0.41% | 3.2% |
| 20 | -0.10 | 0.18 | -0.22% | 0.37% | 2.9% |
| 40 | -0.02 | 0.23 | -0.04% | 0.34% | 2.7% |
| 60 | 0.01 | 0.25 | 0.02% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.06 | 0.07 | 0.09 | 0.07 | 0.07 | 0.08 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.09 | 0.11 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.34 | 0.07 | 0.07 | -0.44 | 0.34 | 0.07 |
| 2013 | 0.34 | 1.18 | 0.86 | 1.41 | 0.81 | 1.18 | 0.86 |
| 2014 | 0.05 | 0.85 | 0.54 | 0.71 | 0.23 | 0.85 | 0.54 |
| 2015 | 0.49 | 0.42 | 0.23 | 0.23 | -0.17 | 0.42 | 0.23 |
| 2016 | -0.54 | -1.92 | -2.20 | -2.08 | -2.65 | -1.92 | -2.20 |
| 2017 | 0.24 | 0.58 | 0.34 | 1.01 | 0.56 | 0.58 | 0.34 |
| 2018 | 0.44 | 0.25 | 0.02 | 1.13 | 0.66 | 0.25 | 0.02 |
| 2019 | -0.23 | -0.40 | -0.64 | -0.73 | -1.21 | -0.40 | -0.64 |
| 2020 | -0.26 | 0.02 | -0.19 | -1.09 | -1.37 | 0.02 | -0.19 |
| 2021 | 0.17 | 1.33 | 1.09 | 0.36 | -0.04 | 1.33 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -5% of the gross P&L (14% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.34% against 0.59%).
- Against the market: long side 0.36% a year (Sharpe 0.24), short side 0.27% (Sharpe 0.22; positive = its names lagged the market); long share 58%. Raw: long 8.20%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.08% | 0.09 | 0.34 |
| mid | 50% | 0.30% | 0.25 | 0.34 |
| high | 37% | 0.22% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.089% | 15.1% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.055% | 9.3% | 336 |
| PRTA@2012-12-21 | PRTA | 0.050% | 8.5% | 1911 |
| OMI@2004-01-02 | OMI | 0.047% | 7.9% | 2367 |
| INHX@2004-06-04 |  | 0.038% | 6.4% | 40 |
| AMD@2004-01-02 | AMD | 0.038% | 6.4% | 1532 |
| NVAX@2004-01-02 | NVAX | 0.036% | 6.0% | 985 |
| ACAD@2004-05-27 | ACAD | 0.035% | 6.0% | 2245 |
| AVII@2004-01-02 | SRPT | 0.034% | 5.8% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.034% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00190 | 199.7% | 0.3788% | 6.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00257 | 140.1% | 0.3602% | 6.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00182 | 145.0% | 0.2639% | 4.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00259 | 85.8% | 0.2219% | 3.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00074 | 281.1% | 0.2093% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1848% | 3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00177 | 103.9% | 0.1842% | 3.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00293 | 61.9% | 0.1812% | 3.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00165 | 109.7% | 0.1805% | 3.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00180 | 96.0% | -0.1729% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 686% of the gross P&L (13% of the absolute contributions); top 10 names: -479%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.26% against -0.06%).
- Against the market: long side 0.05% a year (Sharpe 0.04), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share -196%. Raw: long 7.89%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -144% | 0.09% | 0.10 | 0.33 |
| mid | 72% | -0.04% | -0.04 | 0.34 |
| high | 172% | -0.10% | -0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.094% | -156.9% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.051% | -84.8% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.042% | -69.9% | 2014 |
| OMI@2004-01-02 | OMI | 0.039% | -65.0% | 2367 |
| YELL@2004-01-02 | YRCW | -0.038% | 63.3% | 1386 |
| IRTC@2016-10-20 | IRTC | 0.036% | -60.9% | 1048 |
| PBYI@2012-10-19 | PBYI | -0.036% | 60.1% | 1951 |
| BLNK@2018-02-14 | BLNK | 0.034% | -57.4% | 336 |
| ESPR@2013-06-26 | ESPR | 0.034% | -57.3% | 1762 |
| CVNA@2017-04-28 | CVNA | 0.030% | -50.7% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00159 | 199.7% | 0.3176% | -53.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2912% | 48.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00181 | 140.1% | 0.2536% | -42.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00170 | 134.8% | 0.2297% | -38.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00129 | 170.8% | -0.2206% | 37.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00210 | 103.9% | 0.2179% | -36.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2014% | 33.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1645% | -27.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00189 | 85.8% | 0.1620% | -27.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00166 | 96.0% | -0.1589% | 26.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **7,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
