# r2_pa37_small_vs_large_twin__ctrl_small_r2hi

Control (doubt test on well-hedged names): the tier-S replica on the same stocks as __r2hi.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.42 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.67 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 13% / -15% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.86 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 11.0% |
| cost-model cost a year | 6.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / -0.19% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.67 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.67 |
| residual Sharpe after momentum and reversal | 0.42 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.74 |
| rank IC x 100 | -0.10 | -0.09 |
| IC t-stat | -0.69 | -0.58 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.61 |
| Sharpe, gross, best-net half-life | 0.42 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.10 |
| best-net half-life | 40 | 20 |
| style R² | 0.42 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.67 | **0.42** | -0.14 | 0.40 | 0.35 |
| unsmoothed (h0) | 0.64 | 0.04 | -0.00 | 0.63 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | -0.05 | -0.05 | 0.03 | 0.17 | -0.49 | -0.30 | -0.13 | -0.27 | 0.21 | 0.27 | 0.17 | 0.22 | -0.10 | 0.42 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 0.64 | -6.20% | 7.88% | 62.6% |
| 2 | -0.99 | 0.59 | -2.89% | 4.37% | 34.7% |
| 5 | -0.60 | 0.65 | -1.66% | 3.20% | 25.4% |
| 10 | -0.34 | 0.67 | -0.92% | 2.51% | 19.9% |
| 20 | -0.19 | 0.58 | -0.53% | 1.88% | 14.9% |
| 40 | -0.16 | 0.42 | -0.45% | 1.38% | 11.0% |
| 60 | -0.18 | 0.31 | -0.52% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.14 | -0.33 | -0.28 | -0.20 | -0.05 | 0.03 | 0.11 | 0.23 | 0.18 | 0.11 | 0.10 | 0.04 | 0.05 | 0.13 | 0.04 | 0.02 | 0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.61 | -0.84 | 2.17 | -2.09 | 0.45 | -0.26 |
| 2013 | -0.33 | -1.18 | -2.74 | 0.69 | -4.28 | -1.00 | -1.79 |
| 2014 | -0.27 | -0.38 | -1.57 | -1.09 | -4.89 | -0.51 | -1.21 |
| 2015 | -0.44 | -1.76 | -2.88 | -0.96 | -4.24 | -1.60 | -2.18 |
| 2016 | -0.92 | 1.90 | 0.81 | -1.45 | -4.84 | 1.59 | 0.92 |
| 2017 | 0.24 | 1.68 | 0.43 | 0.40 | -3.56 | 1.23 | 0.39 |
| 2018 | 0.16 | 0.79 | -0.45 | 1.32 | -2.22 | -0.03 | -0.73 |
| 2019 | -0.68 | 0.85 | -0.35 | -1.60 | -5.40 | 1.64 | 1.00 |
| 2020 | 0.76 | 1.46 | 0.93 | 2.68 | 1.40 | 1.26 | 0.93 |
| 2021 | -0.01 | 1.69 | 0.65 | 1.40 | -1.66 | 0.51 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.67

- Top 1% of name-days: 113% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.79% against 1.84%).
- Against the market: long side 1.64% a year (Sharpe 0.55), short side 0.20% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 9.52%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.49% | 0.25 | 0.61 |
| mid | 73% | 1.34% | 0.83 | 0.39 |
| high | 0% | 0.00% | 0.03 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.094% | -5.1% | 933 |
| INSM@2004-01-02 | INSM | 0.082% | 4.5% | 898 |
| OFG@2004-01-02 | OFG | -0.082% | -4.4% | 2447 |
| BOOT@2014-10-30 | BOOT | -0.081% | -4.4% | 722 |
| TGI@2004-01-02 | TGI | 0.078% | 4.2% | 1085 |
| KPTI@2013-11-06 | KPTI | -0.065% | -3.5% | 848 |
| WOR@2004-01-02 | WOR | -0.062% | -3.4% | 2363 |
| CTRN@2005-05-18 | CTRN | -0.062% | -3.4% | 709 |
| CLB@2004-01-02 | CLB | -0.061% | -3.3% | 480 |
| PTCT@2013-06-20 | PTCT | 0.061% | 3.3% | 678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00458 | 119.6% | 0.5478% | 3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00314 | 146.0% | 0.4592% | 2.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00562 | 80.4% | 0.4518% | 2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00319 | 120.1% | -0.3826% | -2.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00361 | -81.4% | -0.2940% | -1.6% | yes |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | -0.00737 | 38.5% | -0.2838% | -1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00298 | 92.6% | -0.2760% | -1.5% |  |
| 2019-02-22 | KPTI@2013-11-06 | KPTI | 0.00602 | -43.5% | -0.2617% | -1.4% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | 0.00575 | -45.4% | -0.2611% | -1.4% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00500 | 52.1% | 0.2607% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 101% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.08% against 1.93%).
- Against the market: long side 1.53% a year (Sharpe 0.50), short side 0.41% (Sharpe 0.13; positive = its names lagged the market); long share 79%. Raw: long 9.41%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.85% | 0.40 | 0.62 |
| mid | 56% | 1.08% | 0.64 | 0.38 |
| high | 0% | 0.00% | 0.19 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.147% | -7.6% | 915 |
| BZH@2004-01-02 | BZH | 0.087% | 4.5% | 2104 |
| SSRI@2004-01-02 | SSRM | -0.073% | -3.8% | 2056 |
| MGNX@2013-10-10 | MGNX | 0.071% | 3.7% | 651 |
| EPZM@2013-05-31 | EPZM | -0.066% | -3.4% | 487 |
| BAS@2005-12-09 | BAS | 0.065% | 3.4% | 919 |
| CENX@2004-01-02 | CENX | 0.064% | 3.3% | 1376 |
| TTI@2004-01-02 | TTI | 0.062% | 3.2% | 778 |
| POL@2004-01-02 | AVNT | -0.062% | -3.2% | 2043 |
| XHR@2015-02-04 | XHR | 0.060% | 3.1% | 1380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00216 | 230.9% | 0.4996% | 2.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00509 | -73.9% | 0.3762% | 2.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00437 | 85.3% | -0.3727% | -1.9% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | 0.00824 | 39.7% | 0.3273% | 1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00357 | 88.3% | 0.3150% | 1.6% |  |
| 2020-04-03 | GBX@2004-01-02 | GBX | -0.01598 | -19.2% | 0.3062% | 1.6% |  |
| 2020-03-24 | ALGT@2006-12-08 | ALGT | 0.01035 | 29.2% | 0.3025% | 1.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00417 | 72.0% | 0.3003% | 1.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00466 | -63.6% | -0.2962% | -1.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00328 | 89.7% | -0.2940% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.13 | nan |

## Trials

Trials in this window, every evaluation counted: **82,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
