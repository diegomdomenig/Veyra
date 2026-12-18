# r2_fc8_profit_trend__op

The same slope on op_income_q / assets[1] (FC8 b; covers more firms).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 14% / 256% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | -0.20 |
| residual Sharpe after momentum and reversal | -0.12 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.14 |
| rank IC x 100 | 0.35 | 0.36 |
| IC t-stat | 3.78 | 3.36 |
| P&L t-stat, gross, unsmoothed | 0.08 | -0.63 |
| Sharpe, gross, best-net half-life | 0.08 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **-0.12** | 0.21 | -0.00 | 0.26 |
| unsmoothed (h0) | 0.02 | -0.31 | 0.27 | 0.02 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.08 | 0.04 | -0.01 | -0.01 | 0.48 | 0.01 | 0.38 | 0.07 | -0.22 | -0.21 | -0.06 | -0.16 | 0.40 | 0.38 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.02 | -0.63% | 0.43% | 3.4% |
| 2 | -0.35 | -0.03 | -0.67% | 0.37% | 2.9% |
| 5 | -0.37 | -0.06 | -0.71% | 0.35% | 2.7% |
| 10 | -0.39 | -0.08 | -0.74% | 0.33% | 2.6% |
| 20 | -0.39 | -0.08 | -0.72% | 0.32% | 2.5% |
| 40 | -0.32 | -0.02 | -0.59% | 0.31% | 2.5% |
| 60 | -0.22 | 0.08 | -0.41% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.34 | 0.32 | 0.31 | 0.30 | 0.30 | 0.30 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 | 0.25 | 0.26 | 0.26 | 0.26 | 0.27 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | 1.09 | 0.78 | 1.14 | 0.76 | 1.09 | 0.78 |
| 2013 | 0.15 | 0.34 | -0.07 | -0.40 | -0.92 | 0.34 | -0.07 |
| 2014 | 0.44 | 0.72 | 0.30 | 0.79 | 0.30 | 0.72 | 0.30 |
| 2015 | 1.00 | 1.35 | 1.07 | 1.23 | 0.89 | 1.35 | 1.07 |
| 2016 | 0.01 | -2.04 | -2.32 | -1.93 | -2.28 | -2.04 | -2.32 |
| 2017 | 0.67 | -0.81 | -1.11 | -0.19 | -0.58 | -0.81 | -1.11 |
| 2018 | 0.08 | 0.63 | 0.31 | -0.19 | -0.60 | 0.63 | 0.31 |
| 2019 | -0.32 | -1.15 | -1.48 | -0.82 | -1.17 | -1.15 | -1.48 |
| 2020 | 0.16 | -0.06 | -0.34 | -0.30 | -0.55 | -0.06 | -0.34 |
| 2021 | 0.36 | 0.85 | 0.59 | 1.06 | 0.72 | 0.85 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -83% of the gross P&L (14% of the absolute contributions); top 10 names: 256%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.23% against 0.15%).
- Against the market: long side 0.15% a year (Sharpe 0.07), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 95%. Raw: long 8.01%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -254% | -0.39% | -0.39 | 0.32 |
| mid | 128% | 0.19% | 0.19 | 0.33 |
| high | 226% | 0.34% | 0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.089% | 58.5% | 2205 |
| ANR@2005-02-15 | ANR | 0.077% | 50.8% | 564 |
| ENPH@2012-03-30 | ENPH | 0.064% | 42.2% | 705 |
| IMMU@2004-01-02 |  | -0.064% | -42.0% | 926 |
| ALNY@2004-05-28 | ALNY | -0.061% | -40.5% | 2364 |
| VRTX@2004-01-02 | VRTX | 0.059% | 38.9% | 2481 |
| WTW@2004-01-02 | WW | 0.057% | 37.6% | 2257 |
| SIG@2004-11-16 | SIG | 0.057% | 37.5% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.056% | 36.9% | 2113 |
| EXAS@2004-01-02 | EXAS | 0.055% | 36.5% | 2118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01069 | 55.4% | 0.5921% | 39.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00168 | 295.4% | 0.4965% | 32.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00173 | 193.5% | -0.3351% | -22.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00167 | 171.6% | -0.2873% | -19.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00166 | 170.8% | -0.2831% | -18.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00155 | 168.1% | -0.2607% | -17.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2565% | -16.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00206 | 112.4% | 0.2313% | 15.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00226 | 95.2% | -0.2155% | -14.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00153 | 130.4% | 0.2001% | 13.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1474% of the gross P&L (13% of the absolute contributions); top 10 names: 244%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.05%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 0.12% (Sharpe 0.07; positive = its names lagged the market); long share -115%. Raw: long 7.79%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -834% | -0.39% | -0.38 | 0.31 |
| mid | 488% | 0.23% | 0.22 | 0.33 |
| high | 445% | 0.21% | 0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.072% | 153.5% | 2205 |
| ALNY@2004-05-28 | ALNY | -0.072% | -152.8% | 2364 |
| TSRO@2012-06-28 |  | -0.066% | -140.3% | 1137 |
| ANR@2005-02-15 | ANR | 0.065% | 138.0% | 564 |
| WTW@2004-01-02 | WW | 0.059% | 126.0% | 2257 |
| X@2004-01-02 | X | -0.059% | -125.4% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.059% | 124.8% | 2118 |
| PTCT@2013-06-20 | PTCT | 0.058% | 122.2% | 1616 |
| BLNK@2018-02-14 | BLNK | -0.052% | -109.8% | 336 |
| ENPH@2012-03-30 | ENPH | 0.051% | 107.6% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00850 | 55.4% | 0.4704% | 99.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00134 | 295.4% | 0.3963% | 84.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2822% | -59.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00157 | 170.8% | -0.2676% | -56.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00129 | 193.5% | -0.2504% | -53.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00141 | 151.2% | -0.2134% | -45.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00146 | 145.0% | 0.2118% | 45.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 130.4% | 0.1849% | 39.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00164 | 112.4% | 0.1840% | 39.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1764% | -37.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.49 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **38,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
