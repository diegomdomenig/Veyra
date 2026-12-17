# r2_ps11_voltime_rev__lo

PS11 main only after light volume (av_5 < -0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.78 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 50% / 6% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 15.2% |
| cost-model cost a year | 12.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.04% / 1.01% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.82 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.63 | 0.53 |
| residual Sharpe after momentum and reversal | 0.63 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.71 |
| rank IC x 100 | -0.02 | -0.06 |
| IC t-stat | -0.38 | -1.24 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.72 |
| Sharpe, gross, best-net half-life | 0.70 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.32 |
| best-net half-life | 10 | 5 |
| style R² | 0.13 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.84 | **0.63** | -0.06 | 0.51 | 0.13 |
| unsmoothed (h0) | 0.63 | 0.37 | -0.01 | 0.84 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.23 | 0.15 | -0.11 | 0.03 | 0.11 | -0.07 | -0.29 | -0.02 | -0.11 | 0.06 | 0.07 | -0.02 | 0.01 | -0.02 | 0.13 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.63 | -9.28% | 14.29% | 113.4% |
| 2 | -0.15 | 0.75 | -0.98% | 5.69% | 45.1% |
| 5 | 0.20 | 0.84 | 1.04% | 3.11% | 24.7% |
| 10 | 0.20 | 0.70 | 0.89% | 1.92% | 15.2% |
| 20 | 0.00 | 0.41 | 0.01% | 1.23% | 9.7% |
| 40 | -0.18 | 0.16 | -0.60% | 0.88% | 7.0% |
| 60 | -0.28 | 0.04 | -0.90% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.10 | -0.09 | -0.03 | -0.07 | -0.08 | -0.00 | -0.03 | -0.08 | 0.05 | 0.00 | -0.05 | -0.06 | -0.10 | 0.01 | -0.01 | 0.01 | 0.02 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.98 | 0.15 | -0.31 | -2.65 | 0.71 | 0.06 |
| 2013 | 0.06 | -0.41 | -1.53 | 0.22 | -2.74 | -1.47 | -2.34 |
| 2014 | -0.11 | 1.76 | 0.96 | -0.48 | -2.42 | 1.82 | 1.19 |
| 2015 | -0.19 | -0.12 | -0.84 | 0.24 | -1.79 | -0.46 | -1.01 |
| 2016 | -0.12 | 0.19 | -0.40 | 0.08 | -1.45 | 0.03 | -0.45 |
| 2017 | -0.04 | 0.29 | -0.52 | 0.07 | -2.24 | 0.54 | -0.10 |
| 2018 | -0.02 | 0.96 | 0.29 | 1.18 | -0.74 | 1.21 | 0.70 |
| 2019 | -0.09 | 1.19 | 0.48 | 0.46 | -1.28 | 1.26 | 0.72 |
| 2020 | 0.20 | 1.58 | 1.16 | 1.73 | 0.67 | 1.48 | 1.14 |
| 2021 | 0.33 | 1.30 | 0.82 | 1.99 | 0.47 | 0.94 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.84

- Top 1% of name-days: 134% of the gross P&L (50% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 3.75% against 4.41%).
- Against the market: long side 3.11% a year (Sharpe 0.57), short side 1.29% (Sharpe 0.29; positive = its names lagged the market); long share 71%. Raw: long 10.95%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.03% | -0.01 | 0.43 |
| mid | 70% | 3.09% | 1.04 | 0.35 |
| high | 30% | 1.34% | 0.56 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DFNS@2020-03-23 | IRNT | -0.307% | -7.0% | 35 |
| NABI@2004-01-02 | VXRT | -0.298% | -6.8% | 283 |
| APT@2004-01-02 | APT | 0.269% | 6.1% | 293 |
| AVII@2004-01-02 | SRPT | -0.223% | -5.1% | 2270 |
| DNJR@2018-03-20 | BTBT | 0.219% | 5.0% | 190 |
| OCN@2004-01-02 | OCN | 0.219% | 5.0% | 837 |
| DPII@2004-01-02 | INFI | 0.206% | 4.7% | 853 |
| HGSI@2004-01-02 |  | 0.204% | 4.6% | 170 |
| LAKE@2004-01-02 | LAKE | -0.201% | -4.6% | 431 |
| BCEI@2011-12-15 |  | 0.180% | 4.1% | 1414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.03865 | 78.6% | -3.0396% | -6.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02094 | 97.6% | 2.0448% | 4.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01746 | 109.7% | 1.9147% | 4.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.01991 | 92.5% | 1.8418% | 4.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.01893 | 83.0% | 1.5702% | 3.6% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.04968 | -31.5% | -1.5636% | -3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00834 | 168.1% | -1.4012% | -3.2% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.01942 | -69.2% | 1.3430% | 3.1% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.06363 | 20.4% | -1.2988% | -3.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.01728 | 72.9% | 1.2590% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 73% of the gross P&L (13% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 4.72% against 5.26%).
- Against the market: long side 6.23% a year (Sharpe 0.77), short side -0.96% (Sharpe -0.14; positive = its names lagged the market); long share 118%. Raw: long 13.93%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.29% | -0.05 | 0.42 |
| mid | 73% | 3.83% | 0.75 | 0.35 |
| high | 33% | 1.72% | 0.42 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.717% | 13.6% | 71 |
| BCEI@2011-12-15 | BCEI | 0.413% | 7.9% | 37 |
| PTCT@2013-06-20 | PTCT | 0.380% | 7.2% | 91 |
| MB@2015-06-19 | MB | 0.358% | 6.8% | 29 |
| TKMR@2010-11-15 | ABUS | 0.356% | 6.8% | 128 |
| LJPC@2004-01-02 | LJPC | -0.344% | -6.5% | 74 |
| ABH@2005-01-25 | FTK | -0.312% | -5.9% | 104 |
| PVTL@2018-04-20 |  | 0.295% | 5.6% | 40 |
| APPY@2007-08-28 | RIOT | 0.288% | 5.5% | 133 |
| ASPS@2009-08-10 | ASPS | -0.270% | -5.1% | 234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.08776 | 82.0% | 7.1925% | 13.7% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.09439 | -50.2% | -4.7372% | -9.0% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.05643 | 65.0% | 3.6656% | 7.0% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.07258 | 43.2% | 3.1337% | 6.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.03929 | 68.7% | 2.6984% | 5.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.04488 | -55.0% | -2.4682% | -4.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.04409 | 46.8% | -2.0633% | -3.9% |  |
| 2014-09-19 | ESI@2004-01-02 | ESI | 0.05544 | -35.3% | -1.9566% | -3.7% |  |
| 2020-05-18 | GLNG@2004-01-02 | GLNG | 0.07500 | 26.1% | 1.9540% | 3.7% |  |
| 2017-07-13 | NVGS@2013-11-21 | NVGS | -0.05235 | 35.9% | -1.8785% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.09 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **4,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
