# r2_xs19_ea_drift_short_response__flip_dsv

As __flip with AS from SH26's de-retailed short ratio dsv (is the flipped sign retail facilitation?).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.43 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.67 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 15% / 7% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.42 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.33 | 0.21 |
| residual Sharpe after momentum and reversal | 0.43 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.48 |
| rank IC x 100 | 0.23 | 0.31 |
| IC t-stat | 3.53 | 3.94 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.66 |
| Sharpe, gross, best-net half-life | 0.61 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.61 | **0.43** | 0.45 | 0.04 | 0.57 |
| unsmoothed (h0) | 0.33 | 0.08 | 0.41 | 0.05 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.19 | 0.05 | -0.05 | 0.07 | 0.67 | -0.08 | 0.48 | 0.08 | -0.42 | -0.40 | -0.24 | -0.30 | 0.54 | 0.70 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.33 | -2.01% | 2.81% | 22.3% |
| 2 | -0.27 | 0.40 | -0.81% | 1.77% | 14.1% |
| 5 | -0.02 | 0.49 | -0.06% | 1.17% | 9.3% |
| 10 | 0.19 | 0.57 | 0.49% | 0.76% | 6.1% |
| 20 | 0.31 | 0.61 | 0.82% | 0.53% | 4.2% |
| 40 | 0.37 | 0.61 | 0.99% | 0.41% | 3.2% |
| 60 | 0.38 | 0.61 | 1.04% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 | 0.23 | 0.26 | 0.24 | 0.24 | 0.24 | 0.21 | 0.21 | 0.20 | 0.22 | 0.21 | 0.21 | 0.17 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.87 | 0.51 | 0.79 | -0.53 | 0.76 | 0.43 |
| 2013 | -0.11 | -1.09 | -1.59 | -0.93 | -2.70 | -1.38 | -1.83 |
| 2014 | 0.11 | 1.99 | 1.46 | -0.39 | -1.90 | 2.01 | 1.53 |
| 2015 | 0.49 | 1.91 | 1.65 | 0.81 | -0.20 | 1.89 | 1.64 |
| 2016 | 0.09 | -1.36 | -1.61 | -1.85 | -3.05 | -1.36 | -1.59 |
| 2017 | 0.63 | 1.50 | 1.19 | 2.11 | 1.09 | 1.44 | 1.16 |
| 2018 | 0.49 | 1.62 | 1.29 | 1.63 | 0.27 | 1.80 | 1.51 |
| 2019 | 0.23 | -0.53 | -0.79 | -0.40 | -1.49 | -0.43 | -0.68 |
| 2020 | 0.06 | 0.89 | 0.74 | 0.31 | -0.23 | 1.01 | 0.87 |
| 2021 | 0.33 | 0.92 | 0.72 | 0.67 | -0.12 | 0.71 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.61

- Top 1% of name-days: -51% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.76% against 1.65%).
- Against the market: long side 1.45% a year (Sharpe 0.77), short side 0.18% (Sharpe 0.14; positive = its names lagged the market); long share 89%. Raw: long 9.33%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.52% | 0.53 | 0.30 |
| mid | 54% | 0.90% | 0.68 | 0.34 |
| high | 14% | 0.23% | 0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.113% | -6.9% | 2256 |
| SQ@2015-11-19 | SQ | 0.060% | 3.6% | 1171 |
| STRP@2013-08-01 |  | -0.054% | -3.3% | 555 |
| DXCM@2005-04-14 | DXCM | 0.053% | 3.2% | 2429 |
| NVAX@2004-01-02 | NVAX | -0.051% | -3.1% | 916 |
| FTNT@2009-11-18 | FTNT | 0.049% | 3.0% | 2371 |
| VEEV@2013-10-16 | VEEV | 0.049% | 3.0% | 1783 |
| FIVN@2014-04-04 | FIVN | 0.044% | 2.7% | 1296 |
| DVAX@2004-02-19 | DVAX | 0.044% | 2.6% | 982 |
| HUBS@2014-10-09 | HUBS | 0.042% | 2.5% | 1546 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00269 | 134.8% | -0.3633% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00172 | 151.2% | -0.2605% | -1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00266 | 98.0% | 0.2605% | 1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00271 | 92.7% | -0.2516% | -1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00277 | 85.3% | 0.2361% | 1.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00298 | -69.4% | -0.2065% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00190 | 103.9% | -0.1978% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00174 | 112.4% | -0.1956% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00277 | 68.6% | -0.1904% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00176 | 108.0% | -0.1903% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -14% of the gross P&L (23% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.15% against 1.05%).
- Against the market: long side 1.02% a year (Sharpe 0.36), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.90%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.90% | 0.57 | 0.29 |
| mid | 0% | 0.00% | 0.00 | 0.33 |
| high | 14% | 0.15% | 0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.182% | -17.3% | 200 |
| GME@2004-01-02 | GME | -0.173% | -16.4% | 976 |
| ADBE@2004-01-02 | ADBE | 0.108% | 10.2% | 1201 |
| UNFI@2004-01-02 | UNFI | 0.103% | 9.8% | 871 |
| RHAT@2004-01-02 |  | 0.102% | 9.7% | 921 |
| JOYG@2004-01-02 |  | 0.101% | 9.6% | 652 |
| AXSM@2015-11-19 | AXSM | -0.099% | -9.4% | 330 |
| CASY@2004-01-02 | CASY | -0.098% | -9.3% | 1199 |
| ZS@2018-03-16 | ZS | -0.095% | -9.0% | 318 |
| FRED@2004-01-02 | FRED | 0.095% | 9.0% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00828 | 151.2% | -1.2513% | -11.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01240 | 72.5% | -0.8991% | -8.5% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02410 | 22.9% | 0.5526% | 5.3% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02112 | 24.8% | -0.5241% | -5.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00508 | 98.0% | 0.4979% | 4.7% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.03466 | 14.1% | -0.4873% | -4.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00566 | -84.5% | 0.4784% | 4.5% | yes |
| 2012-07-24 | URI@2004-01-02 | URI | 0.05345 | -8.9% | -0.4733% | -4.5% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.03460 | 13.5% | 0.4658% | 4.4% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.03799 | 12.2% | 0.4651% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.19 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **35,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
