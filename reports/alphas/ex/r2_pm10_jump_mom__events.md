# r2_pm10_jump_mom__events

Only stocks with a jump in the window hold a position.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.03 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 14% / 61% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.24 |
| residual Sharpe after momentum and reversal | -0.03 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.03 |
| rank IC x 100 | -0.10 | -0.04 |
| IC t-stat | -0.81 | -0.31 |
| P&L t-stat, gross, unsmoothed | -0.44 | -0.70 |
| Sharpe, gross, best-net half-life | 0.23 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **-0.03** | 0.39 | -0.04 | 0.60 |
| unsmoothed (h0) | -0.16 | -0.02 | 0.22 | -0.25 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.21 | -0.02 | 0.00 | 0.02 | 0.74 | 0.04 | 0.22 | 0.15 | -0.25 | -0.31 | -0.34 | -0.17 | 0.19 | 0.63 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.16 | -1.65% | 1.03% | 8.1% |
| 2 | -0.71 | -0.26 | -1.62% | 0.79% | 6.3% |
| 5 | -0.59 | -0.17 | -1.30% | 0.68% | 5.4% |
| 10 | -0.50 | -0.10 | -1.06% | 0.60% | 4.8% |
| 20 | -0.26 | 0.10 | -0.55% | 0.51% | 4.1% |
| 40 | -0.15 | 0.15 | -0.32% | 0.40% | 3.2% |
| 60 | -0.04 | 0.23 | -0.08% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.09 | -0.10 | -0.12 | -0.12 | -0.09 | -0.07 | -0.09 | -0.07 | -0.05 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | 0.00 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.34 | 0.05 | -0.29 | -0.92 | 0.34 | 0.05 |
| 2013 | 0.20 | 1.32 | 0.96 | 1.36 | 0.58 | 1.32 | 0.96 |
| 2014 | -0.00 | 0.79 | 0.48 | 0.66 | 0.08 | 0.79 | 0.48 |
| 2015 | 0.31 | 0.26 | 0.04 | 0.43 | -0.16 | 0.26 | 0.04 |
| 2016 | -0.57 | -2.28 | -2.60 | -1.09 | -1.77 | -2.28 | -2.60 |
| 2017 | 0.09 | 0.61 | 0.34 | 0.92 | 0.22 | 0.61 | 0.34 |
| 2018 | 0.06 | 0.58 | 0.32 | 0.16 | -0.53 | 0.58 | 0.32 |
| 2019 | -0.59 | -0.59 | -0.86 | -1.01 | -1.68 | -0.59 | -0.86 |
| 2020 | -0.35 | 0.05 | -0.15 | -1.04 | -1.38 | 0.05 | -0.15 |
| 2021 | -0.05 | 1.44 | 1.15 | -0.15 | -0.70 | 1.44 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -11% of the gross P&L (14% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.29% against 0.53%).
- Against the market: long side 0.31% a year (Sharpe 0.23), short side 0.27% (Sharpe 0.22; positive = its names lagged the market); long share 54%. Raw: long 8.11%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.07% | 0.08 | 0.34 |
| mid | 46% | 0.24% | 0.21 | 0.34 |
| high | 41% | 0.22% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.100% | 19.0% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.052% | 9.8% | 1932 |
| BLNK@2018-02-14 | BLNK | 0.045% | 8.5% | 276 |
| INHX@2004-06-04 |  | 0.043% | 8.2% | 40 |
| AVII@2004-01-02 | SRPT | 0.043% | 8.2% | 2328 |
| OMI@2004-01-02 | OMI | 0.038% | 7.2% | 2344 |
| NVAX@2004-01-02 | NVAX | 0.034% | 6.4% | 985 |
| PLUG@2004-01-02 | PLUG | 0.033% | 6.3% | 442 |
| PBYI@2012-10-19 | PBYI | -0.033% | -6.3% | 1934 |
| DFNS@2020-03-23 | IRNT | -0.032% | -6.1% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00277 | 199.7% | 0.5535% | 10.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00293 | 140.1% | 0.4106% | 7.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00205 | 145.0% | 0.2969% | 5.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00256 | 85.8% | 0.2193% | 4.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00193 | 103.9% | 0.2005% | 3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00146 | 134.8% | 0.1968% | 3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00133 | 146.0% | 0.1943% | 3.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00221 | 87.3% | 0.1931% | 3.7% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00258 | 67.1% | -0.1728% | -3.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00278 | 61.9% | 0.1721% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.62% against -0.37%).
- Against the market: long side -0.10% a year (Sharpe -0.07), short side -0.27% (Sharpe -0.17; positive = its names lagged the market); long share 26%. Raw: long 7.74%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | 0.17% | 0.17 | 0.32 |
| mid | 25% | -0.09% | -0.08 | 0.34 |
| high | 120% | -0.45% | -0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.090% | -24.2% | 1827 |
| FLGT@2016-09-29 | FLGT | -0.068% | 18.4% | 253 |
| INHX@2004-06-04 |  | 0.047% | -12.7% | 40 |
| IRTC@2016-10-20 | IRTC | 0.044% | -11.8% | 750 |
| CD@2004-01-02 | CAR | -0.043% | 11.6% | 1892 |
| APA@2004-01-02 | APA | -0.042% | 11.3% | 1485 |
| CZR@2004-01-06 | CZR | -0.039% | 10.5% | 1357 |
| VSTO@2015-02-10 | VSTO | -0.038% | 10.1% | 1070 |
| SYNA@2004-01-02 | SYNA | 0.035% | -9.3% | 2063 |
| PTLA@2013-05-22 |  | 0.034% | -9.1% | 1149 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00225 | 199.7% | 0.4503% | -12.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00321 | 140.1% | 0.4501% | -12.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00336 | 103.9% | 0.3488% | -9.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00296 | 85.8% | 0.2541% | -6.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00147 | 170.8% | -0.2507% | 6.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00081 | 295.4% | -0.2385% | 6.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00096 | 229.0% | 0.2208% | -5.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00219 | -92.8% | 0.2034% | -5.5% | yes |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00107 | 188.8% | 0.2021% | -5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00126 | 134.8% | 0.1697% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
