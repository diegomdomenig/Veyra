# r2_pr2_lowrisk_short_leg_kink__xsty

Main score, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 2.00 |
| IC t-stat (Newey-West, 10 lags) | 5.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 5.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.11 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.11 |
| residual Sharpe after momentum and reversal | 0.74 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.21 |
| rank IC x 100 | 0.43 | 0.77 |
| IC t-stat | 5.90 | 5.60 |
| P&L t-stat, gross, unsmoothed | 2.75 | 0.33 |
| Sharpe, gross, best-net half-life | 0.69 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.11 |
| best-net half-life | 20 | 60 |
| style R² | 0.26 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.74** | -0.03 | 0.18 | 0.20 |
| unsmoothed (h0) | 0.94 | 0.64 | -0.01 | 0.24 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.07 | -0.23 | 0.02 | -0.01 | -0.11 | -0.26 | -0.20 | 0.02 | -0.15 | 0.14 | 0.15 | 0.25 | 0.16 | -0.10 | 0.26 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.94 | -1.33% | 2.49% | 19.7% |
| 2 | -0.17 | 0.96 | -0.25% | 1.39% | 11.0% |
| 5 | 0.02 | 0.92 | 0.02% | 1.02% | 8.1% |
| 10 | 0.09 | 0.83 | 0.12% | 0.79% | 6.3% |
| 20 | 0.09 | 0.69 | 0.13% | 0.61% | 4.8% |
| 40 | 0.05 | 0.53 | 0.07% | 0.47% | 3.7% |
| 60 | 0.03 | 0.47 | 0.04% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.41 | 0.40 | 0.40 | 0.39 | 0.36 | 0.36 | 0.35 | 0.34 | 0.31 | 0.28 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.25 | 0.24 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 2.92 | 1.39 | 2.96 | 0.32 | 2.94 | 2.20 |
| 2013 | 0.17 | -0.54 | -2.16 | -0.68 | -3.53 | 0.33 | -0.42 |
| 2014 | 0.38 | 1.32 | -0.37 | 1.05 | -1.75 | 1.32 | 0.54 |
| 2015 | 0.31 | 0.59 | -0.88 | 0.76 | -1.59 | 0.52 | -0.20 |
| 2016 | 0.28 | 0.42 | -0.83 | -0.06 | -2.15 | -0.09 | -0.73 |
| 2017 | 0.56 | 0.32 | -1.11 | 0.08 | -2.30 | 0.87 | 0.15 |
| 2018 | 0.14 | 0.09 | -1.23 | 0.47 | -1.79 | -0.05 | -0.67 |
| 2019 | 0.59 | 1.58 | 0.27 | 1.82 | -0.49 | 0.49 | -0.14 |
| 2020 | 0.55 | 1.38 | 0.75 | 1.60 | 0.65 | 0.14 | -0.24 |
| 2021 | 0.55 | 1.58 | 0.53 | 1.22 | -0.45 | 1.53 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.43% against 1.39%).
- Against the market: long side 0.68% a year (Sharpe 0.80), short side 0.69% (Sharpe 0.68; positive = its names lagged the market); long share 50%. Raw: long 8.55%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.65% | 0.86 | 0.33 |
| mid | 46% | 0.64% | 0.77 | 0.33 |
| high | 7% | 0.10% | 0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOW@2012-06-29 | NOW | 0.030% | 2.1% | 2096 |
| CYBX@2004-01-02 | LIVN | 0.029% | 2.1% | 2517 |
| CUTR@2004-03-31 | CUTR | -0.028% | -2.0% | 1007 |
| GTLS@2006-07-26 | GTLS | 0.026% | 1.9% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.026% | 1.9% | 2032 |
| RNG@2013-09-27 | RNG | 0.026% | 1.9% | 1570 |
| EXAS@2004-01-02 | EXAS | -0.026% | -1.8% | 2517 |
| CROX@2006-02-08 | CROX | -0.025% | -1.8% | 2517 |
| MU@2004-01-02 | MU | -0.025% | -1.8% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.025% | 1.8% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00166 | 112.2% | 0.1862% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1759% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1573% | -1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00127 | 89.7% | 0.1142% | 0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00156 | 72.9% | 0.1137% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00132 | 83.9% | 0.1109% | 0.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00127 | -81.4% | -0.1032% | -0.7% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00057 | 172.2% | -0.0987% | -0.7% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00187 | 51.3% | -0.0957% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00075 | 124.5% | -0.0930% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 5% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.47% against 1.41%).
- Against the market: long side 0.70% a year (Sharpe 0.80), short side 0.69% (Sharpe 0.58; positive = its names lagged the market); long share 50%. Raw: long 8.57%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.62% | 0.81 | 0.33 |
| mid | 52% | 0.74% | 0.87 | 0.33 |
| high | 4% | 0.05% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOW@2012-06-29 | NOW | 0.031% | 2.2% | 2096 |
| GTLS@2006-07-26 | GTLS | 0.028% | 2.0% | 2517 |
| VECO@2004-01-02 | VECO | 0.028% | 2.0% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.028% | 2.0% | 2032 |
| CYBX@2004-01-02 | LIVN | 0.027% | 1.9% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.027% | 1.9% | 1254 |
| CNC@2004-01-02 | CNC | 0.027% | 1.9% | 2517 |
| BKE@2004-01-02 | BKE | 0.027% | 1.9% | 2517 |
| RNG@2013-09-27 | RNG | 0.027% | 1.9% | 1570 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -1.8% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00106 | 168.1% | -0.1783% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00148 | 112.2% | 0.1661% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1464% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00120 | 89.7% | 0.1079% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00122 | 83.9% | 0.1026% | 0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00139 | 72.9% | 0.1015% | 0.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00119 | 78.7% | 0.0940% | 0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00115 | -81.4% | -0.0937% | -0.7% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00051 | 172.2% | -0.0880% | -0.6% |  |
| 2021-06-02 | CNST@2018-07-19 | CNST | 0.00129 | 65.9% | 0.0850% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.47 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **9,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
