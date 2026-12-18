# r2_fc6_sue_streak__xsue

The main score minus its cross-sectional fit on the rank of the latest EPS SUE (held 60): what the run adds beyond the surprise itself.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.20 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.33 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -242% / 12% / -27% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.06 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.04 | -0.13 |
| residual Sharpe after momentum and reversal | 0.20 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.18 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.49 | 0.61 |
| P&L t-stat, gross, unsmoothed | 0.11 | -0.41 |
| Sharpe, gross, best-net half-life | 0.08 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.19 | **0.20** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.04 | 0.02 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.01 | 0.07 | -0.03 | -0.00 | -0.03 | 0.01 | 0.24 | -0.08 | -0.02 | -0.07 | 0.06 | -0.15 | 0.04 | 0.11 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.04 | -1.15% | 0.93% | 7.4% |
| 2 | -0.80 | 0.05 | -0.83% | 0.63% | 5.0% |
| 5 | -0.63 | 0.11 | -0.65% | 0.52% | 4.1% |
| 10 | -0.45 | 0.19 | -0.48% | 0.44% | 3.5% |
| 20 | -0.53 | 0.08 | -0.56% | 0.40% | 3.1% |
| 40 | -0.53 | 0.02 | -0.59% | 0.36% | 2.9% |
| 60 | -0.43 | 0.08 | -0.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.08 | 0.10 | 0.08 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.12 | 0.11 | 0.11 | 0.13 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -1.24 | -1.89 | -1.79 | -3.04 | -1.24 | -1.77 |
| 2013 | -0.30 | -1.83 | -2.57 | -2.11 | -3.53 | -2.25 | -2.86 |
| 2014 | -0.06 | 0.83 | -0.00 | 0.48 | -0.95 | -0.46 | -1.05 |
| 2015 | -0.11 | 1.13 | 0.37 | -0.31 | -1.60 | 2.06 | 1.44 |
| 2016 | -0.20 | -1.03 | -1.69 | -1.22 | -2.36 | -0.78 | -1.30 |
| 2017 | -0.09 | -1.62 | -2.35 | -2.24 | -3.63 | -1.35 | -1.92 |
| 2018 | 0.45 | 2.71 | 2.03 | 2.11 | 0.83 | 2.12 | 1.57 |
| 2019 | 0.16 | -0.80 | -1.46 | 0.19 | -1.03 | -0.26 | -0.77 |
| 2020 | 0.05 | 0.65 | 0.10 | 0.43 | -0.43 | 0.00 | -0.45 |
| 2021 | 0.54 | 2.19 | 1.67 | 3.04 | 2.07 | 2.04 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.19

- Top 1% of name-days: -242% of the gross P&L (12% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.34% against 0.21%).
- Against the market: long side 0.52% a year (Sharpe 0.68), short side -0.33% (Sharpe -0.46; positive = its names lagged the market); long share 275%. Raw: long 8.40%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.09% | 0.13 | 0.32 |
| mid | 205% | 0.42% | 0.62 | 0.33 |
| high | -149% | -0.31% | -0.49 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.036% | 17.6% | 2499 |
| IMMU@2004-01-02 |  | -0.036% | -17.6% | 925 |
| PAYC@2014-04-15 | PAYC | 0.034% | 16.3% | 1676 |
| GME@2004-01-02 | GME | -0.033% | -16.2% | 2077 |
| PANW@2012-07-20 | PANW | -0.031% | -15.1% | 2038 |
| PBYI@2012-10-19 | PBYI | 0.029% | 14.2% | 1951 |
| FSLR@2006-11-17 | FSLR | -0.028% | -13.4% | 2510 |
| W@2014-10-02 | W | -0.027% | -13.2% | 1545 |
| OIS@2004-01-02 | OIS | 0.026% | 12.8% | 2075 |
| PVH@2004-01-02 | PVH | -0.026% | -12.6% | 2507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00108 | 199.7% | -0.2166% | -10.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2122% | 10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1922% | -9.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1623% | -7.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1539% | -7.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00050 | 281.1% | -0.1393% | -6.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1334% | -6.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00114 | 108.0% | -0.1234% | -6.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00121 | 96.0% | -0.1160% | -5.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00203 | 54.5% | 0.1106% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -837% of the gross P&L (11% of the absolute contributions); top 10 names: 192%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.15% against 0.04%).
- Against the market: long side 0.64% a year (Sharpe 0.79), short side -0.61% (Sharpe -0.78; positive = its names lagged the market); long share 2378%. Raw: long 8.51%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.04% | 0.06 | 0.31 |
| mid | 742% | 0.27% | 0.40 | 0.33 |
| high | -753% | -0.27% | -0.44 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.049% | 135.1% | 1782 |
| GME@2004-01-02 | GME | -0.044% | -119.9% | 1858 |
| OIS@2004-01-02 | OIS | 0.032% | 88.0% | 1876 |
| PAYC@2014-04-15 | PAYC | 0.032% | 87.0% | 1585 |
| PBF@2012-12-13 | PBF | 0.031% | 84.7% | 1556 |
| W@2014-10-02 | W | -0.029% | -80.9% | 1413 |
| SGMS@2004-01-02 | SGMS | 0.027% | 74.7% | 2247 |
| TSRO@2012-06-28 |  | -0.027% | -73.6% | 1275 |
| ACAD@2004-05-27 | ACAD | -0.026% | -71.7% | 1874 |
| AIR@2004-01-02 | AIR | 0.025% | 68.6% | 2280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00089 | 295.4% | 0.2626% | 72.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00109 | 199.7% | -0.2179% | -59.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1986% | -54.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00105 | 151.2% | -0.1592% | -43.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00120 | 112.2% | -0.1346% | -37.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1330% | -36.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00047 | 281.1% | -0.1325% | -36.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00118 | 108.0% | -0.1276% | -35.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00185 | 68.1% | -0.1262% | -34.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1241% | -34.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.14 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **48,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
