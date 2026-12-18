# r2_pm42_signed_volume_co__b6

Main on 6 blocks (2-7), weights 7-j+1.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 13% / 25% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.03 |
| residual Sharpe after momentum and reversal | -0.07 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.23 |
| rank IC x 100 | 0.48 | 0.52 |
| IC t-stat | 3.32 | 2.72 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.08 |
| Sharpe, gross, best-net half-life | 0.33 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.07** | 0.85 | -0.01 | 0.92 |
| unsmoothed (h0) | 0.18 | -0.19 | 0.59 | -0.05 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | 0.14 | 0.02 | -0.02 | -0.03 | 0.89 | -0.01 | 0.35 | 0.22 | -0.35 | -0.36 | -0.26 | -0.27 | 0.28 | 0.87 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | 0.18 | -5.53% | 5.84% | 46.3% |
| 2 | -0.56 | 0.15 | -1.93% | 2.20% | 17.5% |
| 5 | -0.26 | 0.15 | -0.92% | 1.21% | 9.6% |
| 10 | -0.10 | 0.18 | -0.35% | 0.78% | 6.2% |
| 20 | 0.02 | 0.24 | 0.09% | 0.55% | 4.3% |
| 40 | 0.12 | 0.29 | 0.46% | 0.43% | 3.4% |
| 60 | 0.17 | 0.33 | 0.70% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.43 | 0.46 | 0.45 | 0.41 | 0.42 | 0.43 | 0.44 | 0.48 | 0.46 | 0.49 | 0.48 | 0.48 | 0.47 | 0.48 | 0.44 | 0.52 | 0.53 | 0.50 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.20 | -0.43 | -1.42 | -4.25 | -0.20 | -0.43 |
| 2013 | 0.27 | 0.26 | -0.02 | -0.02 | -3.47 | 0.26 | -0.02 |
| 2014 | 0.41 | -0.59 | -0.85 | 0.34 | -2.44 | -0.59 | -0.85 |
| 2015 | 1.25 | 1.34 | 1.20 | 1.09 | -0.65 | 1.34 | 1.20 |
| 2016 | 0.11 | -1.36 | -1.55 | -0.71 | -3.36 | -1.36 | -1.55 |
| 2017 | 0.67 | 0.76 | 0.57 | 1.11 | -1.21 | 0.76 | 0.57 |
| 2018 | 0.81 | 1.31 | 1.13 | 1.12 | -1.17 | 1.31 | 1.13 |
| 2019 | 0.12 | -0.48 | -0.65 | -0.63 | -2.86 | -0.48 | -0.65 |
| 2020 | 0.51 | 0.21 | 0.10 | -0.29 | -1.41 | 0.21 | 0.10 |
| 2021 | 0.84 | 1.67 | 1.51 | 1.19 | -0.75 | 1.67 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -101% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.35% against 1.34%).
- Against the market: long side 1.31% a year (Sharpe 0.61), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 9.17%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.09% | -0.07 | 0.32 |
| mid | 60% | 0.81% | 0.47 | 0.34 |
| high | 46% | 0.62% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.075% | -5.6% | 1829 |
| GME@2004-01-02 | GME | 0.070% | 5.2% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.068% | 5.1% | 985 |
| ENPH@2012-03-30 | ENPH | 0.057% | 4.2% | 867 |
| NVDA@2004-01-02 | NVDA | 0.048% | 3.6% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.036% | 2.7% | 1993 |
| LSCC@2004-01-02 | LSCC | 0.034% | 2.5% | 1933 |
| TROX@2012-06-18 | TROX | 0.033% | 2.5% | 1536 |
| LL@2007-11-09 | LL | 0.033% | 2.4% | 2075 |
| TUP@2004-01-02 | TUP | 0.032% | 2.4% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00245 | 295.4% | -0.7245% | -5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1975% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00150 | 130.0% | -0.1954% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00133 | 145.0% | 0.1928% | 1.4% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00284 | 65.4% | -0.1858% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1846% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00144 | 124.5% | 0.1788% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1692% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00097 | 172.2% | 0.1663% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00133 | 103.9% | 0.1381% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -228% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.50% against 0.56%).
- Against the market: long side 0.75% a year (Sharpe 0.48), short side -0.17% (Sharpe -0.10; positive = its names lagged the market); long share 130%. Raw: long 8.61%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.25% | -0.24 | 0.32 |
| mid | 81% | 0.46% | 0.35 | 0.33 |
| high | 62% | 0.35% | 0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.061% | 10.8% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.055% | -9.7% | 1829 |
| CLVS@2011-11-16 | CLVS | 0.045% | 8.1% | 1791 |
| LL@2007-11-09 | LL | 0.036% | 6.5% | 2075 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 6.2% | 2331 |
| NVAX@2004-01-02 | NVAX | 0.034% | 6.0% | 985 |
| ADPT@2014-06-25 | ADPT | 0.033% | 5.8% | 320 |
| SAM@2004-01-02 | SAM | 0.032% | 5.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.032% | 5.6% | 867 |
| GBX@2004-01-02 | GBX | 0.031% | 5.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00175 | 295.4% | -0.5172% | -9.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00184 | 95.2% | 0.1757% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00101 | 172.2% | 0.1737% | 3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00130 | 130.0% | -0.1690% | -3.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00209 | 77.5% | 0.1619% | 2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00142 | 114.4% | -0.1619% | -2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00124 | 124.5% | 0.1549% | 2.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1330% | -2.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00148 | -86.4% | 0.1281% | 2.3% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00085 | 146.0% | -0.1244% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.48 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **36,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
