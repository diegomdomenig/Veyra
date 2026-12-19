# r2_nw73_stale_news_fade__cen

-z[k] x (ST[k] - the median ST of the session's events): stale moves faded, fresh ones followed, size held by z.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.54 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.50 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 24% / 3% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.49 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.01 | 0.10 |
| residual Sharpe after momentum and reversal | 0.54 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.45 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 1.28 | 1.29 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.31 |
| Sharpe, gross, best-net half-life | 0.33 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.54 | **0.54** | -0.06 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.01 | -0.04 | -0.03 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | 0.03 | -0.01 | 0.02 | 0.10 | -0.25 | -0.11 | -0.11 | -0.13 | 0.15 | 0.16 | 0.08 | 0.12 | -0.08 | 0.12 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.52 | 0.01 | -9.82% | 9.62% | 76.3% |
| 2 | -1.55 | 0.21 | -4.32% | 4.65% | 36.9% |
| 5 | -0.93 | 0.45 | -2.03% | 2.76% | 21.9% |
| 10 | -0.55 | 0.54 | -1.01% | 1.76% | 14.0% |
| 20 | -0.32 | 0.52 | -0.52% | 1.13% | 9.0% |
| 40 | -0.30 | 0.35 | -0.48% | 0.79% | 6.3% |
| 60 | -0.24 | 0.33 | -0.39% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.04 | -0.09 | 0.00 | 0.00 | -0.03 | 0.07 | 0.03 | 0.02 | 0.01 | -0.01 | -0.05 | -0.04 | -0.01 | -0.06 | -0.01 | 0.02 | 0.01 | 0.05 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.08 | -1.24 | 0.15 | -2.38 | -0.43 | -1.13 |
| 2013 | 0.00 | 0.82 | -0.59 | -0.15 | -3.79 | 1.29 | 0.60 |
| 2014 | 0.02 | -0.03 | -1.28 | -0.05 | -3.25 | 0.50 | -0.17 |
| 2015 | 0.18 | -0.33 | -1.41 | 0.19 | -2.31 | -0.82 | -1.40 |
| 2016 | -0.02 | 1.75 | 0.85 | -0.19 | -2.46 | 2.23 | 1.71 |
| 2017 | 0.05 | -0.23 | -1.39 | -1.21 | -3.68 | -1.16 | -1.75 |
| 2018 | 0.17 | 1.53 | 0.24 | 0.54 | -2.16 | 0.66 | -0.00 |
| 2019 | -0.07 | 1.46 | 0.43 | -0.71 | -3.20 | 0.30 | -0.24 |
| 2020 | 0.33 | -0.58 | -1.48 | 0.95 | -1.14 | -0.72 | -1.20 |
| 2021 | -0.04 | 0.95 | -0.02 | 0.46 | -1.88 | 1.51 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.54

- Top 1% of name-days: 111% of the gross P&L (24% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.88% against 1.00%).
- Against the market: long side 0.39% a year (Sharpe 0.23), short side 0.60% (Sharpe 0.35; positive = its names lagged the market); long share 39%. Raw: long 8.25%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.32% | 0.31 | 0.18 |
| mid | 34% | 0.34% | 0.28 | 0.30 |
| high | 34% | 0.34% | 0.28 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROKU@2017-09-28 | ROKU | 0.076% | 7.6% | 818 |
| TXMD@2013-04-23 | TXMD | 0.065% | 6.5% | 592 |
| ZONA@2004-01-02 | RPRX | 0.063% | 6.3% | 654 |
| ARQL@2004-01-02 |  | 0.061% | 6.1% | 163 |
| DISH@2004-01-02 | DISH | -0.061% | -6.1% | 2517 |
| TGI@2004-01-02 | TGI | -0.058% | -5.8% | 2517 |
| COUP@2016-10-06 | COUP | -0.057% | -5.7% | 1020 |
| GME@2004-01-02 | GME | -0.056% | -5.6% | 2168 |
| XEC@2004-01-02 |  | -0.056% | -5.6% | 2475 |
| OMER@2009-10-08 | OMER | 0.056% | 5.6% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00867 | -84.5% | -0.7332% | -7.3% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00375 | 121.7% | 0.4556% | 4.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00574 | 74.6% | 0.4285% | 4.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00409 | 103.9% | 0.4248% | 4.3% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.03126 | 13.2% | 0.4136% | 4.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00442 | 71.9% | 0.3183% | 3.2% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00559 | 55.3% | -0.3088% | -3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00374 | -81.2% | 0.3038% | 3.0% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00340 | 87.0% | 0.2959% | 3.0% |  |
| 2017-05-24 | TGI@2004-01-02 | TGI | -0.00940 | 30.5% | -0.2869% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -180% of the gross P&L (16% of the absolute contributions); top 10 names: 395%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.36% against 0.05%).
- Against the market: long side -0.33% a year (Sharpe -0.10), short side 0.38% (Sharpe 0.11; positive = its names lagged the market); long share -562%. Raw: long 7.52%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -932% | -0.48% | -0.23 | 0.16 |
| mid | 459% | 0.24% | 0.09 | 0.28 |
| high | 573% | 0.30% | 0.11 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.256% | -495.8% | 376 |
| AMC@2013-12-18 | AMC | -0.243% | -470.4% | 340 |
| ALNY@2004-05-28 | ALNY | 0.196% | 378.7% | 617 |
| HRTX@2014-01-23 | HRTX | 0.179% | 346.3% | 151 |
| ICPT@2012-10-11 | ICPT | 0.177% | 342.6% | 397 |
| VVUS@2004-01-02 | VVUS | 0.172% | 332.4% | 190 |
| AIMT@2015-08-06 | AIMT | -0.169% | -327.0% | 91 |
| RDUS@2014-06-06 | RDUS | 0.145% | 281.3% | 225 |
| VIR@2019-10-11 | VIR | 0.144% | 277.9% | 90 |
| COTY@2013-06-13 | COTY | -0.140% | -271.2% | 279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00900 | 171.6% | -1.5449% | -299.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01581 | 92.7% | -1.4662% | -284.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01422 | 95.2% | -1.3545% | -262.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01703 | 77.5% | 1.3201% | 255.8% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.03151 | -38.4% | -1.2098% | -234.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.02411 | -49.7% | 1.1977% | 232.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.01270 | -84.5% | -1.0739% | -208.1% | yes |
| 2019-02-08 | COTY@2013-06-13 | COTY | -0.03029 | 32.2% | -0.9739% | -188.7% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.04759 | 18.7% | 0.8876% | 172.0% |  |
| 2017-05-08 | STRP@2013-08-01 | STRP | -0.02556 | 33.0% | -0.8428% | -163.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.05 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **83,701**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
