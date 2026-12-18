# r2_pr46_lottery_x_cgo__half_s

Lot x xr(CGO) in the less liquid half only.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 15% / 17% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | -0.09 |
| residual Sharpe after momentum and reversal | 0.44 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.60 |
| rank IC x 100 | 0.17 | 0.18 |
| IC t-stat | 3.27 | 3.27 |
| P&L t-stat, gross, unsmoothed | 0.12 | -0.27 |
| Sharpe, gross, best-net half-life | 0.61 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.44** | 0.24 | 0.02 | 0.28 |
| unsmoothed (h0) | 0.04 | -0.09 | 0.14 | 0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | -0.06 | 0.04 | 0.06 | -0.06 | 0.49 | -0.06 | 0.19 | 0.29 | -0.11 | -0.11 | 0.08 | -0.06 | 0.05 | 0.37 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.04 | -2.80% | 2.63% | 20.9% |
| 2 | -0.57 | 0.21 | -1.16% | 1.34% | 10.6% |
| 5 | -0.28 | 0.32 | -0.56% | 0.96% | 7.6% |
| 10 | -0.06 | 0.43 | -0.12% | 0.74% | 5.8% |
| 20 | 0.14 | 0.54 | 0.27% | 0.56% | 4.5% |
| 40 | 0.25 | 0.59 | 0.50% | 0.44% | 3.5% |
| 60 | 0.30 | 0.61 | 0.60% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.17 | 0.19 | 0.20 | 0.22 | 0.16 | 0.16 | 0.16 | 0.15 | 0.17 | 0.17 | 0.15 | 0.16 | 0.19 | 0.20 | 0.14 | 0.17 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.42 | -0.79 | 1.10 | -0.79 | -0.42 | -0.79 |
| 2013 | 0.29 | -0.24 | -0.63 | 1.24 | -0.78 | -0.24 | -0.63 |
| 2014 | 0.19 | 0.42 | 0.02 | 0.71 | -1.12 | 0.42 | 0.02 |
| 2015 | 0.13 | 1.48 | 1.11 | 0.20 | -1.56 | 1.48 | 1.11 |
| 2016 | 0.20 | 0.41 | 0.04 | 0.74 | -0.90 | 0.41 | 0.04 |
| 2017 | 0.30 | 1.34 | 1.04 | 0.19 | -1.33 | 1.34 | 1.04 |
| 2018 | 0.07 | 1.41 | 1.08 | -0.73 | -2.42 | 1.41 | 1.08 |
| 2019 | 0.37 | 0.09 | -0.21 | 0.99 | -0.61 | 0.09 | -0.21 |
| 2020 | -0.26 | -0.15 | -0.39 | -1.95 | -2.83 | -0.15 | -0.39 |
| 2021 | 0.18 | 2.03 | 1.73 | 0.63 | -0.88 | 2.03 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -105% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.43% against 1.25%).
- Against the market: long side 0.96% a year (Sharpe 0.49), short side 0.29% (Sharpe 0.13; positive = its names lagged the market); long share 77%. Raw: long 8.83%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.51% | 0.29 | 0.64 |
| mid | 49% | 0.61% | 0.54 | 0.35 |
| high | 10% | 0.12% | 0.74 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.091% | -7.3% | 1560 |
| ARWR@2004-09-03 | ARWR | 0.070% | 5.6% | 1223 |
| ITCI@2014-01-31 | ITCI | -0.064% | -5.1% | 1415 |
| TUP@2004-01-02 | TUP | 0.061% | 4.9% | 2115 |
| CONN@2004-01-02 | CONN | 0.060% | 4.8% | 1969 |
| ACET@2004-01-02 | ACET | 0.058% | 4.6% | 584 |
| TGTX@2013-05-30 | TGTX | 0.057% | 4.6% | 1397 |
| AEGR@2010-10-22 | AEGR | 0.054% | 4.3% | 292 |
| UNFI@2004-01-02 | UNFI | 0.053% | 4.2% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.053% | -4.2% | 1778 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00267 | 230.9% | -0.6174% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00219 | 168.1% | -0.3687% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00179 | 193.5% | -0.3473% | -2.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00336 | 95.9% | -0.3226% | -2.6% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00474 | -64.1% | 0.3037% | 2.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00398 | 76.3% | -0.3035% | -2.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00336 | 83.9% | -0.2817% | -2.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00276 | 95.1% | -0.2619% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00195 | 130.4% | -0.2541% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00175 | 145.0% | 0.2533% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1511% of the gross P&L (12% of the absolute contributions); top 10 names: -535%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.16% against 0.08%).
- Against the market: long side 0.43% a year (Sharpe 0.21), short side -0.36% (Sharpe -0.15; positive = its names lagged the market); long share 578%. Raw: long 8.32%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.03% | -0.02 | 0.67 |
| mid | 140% | 0.11% | 0.11 | 0.33 |
| high | -7% | -0.01% | -0.26 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXPE@2004-01-02 | DXPE | -0.066% | -82.8% | 2160 |
| ANGI@2011-11-17 | ANGI | -0.062% | -78.4% | 1661 |
| ESPR@2013-06-26 | ESPR | 0.056% | 69.9% | 1149 |
| LXU@2004-01-02 | LXU | -0.055% | -68.6% | 1592 |
| CDIS@2004-01-02 | HLX | -0.053% | -66.9% | 1660 |
| OMI@2004-01-02 | OMI | -0.051% | -64.6% | 2172 |
| CRBP@2015-04-16 | CRBP | -0.049% | -61.5% | 678 |
| PCR@2004-01-02 | TPC | -0.049% | -61.4% | 2517 |
| CYTK@2004-04-29 | CYTK | -0.048% | -60.7% | 920 |
| OMER@2009-10-08 | OMER | -0.048% | -59.8% | 1560 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00244 | 230.9% | -0.5639% | -70.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00250 | 193.5% | 0.4837% | 60.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00222 | 145.0% | -0.3223% | -40.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00171 | 172.2% | -0.2944% | -37.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00161 | 170.8% | -0.2744% | -34.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00318 | 85.3% | 0.2717% | 34.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00231 | 112.4% | 0.2594% | 32.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00242 | 106.0% | -0.2567% | -32.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00392 | 65.2% | -0.2553% | -32.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00286 | 83.0% | 0.2376% | 29.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.30 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **27,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
