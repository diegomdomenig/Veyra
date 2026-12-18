# r2_pa5_two_level_resid__1530_c6

PA5 (lambda 0.5) with the partial day t and clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.53** |
| Sharpe, gross, unsmoothed | 1.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.44 / 1.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.66 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.00 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 12.8% |
| cost-model cost a year | 3.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.96% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.53 | 1.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.53 | 1.29 |
| residual Sharpe after momentum and reversal | 1.44 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.34 |
| rank IC x 100 | 0.26 | 0.24 |
| IC t-stat | 2.44 | 2.21 |
| P&L t-stat, gross, unsmoothed | 3.66 | 3.27 |
| Sharpe, gross, best-net half-life | 1.03 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.53 | **1.44** | -0.01 | 0.45 | 0.56 |
| unsmoothed (h0) | 1.53 | 1.44 | -0.01 | 0.45 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | -0.02 | -0.09 | 0.06 | 0.24 | -0.45 | -0.50 | -0.12 | -0.26 | 0.18 | 0.31 | 0.19 | 0.23 | -0.06 | 0.57 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | 1.53 | -4.47% | 7.64% | 60.6% |
| 2 | -0.52 | 1.47 | -1.18% | 4.25% | 33.7% |
| 5 | -0.05 | 1.46 | -0.11% | 3.09% | 24.5% |
| 10 | 0.15 | 1.36 | 0.32% | 2.37% | 18.8% |
| 20 | 0.17 | 1.03 | 0.37% | 1.61% | 12.8% |
| 40 | -0.02 | 0.64 | -0.05% | 1.24% | 9.8% |
| 60 | 0.02 | 0.56 | 0.05% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | -0.04 | -0.03 | 0.01 | -0.01 | -0.04 | -0.04 | -0.01 | 0.02 | 0.03 | 0.03 | 0.05 | 0.06 | 0.03 | 0.03 | -0.00 | 0.01 | -0.09 | -0.19 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 3.35 | -3.29 | 3.35 | -3.29 | 2.91 | 1.83 |
| 2013 | 0.36 | 2.14 | -5.49 | 2.14 | -5.49 | 0.34 | -0.90 |
| 2014 | 0.31 | 1.48 | -4.21 | 1.48 | -4.21 | 0.61 | -0.66 |
| 2015 | 0.39 | 2.01 | -3.74 | 2.01 | -3.74 | -0.61 | -1.62 |
| 2016 | -0.21 | 0.60 | -4.86 | 0.60 | -4.86 | 2.22 | 1.13 |
| 2017 | 0.64 | 2.93 | -4.32 | 2.93 | -4.32 | 1.00 | -0.30 |
| 2018 | 0.08 | 1.47 | -4.19 | 1.47 | -4.19 | -0.74 | -1.86 |
| 2019 | -0.19 | 0.01 | -5.83 | 0.01 | -5.83 | 0.94 | -0.10 |
| 2020 | 0.67 | 2.57 | 1.11 | 2.57 | 1.11 | 2.04 | 1.62 |
| 2021 | -0.06 | 1.21 | -2.34 | 1.21 | -2.34 | 0.95 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.53

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 3.37% against 3.42%).
- Against the market: long side 1.88% a year (Sharpe 1.37), short side 1.54% (Sharpe 1.26; positive = its names lagged the market); long share 55%. Raw: long 9.77%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.54% | 1.59 | 0.30 |
| mid | 29% | 1.01% | 0.95 | 0.33 |
| high | 25% | 0.87% | 0.94 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.042% | 1.2% | 2067 |
| CWEI@2004-01-02 |  | -0.038% | -1.1% | 1108 |
| GCO@2004-01-02 | GCO | 0.035% | 1.0% | 2120 |
| LRN@2007-12-13 | LRN | -0.032% | -0.9% | 2189 |
| KOP@2006-02-01 | KOP | 0.032% | 0.9% | 1923 |
| SGMO@2004-01-02 | SGMO | 0.030% | 0.9% | 1569 |
| CCL@2004-01-02 | CCL | 0.029% | 0.8% | 2442 |
| BCEI@2011-12-15 |  | -0.029% | -0.8% | 1011 |
| GIII@2004-01-02 | GIII | 0.028% | 0.8% | 2075 |
| ARVN@2018-09-27 | ARVN | -0.028% | -0.8% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1864% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00163 | 95.1% | -0.1545% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1413% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00115 | 121.7% | 0.1403% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1330% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00131 | 99.8% | 0.1309% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1184% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00130 | 89.7% | -0.1170% | -0.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00129 | -84.5% | 0.1089% | 0.3% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1061% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.15 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **13,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
