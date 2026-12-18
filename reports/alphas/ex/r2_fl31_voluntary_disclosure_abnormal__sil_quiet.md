# r2_fl31_voluntary_disclosure_abnormal__sil_quiet

FL31 blend: the mean of the cross-sectional ranks of silence (``__silence_gated``) and the going-quiet count (min(V - base, 0) / sqrt(base + 1), W = 63), among firms with 6+ voluntary 8-Ks on rows t-504 .. t-1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.98 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 16% / 18% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 1.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.74 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.25 |
| residual Sharpe after momentum and reversal | 0.98 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.64 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 0.91 | 0.69 |
| P&L t-stat, gross, unsmoothed | 1.48 | 0.80 |
| Sharpe, gross, best-net half-life | 0.98 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.98 | **0.98** | 0.07 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.45 | 0.49 | 0.05 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.04 | -0.03 | 0.08 | -0.21 | 0.16 | 0.03 | 0.06 | 0.10 | -0.04 | -0.10 | -0.02 | -0.12 | 0.03 | 0.09 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.45 | -1.01% | 1.48% | 11.8% |
| 2 | -0.18 | 0.58 | -0.28% | 0.95% | 7.5% |
| 5 | 0.04 | 0.67 | 0.06% | 0.74% | 5.8% |
| 10 | 0.24 | 0.78 | 0.37% | 0.60% | 4.8% |
| 20 | 0.43 | 0.89 | 0.69% | 0.49% | 3.9% |
| 40 | 0.55 | 0.95 | 0.92% | 0.40% | 3.2% |
| 60 | 0.62 | 0.98 | 1.05% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.09 | 0.10 | 0.12 | 0.10 | 0.09 | 0.07 | 0.08 | 0.10 | 0.09 | 0.11 | 0.08 | 0.08 | 0.06 | 0.12 | 0.10 | 0.12 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.51 | 1.16 | 0.84 | -0.37 | 1.51 | 1.16 |
| 2013 | -0.06 | 0.48 | 0.01 | -0.48 | -1.84 | 0.48 | 0.01 |
| 2014 | 0.09 | 1.03 | 0.65 | 0.17 | -1.23 | 1.03 | 0.65 |
| 2015 | -0.00 | 0.51 | 0.12 | 0.58 | -0.54 | 0.51 | 0.12 |
| 2016 | 0.07 | 1.49 | 1.13 | 1.03 | -0.10 | 1.49 | 1.13 |
| 2017 | -0.14 | -0.05 | -0.46 | -0.21 | -1.36 | -0.05 | -0.46 |
| 2018 | 0.27 | 1.93 | 1.55 | 1.29 | 0.24 | 1.93 | 1.55 |
| 2019 | -0.02 | 0.82 | 0.41 | 0.42 | -0.56 | 0.82 | 0.41 |
| 2020 | -0.09 | 0.91 | 0.60 | 0.16 | -0.72 | 0.91 | 0.60 |
| 2021 | 0.13 | 1.04 | 0.73 | 0.61 | -0.29 | 1.04 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.98

- Top 1% of name-days: 35% of the gross P&L (16% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.36% against 1.67%).
- Against the market: long side 0.27% a year (Sharpe 0.20), short side 1.40% (Sharpe 0.88; positive = its names lagged the market); long share 16%. Raw: long 8.13%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.17% | 1.13 | 0.29 |
| mid | 4% | 0.07% | 0.05 | 0.32 |
| high | 26% | 0.43% | 0.37 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.119% | 7.2% | 464 |
| AMC@2013-12-18 | AMC | -0.084% | -5.0% | 1305 |
| PBYI@2012-10-19 | PBYI | 0.076% | 4.6% | 1951 |
| AXSM@2015-11-19 | AXSM | 0.076% | 4.6% | 695 |
| FOLD@2007-05-31 | FOLD | 0.067% | 4.0% | 1783 |
| AVII@2004-01-02 | SRPT | 0.066% | 4.0% | 2328 |
| LCC@2005-09-27 | AAL | -0.064% | -3.9% | 2516 |
| WMS@2014-07-25 | WMS | -0.062% | -3.7% | 1365 |
| OMI@2004-01-02 | OMI | 0.058% | 3.5% | 506 |
| THO@2004-01-02 | THO | 0.055% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00380 | 295.4% | 1.1227% | 6.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00439 | 199.7% | 0.8765% | 5.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00263 | 171.6% | -0.4520% | -2.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00417 | 92.5% | -0.3853% | -2.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00423 | 86.9% | 0.3675% | 2.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00249 | 121.7% | 0.3025% | 1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00315 | 95.2% | -0.3002% | -1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00340 | 87.3% | 0.2971% | 1.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00351 | -81.4% | 0.2856% | 1.7% | yes |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00455 | 62.5% | 0.2847% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.64% against 0.72%).
- Against the market: long side -0.30% a year (Sharpe -0.21), short side 1.03% (Sharpe 0.66; positive = its names lagged the market); long share -42%. Raw: long 7.55%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 0.71% | 0.68 | 0.29 |
| mid | -17% | -0.12% | -0.12 | 0.32 |
| high | 19% | 0.14% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.095% | 13.2% | 713 |
| AMC@2013-12-18 | AMC | -0.070% | -9.7% | 1305 |
| SM@2004-01-02 | SM | 0.066% | 9.1% | 2307 |
| ZONA@2004-01-02 | RPRX | 0.064% | 8.9% | 674 |
| ZGNX@2010-11-23 | ZGNX | -0.064% | -8.8% | 1574 |
| ITCI@2014-01-31 | ITCI | -0.062% | -8.6% | 1595 |
| X@2004-01-02 | X | 0.058% | 8.0% | 1415 |
| NVAX@2004-01-02 | NVAX | 0.054% | 7.5% | 464 |
| AXSM@2015-11-19 | AXSM | 0.054% | 7.4% | 695 |
| CCXI@2012-02-08 | CCXI | 0.053% | 7.4% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00350 | 230.9% | 0.8082% | 11.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00289 | 193.5% | -0.5588% | -7.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00261 | 199.7% | 0.5209% | 7.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00245 | 172.2% | -0.4219% | -5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00119 | 295.4% | 0.3506% | 4.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00266 | 106.0% | 0.2819% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00156 | 171.6% | -0.2672% | -3.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00311 | -85.4% | -0.2651% | -3.7% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00277 | 95.2% | -0.2637% | -3.7% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00344 | 71.9% | 0.2477% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.00 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **33,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
