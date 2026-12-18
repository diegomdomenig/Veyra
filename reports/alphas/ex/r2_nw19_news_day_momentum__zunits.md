# r2_nw19_news_day_momentum__zunits

Main summing z (each day's industry-adjusted return over its sigma63, clipped +-6) instead of returns.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.30 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.38 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -156% / 13% / -9% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -1.97 |
| IC t-stat (Newey-West, 10 lags) | -6.27 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0051 / -6.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.30 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.48 | -0.46 |
| residual Sharpe after momentum and reversal | -0.30 | -0.44 |
| Sharpe, gross, returns clipped at ±30% | -0.38 | -0.33 |
| rank IC x 100 | -0.51 | -0.57 |
| IC t-stat | -6.27 | -5.99 |
| P&L t-stat, gross, unsmoothed | -1.44 | -1.35 |
| Sharpe, gross, best-net half-life | -0.42 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.40 | **-0.30** | -0.24 | 0.04 | 0.31 |
| unsmoothed (h0) | -0.48 | -0.39 | -0.24 | 0.03 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.11 | -0.01 | -0.03 | 0.01 | 0.20 | -0.49 | -0.10 | -0.26 | -0.11 | 0.20 | 0.28 | 0.14 | 0.21 | -0.13 | 0.34 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.48 | -2.35% | 1.16% | 9.2% |
| 2 | -0.91 | -0.46 | -1.78% | 0.63% | 5.0% |
| 5 | -0.82 | -0.44 | -1.61% | 0.49% | 3.9% |
| 10 | -0.74 | -0.40 | -1.44% | 0.42% | 3.3% |
| 20 | -0.78 | -0.47 | -1.53% | 0.36% | 2.9% |
| 40 | -0.74 | -0.44 | -1.43% | 0.33% | 2.6% |
| 60 | -0.71 | -0.42 | -1.37% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.50 | -0.50 | -0.50 | -0.50 | -0.49 | -0.50 | -0.50 | -0.50 | -0.51 | -0.50 | -0.49 | -0.49 | -0.50 | -0.49 | -0.49 | -0.47 | -0.49 | -0.47 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -1.73 | -2.21 | -1.73 | -2.77 | -1.75 | -2.17 |
| 2013 | -0.47 | -0.36 | -0.86 | -0.48 | -1.56 | -0.40 | -0.84 |
| 2014 | -0.24 | 0.19 | -0.37 | -0.08 | -1.27 | -0.15 | -0.61 |
| 2015 | -0.84 | -2.13 | -2.41 | -2.10 | -2.71 | -2.41 | -2.67 |
| 2016 | -0.50 | -0.56 | -0.90 | -0.89 | -1.57 | -0.25 | -0.53 |
| 2017 | -0.38 | 0.38 | -0.02 | -0.19 | -1.03 | -0.16 | -0.51 |
| 2018 | -0.82 | -1.32 | -1.67 | -1.15 | -1.85 | -1.00 | -1.34 |
| 2019 | -0.35 | 0.56 | 0.28 | 0.17 | -0.43 | 0.91 | 0.67 |
| 2020 | -0.45 | 0.47 | 0.19 | 0.77 | 0.21 | -0.09 | -0.33 |
| 2021 | -0.56 | 0.11 | -0.20 | 0.20 | -0.45 | 0.21 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.40

- Top 1% of name-days: -156% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.73% against -0.77%).
- Against the market: long side -0.27% a year (Sharpe -0.16), short side -0.48% (Sharpe -0.28; positive = its names lagged the market); long share 36%. Raw: long 7.57%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.28% | -0.34 | 0.15 |
| mid | 49% | -0.38% | -0.31 | 0.32 |
| high | 15% | -0.12% | -0.10 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.093% | -12.0% | 985 |
| MNK@2013-07-01 | MNK | 0.081% | -10.5% | 1302 |
| GME@2004-01-02 | GME | 0.075% | -9.7% | 2285 |
| PTCT@2013-06-20 | PTCT | -0.073% | 9.4% | 1826 |
| MRNA@2018-12-07 | MRNA | 0.072% | -9.3% | 525 |
| SHOP@2015-05-21 | SHOP | -0.070% | 9.1% | 1407 |
| MU@2004-01-02 | MU | 0.058% | -7.5% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.058% | 7.4% | 1428 |
| DXCM@2005-04-14 | DXCM | -0.057% | 7.3% | 1937 |
| CLVS@2011-11-16 | CLVS | -0.054% | 7.0% | 1904 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00130 | 199.7% | -0.2599% | 3.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00207 | 120.1% | -0.2485% | 3.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00331 | 68.6% | -0.2269% | 2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2230% | -2.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00274 | -81.4% | 0.2227% | -2.9% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00145 | 145.0% | 0.2101% | -2.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00280 | 74.6% | -0.2085% | 2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00184 | 112.4% | -0.2073% | 2.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00236 | -84.5% | 0.1997% | -2.6% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00182 | 109.7% | -0.1994% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.48

- Top 1% of name-days: -115% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -0.86% against -0.94%).
- Against the market: long side -0.44% a year (Sharpe -0.25), short side -0.47% (Sharpe -0.27; positive = its names lagged the market); long share 48%. Raw: long 7.40%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.28% | -0.35 | 0.15 |
| mid | 57% | -0.54% | -0.44 | 0.32 |
| high | 13% | -0.12% | -0.10 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.100% | -10.6% | 985 |
| GME@2004-01-02 | GME | 0.092% | -9.8% | 2285 |
| PTCT@2013-06-20 | PTCT | -0.086% | 9.2% | 1820 |
| MNK@2013-07-01 | MNK | 0.080% | -8.5% | 1302 |
| MRNA@2018-12-07 | MRNA | 0.078% | -8.2% | 525 |
| SHOP@2015-05-21 | SHOP | -0.066% | 7.1% | 1407 |
| MU@2004-01-02 | MU | 0.059% | -6.2% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.058% | 6.1% | 1876 |
| SEDG@2015-03-26 | SEDG | -0.052% | 5.5% | 1311 |
| CLVS@2011-11-16 | CLVS | -0.052% | 5.5% | 1896 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00132 | 199.7% | -0.2644% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00222 | 112.4% | -0.2500% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 230.9% | 0.2444% | -2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00354 | 68.6% | -0.2429% | 2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00200 | 120.1% | -0.2400% | 2.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00275 | -81.4% | 0.2236% | -2.4% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00299 | 74.6% | -0.2228% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00124 | 171.6% | 0.2120% | -2.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00239 | -84.5% | 0.2020% | -2.1% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00180 | 109.7% | -0.1972% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.62 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **70,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
