# r2_pa3_voltime_resid_s__tri_hi

The centred linear kernel of the plain PCA residual over heavy-volume days only (dv above its 10-session mean): do heavy moves revert?.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.20 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.77% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.04 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 1.04 |
| residual Sharpe after momentum and reversal | 0.89 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.09 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 1.50 | 1.45 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.58 |
| Sharpe, gross, best-net half-life | 1.00 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.18 |
| best-net half-life | 20 | 40 |
| style R² | 0.17 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.17 | **0.89** | 0.02 | 0.17 | 0.21 |
| unsmoothed (h0) | 1.14 | 0.81 | 0.03 | 0.23 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | 0.07 | -0.06 | -0.00 | 0.23 | 0.05 | -0.28 | 0.07 | -0.19 | 0.04 | 0.09 | 0.04 | 0.04 | 0.01 | 0.17 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 1.14 | -1.76% | 3.22% | 25.6% |
| 2 | -0.20 | 1.17 | -0.28% | 1.68% | 13.3% |
| 5 | 0.01 | 1.14 | 0.01% | 1.28% | 10.2% |
| 10 | 0.09 | 1.08 | 0.12% | 1.09% | 8.7% |
| 20 | 0.15 | 1.00 | 0.22% | 0.96% | 7.6% |
| 40 | 0.14 | 0.85 | 0.22% | 0.86% | 6.8% |
| 60 | 0.11 | 0.74 | 0.18% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.11 | 0.10 | 0.09 | 0.09 | 0.07 | 0.06 | 0.04 | 0.02 | 0.04 | 0.01 | 0.01 | -0.02 | -0.02 | -0.02 | -0.01 | -0.02 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.99 | -0.09 | 2.09 | -1.74 | 1.93 | 0.87 |
| 2013 | -0.02 | -0.76 | -2.88 | -0.40 | -4.15 | -0.39 | -1.72 |
| 2014 | 0.26 | 0.57 | -1.04 | 0.52 | -2.26 | -1.09 | -2.00 |
| 2015 | -0.02 | 0.89 | -0.70 | 1.14 | -1.80 | -0.81 | -1.69 |
| 2016 | 0.10 | 0.60 | -0.89 | 0.43 | -2.26 | 0.49 | -0.39 |
| 2017 | 0.31 | 0.47 | -1.33 | 0.40 | -2.83 | 1.54 | 0.40 |
| 2018 | 0.16 | 1.62 | 0.01 | 2.24 | -0.61 | 0.59 | -0.33 |
| 2019 | -0.40 | -0.93 | -2.65 | -1.32 | -4.37 | 1.87 | 0.90 |
| 2020 | 0.30 | 2.97 | 2.17 | 2.86 | 1.62 | 2.51 | 1.97 |
| 2021 | 0.20 | 2.14 | 1.04 | 1.55 | -0.33 | 2.20 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.17

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.65% against 1.65%).
- Against the market: long side 0.85% a year (Sharpe 1.13), short side 0.80% (Sharpe 1.01; positive = its names lagged the market); long share 51%. Raw: long 8.73%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.49% | 0.66 | 0.33 |
| mid | 22% | 0.36% | 0.48 | 0.33 |
| high | 49% | 0.81% | 1.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 2.5% | 2054 |
| NVAX@2004-01-02 | NVAX | 0.038% | 2.3% | 985 |
| HA@2004-01-02 | HA | -0.029% | -1.7% | 2370 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.7% | 2013 |
| OCN@2004-01-02 | OCN | 0.028% | 1.7% | 1125 |
| ASGN@2004-01-02 | ASGN | -0.028% | -1.7% | 2412 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.6% | 1616 |
| ADS@2004-01-02 | ADS | -0.027% | -1.6% | 2517 |
| GEB@2004-01-02 | INO | 0.026% | 1.6% | 1305 |
| ASF@2004-01-02 | NSP | -0.026% | -1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2754% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00095 | 172.2% | -0.1644% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1430% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1285% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1230% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1189% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1166% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00077 | 151.2% | 0.1162% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1100% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00107 | 98.0% | 0.1053% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.14

- Top 1% of name-days: 67% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.74% against 1.72%).
- Against the market: long side 0.92% a year (Sharpe 1.17), short side 0.80% (Sharpe 0.95; positive = its names lagged the market); long share 54%. Raw: long 8.80%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.56% | 0.75 | 0.33 |
| mid | 15% | 0.26% | 0.34 | 0.33 |
| high | 52% | 0.90% | 1.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.041% | 2.4% | 985 |
| INSM@2004-01-02 | INSM | 0.040% | 2.3% | 2050 |
| HA@2004-01-02 | HA | -0.030% | -1.7% | 2370 |
| GBX@2004-01-02 | GBX | 0.028% | 1.6% | 2517 |
| ASF@2004-01-02 | NSP | -0.027% | -1.6% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.026% | -1.5% | 2034 |
| OCN@2004-01-02 | OCN | 0.026% | 1.5% | 1125 |
| TGI@2004-01-02 | TGI | 0.026% | 1.5% | 2517 |
| ADS@2004-01-02 | ADS | -0.026% | -1.5% | 2517 |
| MWK@2019-06-12 | ATER | -0.025% | -1.5% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2663% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1579% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1340% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1305% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00079 | 151.2% | 0.1198% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1133% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00075 | 145.0% | 0.1088% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00093 | 112.4% | -0.1046% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00069 | 140.1% | 0.0962% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00032 | 295.4% | -0.0954% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.08 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **11,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
