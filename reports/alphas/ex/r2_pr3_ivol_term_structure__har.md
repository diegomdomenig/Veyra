# r2_pr3_ivol_term_structure__har

Minus ln iv_21 above its pooled HAR forecast made 21 sessions earlier.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.36 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.23 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 15% / 63% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.16.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.11 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.08 | -0.16 |
| residual Sharpe after momentum and reversal | 0.36 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.11 |
| rank IC x 100 | 0.15 | 0.32 |
| IC t-stat | 2.40 | 3.93 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.55 |
| Sharpe, gross, best-net half-life | 0.39 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.42 | **0.36** | 0.09 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.08 | -0.13 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.33 | -0.09 | 0.02 | 0.26 | 0.26 | -0.00 | 0.16 | -0.24 | -0.13 | -0.24 | -0.29 | -0.18 | 0.15 | 0.29 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | -0.08 | -3.39% | 3.03% | 24.1% |
| 2 | -1.42 | 0.04 | -1.94% | 1.75% | 13.9% |
| 5 | -0.86 | 0.25 | -1.25% | 1.36% | 10.8% |
| 10 | -0.48 | 0.39 | -0.75% | 1.11% | 8.8% |
| 20 | -0.25 | 0.42 | -0.42% | 0.90% | 7.1% |
| 40 | -0.10 | 0.42 | -0.19% | 0.73% | 5.8% |
| 60 | -0.07 | 0.39 | -0.14% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.08 | 0.13 | 0.16 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.09 | 0.07 | 0.08 | 0.09 | 0.06 | 0.05 | 0.03 | 0.03 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -0.04 | -0.80 | 0.74 | -2.58 | -0.23 | -0.89 |
| 2013 | 0.09 | 0.14 | -0.75 | -0.42 | -3.98 | 0.37 | -0.40 |
| 2014 | 0.30 | 2.04 | 1.32 | 0.07 | -2.99 | 2.08 | 1.46 |
| 2015 | 0.05 | 1.34 | 0.78 | -0.20 | -3.09 | 1.30 | 0.84 |
| 2016 | 0.28 | -0.95 | -1.52 | -0.93 | -3.71 | -0.80 | -1.28 |
| 2017 | 0.46 | 0.17 | -0.50 | 1.28 | -2.09 | 0.02 | -0.59 |
| 2018 | -0.09 | 1.29 | 0.62 | -1.66 | -4.69 | 1.21 | 0.64 |
| 2019 | 0.12 | -0.29 | -1.02 | -0.49 | -3.27 | -0.46 | -1.10 |
| 2020 | 0.35 | 0.90 | 0.59 | 0.89 | -0.50 | 0.86 | 0.56 |
| 2021 | -0.22 | -0.11 | -0.47 | -0.86 | -3.07 | -0.16 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.42

- Top 1% of name-days: 150% of the gross P&L (15% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.41% against 0.79%).
- Against the market: long side 0.98% a year (Sharpe 0.71), short side -0.14% (Sharpe -0.17; positive = its names lagged the market); long share 116%. Raw: long 8.78%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.24% | -0.23 | 0.33 |
| mid | 48% | 0.38% | 0.38 | 0.33 |
| high | 82% | 0.65% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.110% | 13.9% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.092% | 11.7% | 985 |
| AMC@2013-12-18 | AMC | 0.054% | 6.8% | 1380 |
| AVN@2004-01-02 |  | 0.049% | 6.3% | 169 |
| IMMU@2004-01-02 |  | 0.049% | 6.2% | 815 |
| ITCI@2014-01-31 | ITCI | 0.048% | 6.2% | 1484 |
| TTD@2016-09-21 | TTD | 0.047% | 6.0% | 959 |
| RUBI@2014-04-02 | MGNI | -0.046% | -5.9% | 708 |
| GEB@2004-01-02 | INO | 0.046% | 5.8% | 1194 |
| NABI@2004-01-02 | VXRT | 0.044% | 5.5% | 316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00280 | 199.7% | 0.5596% | 7.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00322 | 145.0% | 0.4661% | 5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00130 | 295.4% | 0.3829% | 4.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00141 | 229.0% | 0.3220% | 4.1% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00419 | 67.1% | 0.2813% | 3.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00353 | 78.6% | 0.2776% | 3.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00323 | 85.3% | 0.2758% | 3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00166 | 151.2% | 0.2510% | 3.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00238 | 96.0% | 0.2280% | 2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00236 | 95.2% | 0.2248% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 361% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.10% against -0.10%).
- Against the market: long side 0.45% a year (Sharpe 0.51), short side -0.53% (Sharpe -0.68; positive = its names lagged the market); long share -562%. Raw: long 8.27%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 319% | -0.33% | -0.41 | 0.33 |
| mid | -229% | 0.24% | 0.30 | 0.33 |
| high | 11% | -0.01% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.045% | -43.0% | 985 |
| OSTK@2004-01-02 | OSTK | -0.039% | 37.3% | 2181 |
| ACAD@2004-05-27 | ACAD | 0.034% | -32.6% | 2134 |
| AVII@2004-01-02 | SRPT | 0.034% | -32.2% | 2328 |
| IRBT@2005-11-09 | IRBT | -0.031% | 30.1% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.031% | 29.7% | 1631 |
| INSM@2004-01-02 | INSM | -0.029% | 27.5% | 1944 |
| WVE@2015-11-11 | WVE | 0.029% | -27.4% | 521 |
| OMI@2004-01-02 | OMI | 0.028% | -26.6% | 2367 |
| CWH@2016-10-07 | CWH | -0.028% | 26.5% | 959 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 230.9% | -0.2502% | 24.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00141 | 145.0% | 0.2038% | -19.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00100 | 199.7% | 0.2007% | -19.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00095 | 170.8% | -0.1630% | 15.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1361% | 13.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00137 | 98.0% | 0.1342% | -12.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00208 | -64.0% | -0.1334% | 12.8% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00206 | -64.7% | -0.1331% | 12.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00151 | 81.4% | 0.1232% | -11.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00227 | 47.3% | 0.1076% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.25 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
