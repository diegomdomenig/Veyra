# r2_nw7_large_move_no_news_reversal__ctrl_all_up_h21

Control for __up_h21: every name with z[k] >= 2.5, news or not, decayed over 21, against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.35 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.65 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 13% / -13% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.25% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.44 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.45 | 0.25 |
| residual Sharpe after momentum and reversal | 0.35 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.50 |
| rank IC x 100 | 0.15 | 0.34 |
| IC t-stat | 1.34 | 3.11 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.72 |
| Sharpe, gross, best-net half-life | 0.55 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.38 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.60 | **0.35** | -0.05 | 0.20 | 0.21 |
| unsmoothed (h0) | 0.45 | -0.07 | 0.00 | 0.39 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.32 | 0.20 | -0.13 | 0.04 | 0.34 | -0.15 | -0.33 | 0.04 | -0.42 | 0.07 | 0.14 | 0.09 | 0.07 | 0.05 | 0.38 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.45 | -1.25% | 2.00% | 15.9% |
| 2 | -0.33 | 0.50 | -0.67% | 1.43% | 11.3% |
| 5 | -0.20 | 0.56 | -0.37% | 1.15% | 9.1% |
| 10 | -0.09 | 0.60 | -0.16% | 0.95% | 7.5% |
| 20 | -0.06 | 0.55 | -0.10% | 0.78% | 6.2% |
| 40 | -0.15 | 0.36 | -0.26% | 0.65% | 5.2% |
| 60 | -0.23 | 0.24 | -0.41% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.11 | 0.05 | 0.03 | -0.01 | -0.05 | -0.03 | -0.05 | -0.07 | -0.06 | -0.10 | -0.09 | -0.10 | -0.09 | -0.09 | -0.14 | -0.17 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 1.90 | 0.98 | 1.04 | -0.69 | 1.62 | 0.87 |
| 2013 | -0.04 | -0.98 | -2.13 | -1.06 | -3.24 | -0.70 | -1.63 |
| 2014 | -0.31 | 0.00 | -0.96 | -0.83 | -2.41 | -0.22 | -0.98 |
| 2015 | -0.03 | -0.21 | -1.10 | -0.56 | -2.03 | -0.01 | -0.74 |
| 2016 | 0.19 | 0.21 | -0.65 | -0.35 | -1.68 | 0.40 | -0.33 |
| 2017 | 0.40 | -0.04 | -0.91 | -0.16 | -1.74 | -0.08 | -0.79 |
| 2018 | 0.62 | -0.19 | -1.11 | 0.83 | -0.70 | -0.43 | -1.19 |
| 2019 | 0.11 | 1.65 | 0.87 | 0.46 | -0.86 | 1.49 | 0.86 |
| 2020 | 0.81 | 1.70 | 1.32 | 1.85 | 1.35 | 1.94 | 1.54 |
| 2021 | 0.01 | 0.47 | -0.10 | 0.55 | -0.25 | 0.18 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.60

- Top 1% of name-days: -33% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.09% against 1.04%).
- Against the market: long side 0.78% a year (Sharpe 0.80), short side 0.27% (Sharpe 0.23; positive = its names lagged the market); long share 75%. Raw: long 8.64%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.11% | 0.13 | 0.34 |
| mid | 50% | 0.52% | 0.59 | 0.34 |
| high | 39% | 0.41% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -4.8% | 2285 |
| AVII@2004-01-02 | SRPT | 0.048% | 4.6% | 2328 |
| ANGI@2011-11-17 | ANGI | -0.042% | -4.0% | 2034 |
| ITCI@2014-01-31 | ITCI | 0.036% | 3.4% | 1595 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -3.4% | 1574 |
| MGNX@2013-10-10 | MGNX | -0.032% | -3.1% | 1742 |
| PTLA@2013-05-22 |  | -0.031% | -3.0% | 1446 |
| TDSC@2004-01-02 | DDD | -0.030% | -2.9% | 2434 |
| MSTR@2004-01-02 | MSTR | -0.030% | -2.9% | 2517 |
| STMP@2004-01-02 |  | 0.029% | 2.8% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00225 | 172.2% | -0.3869% | -3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00151 | 230.9% | -0.3491% | -3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00126 | 193.5% | -0.2432% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00150 | 134.8% | -0.2026% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1993% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00091 | 199.7% | 0.1818% | 1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00094 | 146.0% | -0.1376% | -1.3% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00302 | -45.4% | 0.1370% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00144 | 92.7% | -0.1339% | -1.3% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00384 | 34.8% | -0.1338% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -190% of the gross P&L (16% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.13% against 1.01%).
- Against the market: long side 0.85% a year (Sharpe 0.76), short side 0.17% (Sharpe 0.09; positive = its names lagged the market); long share 83%. Raw: long 8.71%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.29% | 0.28 | 0.34 |
| mid | 61% | 0.62% | 0.57 | 0.34 |
| high | 9% | 0.10% | 0.09 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -5.6% | 2285 |
| CCXI@2012-02-08 | CCXI | 0.051% | 5.1% | 483 |
| SGMO@2004-01-02 | SGMO | 0.046% | 4.5% | 1890 |
| MGNX@2013-10-10 | MGNX | -0.045% | -4.5% | 1742 |
| ANGI@2011-11-17 | ANGI | -0.044% | -4.4% | 2034 |
| SSYS@2004-01-02 | SSYS | -0.041% | -4.0% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.040% | -3.9% | 1574 |
| AMC@2013-12-18 | AMC | -0.040% | -3.9% | 1491 |
| CYTK@2004-04-29 | CYTK | 0.037% | 3.7% | 1155 |
| CLVS@2011-11-16 | CLVS | 0.036% | 3.6% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00264 | 230.9% | -0.6089% | -6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00247 | 193.5% | -0.4780% | -4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00209 | 172.2% | -0.3593% | -3.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00444 | 65.4% | -0.2905% | -2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2353% | -2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00267 | 85.3% | -0.2282% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00206 | 95.2% | -0.1963% | -1.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00257 | 73.9% | -0.1897% | -1.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00221 | -84.5% | 0.1868% | 1.9% | yes |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00319 | 57.0% | -0.1817% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.20 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **53,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
