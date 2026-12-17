# r2_pm10_jump_mom__w21

Jumps of the last month only (t-21..t-3).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.23 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1558% / 15% / -2120% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0036 / -2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 0.07% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.62 | -0.49 |
| residual Sharpe after momentum and reversal | -0.23 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.06 |
| rank IC x 100 | -0.05 | -0.00 |
| IC t-stat | -0.49 | -0.01 |
| P&L t-stat, gross, unsmoothed | -1.84 | -1.55 |
| Sharpe, gross, best-net half-life | -0.01 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **-0.23** | 0.34 | -0.08 | 0.48 |
| unsmoothed (h0) | -0.62 | -0.36 | 0.08 | -0.34 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.22 | 0.11 | 0.04 | -0.01 | -0.07 | 0.64 | 0.09 | 0.17 | 0.20 | -0.24 | -0.29 | -0.29 | -0.12 | 0.13 | 0.52 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | -0.62 | -4.22% | 2.38% | 18.9% |
| 2 | -1.47 | -0.68 | -3.54% | 1.65% | 13.1% |
| 5 | -1.34 | -0.65 | -3.02% | 1.31% | 10.4% |
| 10 | -1.11 | -0.53 | -2.41% | 1.01% | 8.0% |
| 20 | -0.80 | -0.33 | -1.71% | 0.74% | 5.9% |
| 40 | -0.47 | -0.10 | -1.04% | 0.57% | 4.5% |
| 60 | -0.33 | -0.01 | -0.76% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.04 | -0.06 | -0.07 | -0.03 | -0.01 | -0.02 | -0.11 | -0.12 | -0.10 | -0.03 | -0.02 | -0.05 | 0.01 | -0.01 | -0.03 | -0.02 | -0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.50 | -0.44 | -0.85 | -2.49 | -4.02 | -0.44 | -0.85 |
| 2013 | -0.43 | 1.70 | 1.25 | 1.48 | -0.25 | 1.70 | 1.25 |
| 2014 | -0.12 | 0.53 | 0.18 | -1.20 | -2.32 | 0.53 | 0.18 |
| 2015 | 0.26 | -0.02 | -0.30 | 0.73 | -0.55 | -0.02 | -0.30 |
| 2016 | 0.14 | -1.43 | -1.84 | -0.66 | -1.93 | -1.43 | -1.84 |
| 2017 | 0.09 | 0.78 | 0.42 | 0.71 | -0.84 | 0.78 | 0.42 |
| 2018 | 0.25 | 0.20 | -0.15 | -0.86 | -2.42 | 0.20 | -0.15 |
| 2019 | 0.22 | -0.78 | -1.15 | -0.60 | -1.82 | -0.78 | -1.15 |
| 2020 | -0.42 | -0.73 | -0.97 | -1.02 | -1.57 | -0.73 | -0.97 |
| 2021 | -0.00 | 0.78 | 0.47 | -1.41 | -2.29 | 0.78 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: 1558% of the gross P&L (15% of the absolute contributions); top 10 names: -2120%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.13% against -0.01%).
- Against the market: long side -0.05% a year (Sharpe -0.03), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share -209%. Raw: long 7.77%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1550% | 0.19% | 0.21 | 0.33 |
| mid | 104% | -0.01% | -0.01 | 0.34 |
| high | 1546% | -0.19% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.123% | -1000.5% | 2285 |
| MOXC@2016-11-15 | MOXC | 0.058% | -473.1% | 85 |
| GERN@2004-01-02 | GERN | -0.056% | 459.1% | 81 |
| PRTA@2012-12-21 | PRTA | 0.051% | -415.5% | 1932 |
| MSTR@2004-01-02 | MSTR | 0.051% | -414.8% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.048% | 394.3% | 42 |
| NVAX@2004-01-02 | NVAX | 0.040% | -326.3% | 985 |
| SOLR@2008-07-24 |  | 0.040% | -322.5% | 506 |
| IRTC@2016-10-20 | IRTC | 0.039% | -314.2% | 1048 |
| ALLK@2018-07-19 | ALLK | -0.036% | 293.2% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00138 | 295.4% | -0.4089% | 333.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00384 | 103.9% | 0.3987% | -325.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00532 | -62.9% | -0.3346% | 272.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00118 | 229.0% | 0.2704% | -220.6% |  |
| 2020-04-08 | EFC@2010-10-08 | EFC | -0.00337 | 74.7% | -0.2516% | 205.2% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00668 | -35.6% | 0.2381% | -194.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00304 | 76.3% | 0.2323% | -189.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00162 | 134.8% | 0.2187% | -178.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00600 | 36.0% | 0.2163% | -176.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00187 | 110.5% | -0.2064% | 168.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.62

- Top 1% of name-days: 75% of the gross P&L (21% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.74 (return a year -1.80% against -1.59%).
- Against the market: long side -0.59% a year (Sharpe -0.35), short side -1.00% (Sharpe -0.56; positive = its names lagged the market); long share 37%. Raw: long 7.26%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.27% | -0.22 | 0.33 |
| mid | 21% | -0.33% | -0.27 | 0.34 |
| high | 62% | -0.98% | -0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.157% | -9.9% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.091% | -5.7% | 1742 |
| AVII@2004-01-02 | SRPT | -0.057% | 3.6% | 2328 |
| PTCT@2013-06-20 | PTCT | -0.053% | 3.3% | 1826 |
| WVE@2015-11-11 | WVE | 0.051% | -3.2% | 632 |
| AAOI@2013-09-26 | AAOI | 0.050% | -3.2% | 1532 |
| MRTX@2013-07-15 | MRTX | 0.050% | -3.1% | 1091 |
| CZR@2004-01-06 | CZR | -0.050% | 3.1% | 2162 |
| LL@2007-11-09 | LL | -0.048% | 3.0% | 2075 |
| EBS@2006-11-15 | EBS | -0.047% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00435 | 230.9% | 1.0040% | -6.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00500 | 134.8% | 0.6736% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00482 | 92.7% | 0.4468% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00352 | 103.9% | 0.3661% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00361 | -92.8% | 0.3352% | -2.1% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00461 | 67.9% | 0.3132% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00183 | 170.8% | -0.3125% | 2.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00452 | 65.4% | 0.2955% | -1.9% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.00581 | -45.4% | -0.2639% | 1.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00110 | 229.0% | 0.2516% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.01 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
