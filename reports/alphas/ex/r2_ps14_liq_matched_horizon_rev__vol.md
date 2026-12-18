# r2_ps14_liq_matched_horizon_rev__vol

PS14 main with slow from volatility only: U(-R(sigma)).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.36 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 15.6% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.09% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.60 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.68 | 0.49 |
| residual Sharpe after momentum and reversal | 0.36 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.63 |
| rank IC x 100 | 0.00 | 0.07 |
| IC t-stat | 0.01 | 0.37 |
| P&L t-stat, gross, unsmoothed | 1.70 | 1.38 |
| Sharpe, gross, best-net half-life | 0.76 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.59 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.82 | **0.36** | -0.08 | 0.83 | 0.82 |
| unsmoothed (h0) | 0.68 | 0.05 | -0.04 | 0.81 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.02 | -0.12 | 0.07 | 0.25 | -0.31 | -0.59 | -0.08 | -0.29 | 0.18 | 0.28 | 0.20 | 0.20 | -0.04 | 0.59 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | 0.68 | -6.33% | 8.45% | 67.1% |
| 2 | -0.42 | 0.82 | -1.44% | 4.02% | 31.9% |
| 5 | -0.04 | 0.81 | -0.14% | 2.66% | 21.1% |
| 10 | 0.12 | 0.76 | 0.41% | 1.96% | 15.6% |
| 20 | 0.08 | 0.55 | 0.31% | 1.46% | 11.6% |
| 40 | -0.06 | 0.28 | -0.24% | 1.11% | 8.8% |
| 60 | -0.16 | 0.13 | -0.65% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.09 | 0.04 | -0.13 | -0.03 | 0.00 | 0.01 | -0.03 | -0.09 | 0.04 | 0.16 | 0.13 | -0.06 | -0.15 | -0.05 | -0.02 | -0.02 | 0.01 | 0.03 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.69 | -0.90 | 2.24 | -3.23 | 1.89 | 0.84 |
| 2013 | -0.05 | 1.31 | -1.69 | 1.05 | -5.01 | 0.45 | -0.85 |
| 2014 | -0.26 | 0.04 | -1.80 | -0.95 | -4.86 | -0.36 | -1.20 |
| 2015 | -0.13 | -0.34 | -2.07 | -0.27 | -3.98 | -0.97 | -1.73 |
| 2016 | -0.24 | 0.22 | -1.68 | 0.02 | -3.81 | 1.36 | 0.43 |
| 2017 | 0.24 | 1.00 | -1.25 | 0.92 | -3.85 | 0.78 | -0.28 |
| 2018 | 0.24 | 1.21 | -0.98 | 1.68 | -2.71 | 0.25 | -0.71 |
| 2019 | -0.45 | 0.56 | -1.34 | -0.52 | -4.41 | 2.27 | 1.34 |
| 2020 | 0.93 | 1.89 | 1.35 | 2.27 | 1.19 | 1.20 | 0.91 |
| 2021 | -0.44 | 0.68 | -0.38 | -0.39 | -2.50 | 1.28 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.82

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.90% against 2.82%).
- Against the market: long side 1.57% a year (Sharpe 0.87), short side 1.25% (Sharpe 0.70; positive = its names lagged the market); long share 56%. Raw: long 9.45%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.54% | 0.47 | 0.33 |
| mid | 43% | 1.21% | 0.91 | 0.33 |
| high | 38% | 1.08% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -1.3% | 2285 |
| AMC@2013-12-18 | AMC | -0.031% | -1.1% | 1491 |
| INSM@2004-01-02 | INSM | 0.029% | 1.0% | 2055 |
| AVII@2004-01-02 | SRPT | -0.026% | -0.9% | 2328 |
| PCG@2004-01-02 | PCG | 0.026% | 0.9% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.9% | 2517 |
| WDR@2004-01-02 |  | 0.023% | 0.8% | 2354 |
| WOR@2004-01-02 | WOR | -0.023% | -0.8% | 2517 |
| CVI@2007-10-23 | CVI | -0.023% | -0.8% | 2517 |
| NBL@2004-01-02 |  | 0.022% | 0.8% | 2210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2092% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00090 | 199.7% | -0.1800% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1600% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00119 | 134.8% | -0.1599% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1303% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1300% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00135 | 95.2% | -0.1281% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1152% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1074% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00090 | 112.4% | -0.1008% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.43% against 2.36%).
- Against the market: long side 1.11% a year (Sharpe 0.60), short side 1.26% (Sharpe 0.74; positive = its names lagged the market); long share 47%. Raw: long 8.99%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.67% | 0.56 | 0.34 |
| mid | 39% | 0.92% | 0.64 | 0.34 |
| high | 33% | 0.78% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -3.4% | 2285 |
| AVII@2004-01-02 | SRPT | -0.040% | -1.7% | 2327 |
| AMC@2013-12-18 | AMC | -0.031% | -1.3% | 1491 |
| CHRS@2014-11-06 | CHRS | 0.030% | 1.3% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.029% | 1.2% | 1951 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.2% | 1702 |
| SPPI@2004-01-02 | SPPI | 0.027% | 1.1% | 1592 |
| CAKE@2004-01-02 | CAKE | 0.026% | 1.1% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.026% | -1.1% | 2180 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.1% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2063% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1692% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1603% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1553% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1552% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00074 | 199.7% | -0.1484% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1212% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00114 | 103.9% | -0.1186% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1168% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1140% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.03 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **5,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
