# r2_pa3_voltime_resid_s__tri_hi

The centred linear kernel of the plain PCA residual over heavy-volume days only (dv above its 10-session mean): do heavy moves revert?.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.87 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.74% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.96 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.96 |
| residual Sharpe after momentum and reversal | 0.87 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.01 |
| rank IC x 100 | 0.12 | 0.11 |
| IC t-stat | 1.58 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.55 |
| Sharpe, gross, best-net half-life | 0.98 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.16 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.14 | **0.87** | 0.02 | 0.17 | 0.21 |
| unsmoothed (h0) | 1.13 | 0.82 | 0.03 | 0.22 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | 0.08 | -0.06 | 0.00 | 0.21 | 0.05 | -0.28 | 0.05 | -0.18 | 0.04 | 0.07 | 0.04 | -0.01 | 0.00 | 0.16 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 1.13 | -1.80% | 3.24% | 25.7% |
| 2 | -0.24 | 1.14 | -0.34% | 1.69% | 13.4% |
| 5 | -0.02 | 1.11 | -0.03% | 1.28% | 10.2% |
| 10 | 0.07 | 1.06 | 0.09% | 1.09% | 8.7% |
| 20 | 0.13 | 0.98 | 0.18% | 0.96% | 7.6% |
| 40 | 0.10 | 0.81 | 0.15% | 0.86% | 6.8% |
| 60 | 0.06 | 0.69 | 0.10% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.11 | 0.11 | 0.10 | 0.09 | 0.08 | 0.07 | 0.05 | 0.04 | 0.05 | 0.00 | 0.00 | -0.02 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.04 | -0.01 | 2.31 | -1.42 | 1.75 | 0.71 |
| 2013 | 0.01 | -0.75 | -2.85 | -0.48 | -4.25 | 0.01 | -1.32 |
| 2014 | 0.26 | 0.56 | -1.02 | 0.54 | -2.20 | -1.40 | -2.29 |
| 2015 | -0.03 | 0.90 | -0.71 | 1.09 | -1.86 | -0.47 | -1.36 |
| 2016 | 0.08 | 0.54 | -0.92 | 0.33 | -2.26 | 0.45 | -0.44 |
| 2017 | 0.32 | 0.44 | -1.35 | 0.37 | -2.87 | 1.54 | 0.40 |
| 2018 | 0.16 | 1.61 | -0.01 | 2.15 | -0.68 | 0.58 | -0.36 |
| 2019 | -0.41 | -1.14 | -2.87 | -1.52 | -4.58 | 1.83 | 0.86 |
| 2020 | 0.30 | 2.98 | 2.14 | 2.90 | 1.58 | 2.54 | 1.99 |
| 2021 | 0.20 | 2.13 | 1.06 | 1.67 | -0.15 | 1.97 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.14

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.59% against 1.60%).
- Against the market: long side 0.81% a year (Sharpe 1.08), short side 0.79% (Sharpe 1.02; positive = its names lagged the market); long share 51%. Raw: long 8.66%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.48% | 0.66 | 0.33 |
| mid | 25% | 0.39% | 0.52 | 0.33 |
| high | 45% | 0.73% | 1.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 2.6% | 2054 |
| NVAX@2004-01-02 | NVAX | 0.038% | 2.4% | 985 |
| ASGN@2004-01-02 | ASGN | -0.028% | -1.7% | 2412 |
| HA@2004-01-02 | HA | -0.028% | -1.7% | 2370 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.7% | 1616 |
| GEB@2004-01-02 | INO | 0.027% | 1.7% | 1305 |
| ADS@2004-01-02 | ADS | -0.027% | -1.7% | 2517 |
| AG@2010-12-15 | AG | -0.027% | -1.7% | 2245 |
| OCN@2004-01-02 | OCN | 0.026% | 1.6% | 1125 |
| ICPT@2004-01-02 | ICPT | -0.026% | -1.6% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00099 | 281.1% | -0.2782% | -1.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00078 | 229.0% | -0.1780% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1491% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00065 | 193.5% | -0.1262% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1196% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00101 | 112.4% | -0.1131% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1127% | 0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00058 | 188.8% | 0.1092% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00072 | 151.2% | 0.1085% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00092 | 112.2% | -0.1034% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.70% against 1.69%).
- Against the market: long side 0.86% a year (Sharpe 1.10), short side 0.84% (Sharpe 1.01; positive = its names lagged the market); long share 51%. Raw: long 8.71%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.63% | 0.86 | 0.33 |
| mid | 14% | 0.24% | 0.30 | 0.33 |
| high | 49% | 0.82% | 1.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.041% | 2.4% | 985 |
| INSM@2004-01-02 | INSM | 0.040% | 2.4% | 2050 |
| CSTM@2013-05-23 | CSTM | 0.030% | 1.8% | 1702 |
| TLRY@2018-07-19 | TLRY | 0.028% | 1.7% | 588 |
| HA@2004-01-02 | HA | -0.027% | -1.6% | 2370 |
| ADS@2004-01-02 | ADS | -0.027% | -1.6% | 2517 |
| VECO@2004-01-02 | VECO | 0.027% | 1.6% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.027% | -1.6% | 1471 |
| ASF@2004-01-02 | NSP | -0.026% | -1.6% | 2517 |
| TK@2004-01-02 | TK | -0.026% | -1.5% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00097 | 281.1% | -0.2736% | -1.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00069 | 229.0% | -0.1591% | -0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00079 | 188.8% | 0.1484% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1406% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1276% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00079 | 151.2% | 0.1194% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1128% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00074 | 145.0% | 0.1075% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1023% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00052 | 193.5% | -0.1012% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.07 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
