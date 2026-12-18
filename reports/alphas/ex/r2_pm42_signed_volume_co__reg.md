# r2_pm42_signed_volume_co__reg

Main with the 09:30-15:30 minute-bar dollar volume (no extended hours, no auction).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 13% / 32% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.05 |
| residual Sharpe after momentum and reversal | -0.19 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.15 |
| rank IC x 100 | 0.61 | 0.70 |
| IC t-stat | 3.85 | 3.35 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.16 |
| Sharpe, gross, best-net half-life | 0.32 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **-0.19** | 0.81 | 0.03 | 0.90 |
| unsmoothed (h0) | 0.22 | -0.35 | 0.69 | -0.01 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.14 | 0.02 | -0.03 | -0.02 | 0.89 | -0.05 | 0.42 | 0.17 | -0.37 | -0.38 | -0.25 | -0.28 | 0.32 | 0.86 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 0.22 | -5.96% | 6.44% | 51.1% |
| 2 | -0.48 | 0.18 | -1.79% | 2.22% | 17.6% |
| 5 | -0.18 | 0.18 | -0.70% | 1.16% | 9.2% |
| 10 | -0.05 | 0.20 | -0.18% | 0.71% | 5.6% |
| 20 | 0.04 | 0.23 | 0.16% | 0.48% | 3.8% |
| 40 | 0.12 | 0.28 | 0.45% | 0.37% | 3.0% |
| 60 | 0.17 | 0.32 | 0.65% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.55 | 0.59 | 0.59 | 0.55 | 0.58 | 0.57 | 0.57 | 0.63 | 0.60 | 0.61 | 0.62 | 0.59 | 0.59 | 0.59 | 0.56 | 0.65 | 0.67 | 0.64 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.35 | 0.13 | -0.66 | -3.48 | 0.35 | 0.13 |
| 2013 | 0.33 | 0.78 | 0.51 | 0.28 | -3.27 | 0.78 | 0.51 |
| 2014 | 0.45 | -0.23 | -0.50 | 0.48 | -2.81 | -0.23 | -0.50 |
| 2015 | 1.54 | 1.49 | 1.35 | 1.19 | -0.48 | 1.49 | 1.35 |
| 2016 | -0.13 | -1.46 | -1.63 | -1.25 | -3.81 | -1.46 | -1.63 |
| 2017 | 0.81 | 0.72 | 0.53 | 1.02 | -1.39 | 0.72 | 0.53 |
| 2018 | 0.94 | 0.85 | 0.68 | 0.99 | -1.20 | 0.85 | 0.68 |
| 2019 | 0.16 | -0.78 | -0.93 | -0.80 | -2.87 | -0.78 | -0.93 |
| 2020 | 0.78 | 0.30 | 0.20 | -0.08 | -1.24 | 0.30 | 0.20 |
| 2021 | 1.05 | 1.25 | 1.10 | 1.09 | -0.89 | 1.25 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -121% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.24% against 1.24%).
- Against the market: long side 1.04% a year (Sharpe 0.53), short side 0.21% (Sharpe 0.11; positive = its names lagged the market); long share 83%. Raw: long 8.90%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.22% | -0.18 | 0.30 |
| mid | 81% | 1.00% | 0.62 | 0.34 |
| high | 37% | 0.46% | 0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.055% | 4.4% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.044% | 3.6% | 1524 |
| RNG@2013-09-27 | RNG | 0.043% | 3.5% | 1389 |
| AVII@2004-01-02 | SRPT | 0.039% | 3.2% | 2101 |
| WLT@2004-01-02 | WLT | 0.038% | 3.1% | 670 |
| ARIA@2004-01-02 |  | 0.036% | 2.9% | 1257 |
| LNG@2004-01-02 | LNG | 0.036% | 2.9% | 2517 |
| CROX@2006-02-08 | CROX | 0.035% | 2.8% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.035% | 2.8% | 985 |
| ETSY@2015-04-16 | ETSY | 0.034% | 2.7% | 1222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2160% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00114 | 170.8% | -0.1943% | -1.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00180 | -85.4% | -0.1535% | -1.2% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00119 | 124.5% | 0.1481% | 1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00202 | 69.2% | 0.1399% | 1.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00240 | 55.9% | 0.1340% | 1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00123 | 108.3% | 0.1328% | 1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00151 | 87.7% | -0.1324% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00126 | 98.0% | 0.1230% | 1.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00133 | 92.5% | -0.1230% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -228% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.70% against 0.73%).
- Against the market: long side 0.87% a year (Sharpe 0.51), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 117%. Raw: long 8.73%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.31% | -0.30 | 0.30 |
| mid | 103% | 0.75% | 0.54 | 0.34 |
| high | 39% | 0.29% | 0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.042% | 5.8% | 2517 |
| LL@2007-11-09 | LL | 0.039% | 5.3% | 2075 |
| PENN@2004-01-02 | PENN | 0.036% | 4.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.035% | 4.8% | 1684 |
| SAM@2004-01-02 | SAM | 0.034% | 4.7% | 2517 |
| RNG@2013-09-27 | RNG | 0.032% | 4.4% | 1389 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 4.4% | 2109 |
| CATM@2007-12-11 |  | -0.032% | -4.4% | 2269 |
| ADPT@2014-06-25 | ADPT | 0.030% | 4.1% | 215 |
| VVUS@2004-01-02 | VVUS | 0.030% | 4.1% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00236 | 77.5% | 0.1827% | 2.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00132 | 124.5% | 0.1643% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1583% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1493% | -2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00112 | 114.4% | -0.1277% | -1.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00142 | -86.4% | 0.1223% | 1.7% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00147 | 83.0% | -0.1219% | -1.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00109 | 108.3% | 0.1180% | 1.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00142 | 81.1% | -0.1152% | -1.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00141 | 81.6% | 0.1147% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.65 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **36,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
