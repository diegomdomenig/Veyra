# r2_pa5_two_level_resid__tri_l0_c6

__tri_l0 (60-session kernel of the specific leg) with clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.33 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 1.05% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 0.84 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 1.26 | 0.75 |
| residual Sharpe after momentum and reversal | 1.02 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 0.86 |
| rank IC x 100 | 0.20 | 0.17 |
| IC t-stat | 2.05 | 1.61 |
| P&L t-stat, gross, unsmoothed | 3.01 | 2.13 |
| Sharpe, gross, best-net half-life | 1.27 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.40 |
| best-net half-life | 5 | 60 |
| style R² | 0.35 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.30 | **1.02** | 0.03 | 0.34 | 0.38 |
| unsmoothed (h0) | 1.26 | 0.96 | 0.05 | 0.45 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.29 | 0.04 | -0.12 | 0.08 | 0.23 | 0.05 | -0.51 | 0.10 | -0.14 | -0.01 | 0.14 | 0.05 | 0.07 | 0.06 | 0.35 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 1.26 | -0.85% | 3.61% | 28.7% |
| 2 | 0.33 | 1.30 | 0.69% | 1.76% | 13.9% |
| 5 | 0.43 | 1.27 | 0.81% | 1.33% | 10.6% |
| 10 | 0.41 | 1.19 | 0.73% | 1.14% | 9.0% |
| 20 | 0.36 | 1.08 | 0.63% | 1.01% | 8.0% |
| 40 | 0.31 | 0.94 | 0.52% | 0.81% | 6.5% |
| 60 | 0.37 | 0.94 | 0.65% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.21 | 0.19 | 0.19 | 0.17 | 0.16 | 0.15 | 0.13 | 0.11 | 0.13 | 0.09 | 0.08 | 0.05 | 0.07 | 0.08 | 0.06 | 0.02 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.41 | -0.32 | 1.34 | -1.96 | 1.34 | -0.04 |
| 2013 | 0.09 | 0.47 | -1.40 | 0.89 | -2.71 | 0.49 | -1.00 |
| 2014 | 0.57 | 1.29 | -0.28 | 1.25 | -1.67 | 0.55 | -0.72 |
| 2015 | 0.16 | 0.70 | -0.79 | 1.28 | -1.54 | -0.02 | -1.19 |
| 2016 | 0.21 | 2.04 | 0.73 | 1.63 | -0.91 | 1.99 | 0.96 |
| 2017 | 0.32 | 1.56 | -0.22 | 1.72 | -1.60 | 1.73 | 0.29 |
| 2018 | 0.25 | 1.69 | 0.04 | 2.09 | -0.89 | 1.36 | 0.05 |
| 2019 | -0.53 | -0.03 | -1.47 | -0.77 | -3.48 | 0.30 | -0.87 |
| 2020 | 0.35 | 1.87 | 1.45 | 1.94 | 1.26 | 1.93 | 1.55 |
| 2021 | 0.40 | 3.24 | 2.09 | 3.06 | 1.05 | 3.39 | 2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.30

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.68% against 2.69%).
- Against the market: long side 1.57% a year (Sharpe 1.26), short side 1.12% (Sharpe 0.88; positive = its names lagged the market); long share 58%. Raw: long 9.45%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.75% | 0.89 | 0.30 |
| mid | 41% | 1.10% | 1.10 | 0.33 |
| high | 32% | 0.85% | 0.87 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.044% | 1.6% | 2257 |
| GLNG@2004-01-02 | GLNG | 0.041% | 1.5% | 1875 |
| VRX@2004-01-02 | BHC | -0.038% | -1.4% | 1983 |
| INSM@2004-01-02 | INSM | 0.035% | 1.3% | 1025 |
| SEDG@2015-03-26 | SEDG | 0.033% | 1.2% | 1284 |
| HP@2004-01-02 | HP | 0.031% | 1.2% | 2465 |
| TK@2004-01-02 | TK | -0.031% | -1.1% | 1398 |
| KMRT@2004-01-02 | SHLD | -0.031% | -1.1% | 1049 |
| OMER@2009-10-08 | OMER | -0.030% | -1.1% | 698 |
| GBX@2004-01-02 | GBX | 0.029% | 1.1% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2069% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1817% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00127 | 119.6% | 0.1517% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1477% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00193 | 74.6% | 0.1441% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00150 | 95.1% | -0.1428% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00127 | 108.0% | -0.1376% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00120 | 112.4% | -0.1353% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1336% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1313% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.26

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.98% against 3.01%).
- Against the market: long side 1.86% a year (Sharpe 1.33), short side 1.14% (Sharpe 0.81; positive = its names lagged the market); long share 62%. Raw: long 9.74%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.80% | 0.91 | 0.30 |
| mid | 39% | 1.16% | 1.02 | 0.33 |
| high | 35% | 1.05% | 1.00 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.042% | 1.4% | 1839 |
| TGI@2004-01-02 | TGI | 0.039% | 1.3% | 2237 |
| INSM@2004-01-02 | INSM | 0.037% | 1.2% | 1001 |
| SEDG@2015-03-26 | SEDG | 0.032% | 1.1% | 1280 |
| GBX@2004-01-02 | GBX | 0.031% | 1.0% | 2371 |
| VRX@2004-01-02 | BHC | -0.031% | -1.0% | 1959 |
| NVAX@2004-01-02 | NVAX | 0.030% | 1.0% | 473 |
| TK@2004-01-02 | TK | -0.029% | -1.0% | 1378 |
| OMER@2009-10-08 | OMER | -0.028% | -0.9% | 658 |
| HA@2004-01-02 | HA | -0.028% | -0.9% | 2239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00130 | 170.8% | 0.2226% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00090 | 193.5% | 0.1734% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1709% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 130.4% | 0.1685% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00171 | 95.1% | -0.1627% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00130 | 119.6% | 0.1552% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1303% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1218% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00163 | 74.6% | 0.1216% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1203% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.19 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **12,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
