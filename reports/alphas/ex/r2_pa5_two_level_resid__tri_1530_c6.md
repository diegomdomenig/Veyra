# r2_pa5_two_level_resid__tri_1530_c6

__tri_1530 with clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.95 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.28 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 2.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 10.7% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 1.15% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.81 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 1.21 | 0.78 |
| residual Sharpe after momentum and reversal | 0.95 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 0.83 |
| rank IC x 100 | 0.30 | 0.28 |
| IC t-stat | 2.78 | 2.40 |
| P&L t-stat, gross, unsmoothed | 3.00 | 2.23 |
| Sharpe, gross, best-net half-life | 1.25 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.38 |
| best-net half-life | 5 | 60 |
| style R² | 0.41 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.25 | **0.95** | 0.02 | 0.33 | 0.35 |
| unsmoothed (h0) | 1.21 | 0.88 | 0.05 | 0.53 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.29 | 0.04 | -0.12 | 0.08 | 0.23 | 0.06 | -0.57 | 0.10 | -0.14 | -0.01 | 0.14 | 0.06 | 0.07 | 0.08 | 0.41 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 1.21 | -0.62% | 3.69% | 29.3% |
| 2 | 0.39 | 1.24 | 0.94% | 1.78% | 14.2% |
| 5 | 0.49 | 1.25 | 1.04% | 1.35% | 10.7% |
| 10 | 0.43 | 1.16 | 0.84% | 1.16% | 9.2% |
| 20 | 0.35 | 1.03 | 0.64% | 1.02% | 8.1% |
| 40 | 0.30 | 0.90 | 0.52% | 0.81% | 6.4% |
| 60 | 0.38 | 0.93 | 0.67% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.20 | 0.18 | 0.20 | 0.19 | 0.18 | 0.16 | 0.15 | 0.14 | 0.11 | 0.10 | 0.12 | 0.10 | 0.08 | 0.06 | 0.06 | 0.09 | 0.06 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.17 | -0.17 | 1.55 | -1.70 | 1.17 | -0.17 |
| 2013 | 0.18 | 0.39 | -1.06 | 0.86 | -2.75 | 0.39 | -1.06 |
| 2014 | 0.68 | 1.09 | -0.15 | 1.43 | -1.38 | 1.09 | -0.15 |
| 2015 | 0.24 | 0.10 | -1.04 | 1.03 | -1.80 | 0.10 | -1.04 |
| 2016 | 0.24 | 1.98 | 0.96 | 1.65 | -0.75 | 1.98 | 0.96 |
| 2017 | 0.37 | 1.68 | 0.29 | 2.00 | -1.51 | 1.68 | 0.29 |
| 2018 | 0.23 | 1.33 | 0.04 | 1.69 | -1.19 | 1.33 | 0.04 |
| 2019 | -0.37 | -0.16 | -1.33 | -0.84 | -3.63 | -0.16 | -1.33 |
| 2020 | 0.67 | 1.99 | 1.67 | 2.00 | 1.42 | 1.99 | 1.67 |
| 2021 | 0.45 | 3.34 | 2.44 | 2.64 | 0.88 | 3.34 | 2.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.25

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.63% against 2.63%).
- Against the market: long side 1.48% a year (Sharpe 1.15), short side 1.15% (Sharpe 0.89; positive = its names lagged the market); long share 56%. Raw: long 9.35%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.78% | 0.90 | 0.29 |
| mid | 42% | 1.11% | 1.12 | 0.34 |
| high | 28% | 0.74% | 0.73 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.045% | 1.7% | 2227 |
| GLNG@2004-01-02 | GLNG | 0.044% | 1.7% | 1785 |
| VRX@2004-01-02 | BHC | -0.036% | -1.4% | 1946 |
| SEDG@2015-03-26 | SEDG | 0.036% | 1.4% | 1279 |
| INSM@2004-01-02 | INSM | 0.036% | 1.4% | 990 |
| HP@2004-01-02 | HP | 0.034% | 1.3% | 2459 |
| ETSY@2015-04-16 | ETSY | 0.030% | 1.1% | 935 |
| X@2004-01-02 | X | -0.029% | -1.1% | 2517 |
| VIA.B@2004-01-02 | VIAC | -0.029% | -1.1% | 2448 |
| JWN@2004-01-02 | JWN | -0.028% | -1.1% | 2251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00150 | 170.8% | 0.2557% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2155% | -0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00236 | 74.6% | 0.1761% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00126 | 119.6% | 0.1506% | 0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00148 | 89.7% | -0.1324% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1239% | -0.5% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00203 | 58.5% | 0.1188% | 0.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00233 | 50.9% | -0.1184% | -0.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00238 | -49.7% | 0.1181% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00121 | 95.1% | -0.1153% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.33% against 3.33%).
- Against the market: long side 2.01% a year (Sharpe 1.26), short side 1.31% (Sharpe 0.84; positive = its names lagged the market); long share 60%. Raw: long 9.90%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.03% | 1.06 | 0.29 |
| mid | 38% | 1.25% | 0.97 | 0.34 |
| high | 31% | 1.05% | 0.92 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.047% | 1.4% | 1695 |
| SEDG@2015-03-26 | SEDG | 0.043% | 1.3% | 1269 |
| TGI@2004-01-02 | TGI | 0.037% | 1.1% | 2173 |
| GDOT@2010-07-22 | GDOT | 0.035% | 1.0% | 1639 |
| BYD@2004-01-02 | BYD | 0.033% | 1.0% | 2400 |
| NVAX@2004-01-02 | NVAX | 0.033% | 1.0% | 463 |
| INSM@2004-01-02 | INSM | 0.032% | 1.0% | 929 |
| VRX@2004-01-02 | BHC | -0.030% | -0.9% | 1886 |
| VIA.B@2004-01-02 | VIAC | -0.029% | -0.9% | 2428 |
| TK@2004-01-02 | TK | -0.028% | -0.9% | 1297 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00130 | 170.8% | 0.2228% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00184 | 95.1% | -0.1752% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1716% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00132 | 119.6% | 0.1574% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00087 | 168.1% | -0.1468% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00154 | 89.7% | -0.1384% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00178 | 74.6% | 0.1326% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1232% | -0.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00228 | -49.7% | 0.1131% | 0.3% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00215 | 50.9% | -0.1096% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.23 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **13,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
