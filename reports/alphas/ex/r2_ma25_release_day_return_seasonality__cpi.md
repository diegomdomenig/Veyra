# r2_ma25_release_day_return_seasonality__cpi

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the main on CPI eves only.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.32 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.42 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 2.47 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.67 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.67 |
| residual Sharpe after momentum and reversal | 0.32 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.69 |
| rank IC x 100 | 0.59 | 1.20 |
| IC t-stat | 1.44 | 1.82 |
| P&L t-stat, gross, unsmoothed | 1.00 | 2.15 |
| Sharpe, gross, best-net half-life | 0.08 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.44 | **0.32** | 0.05 | 0.01 | 0.08 |
| unsmoothed (h0) | 0.32 | 0.24 | 0.01 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.24 | 0.09 | -0.05 | 0.10 | 0.38 | 0.02 | 0.37 | 0.01 | -0.24 | -0.25 | -0.20 | -0.27 | 0.26 | 0.29 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | 0.32 | -1.10% | 1.20% | 9.5% |
| 2 | -1.14 | 0.44 | -0.95% | 1.24% | 9.8% |
| 5 | -1.13 | 0.04 | -1.39% | 1.31% | 10.4% |
| 10 | -0.34 | 0.19 | -0.60% | 0.69% | 5.5% |
| 20 | -0.25 | 0.06 | -0.42% | 0.26% | 2.0% |
| 40 | -0.24 | 0.08 | -0.38% | 0.25% | 2.0% |
| 60 | -0.23 | 0.08 | -0.37% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | -0.05 | 0.50 | 0.47 | 0.39 | 0.36 | 0.00 | -0.14 | -0.22 | 0.06 | 0.52 | -0.20 | 0.37 | -0.05 | 0.82 | 0.34 | 0.33 | -0.15 | 0.25 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -1.27 | -3.60 | 0.01 | -4.13 | -0.58 | -1.03 |
| 2013 | -1.41 | 0.57 | -1.94 | -2.25 | -4.52 | -1.54 | -2.07 |
| 2014 | 0.86 | 0.17 | -2.48 | -0.18 | -3.78 | -0.94 | -1.39 |
| 2015 | 0.87 | 0.78 | -1.25 | 0.05 | -3.28 | -0.73 | -1.19 |
| 2016 | 0.36 | -0.23 | -1.84 | 0.27 | -3.66 | -0.03 | -0.44 |
| 2017 | 0.44 | 0.28 | -2.17 | 0.52 | -4.17 | -0.83 | -1.25 |
| 2018 | 0.54 | 0.44 | -1.39 | 0.15 | -3.71 | 0.90 | 0.52 |
| 2019 | 1.09 | 0.71 | -0.89 | 1.73 | -2.31 | 0.40 | 0.02 |
| 2020 | 4.07 | 1.32 | 0.42 | 2.10 | 0.42 | 1.50 | 1.27 |
| 2021 | -1.05 | 0.48 | -0.60 | -1.04 | -2.73 | 0.01 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.44

- Top 1% of name-days: -9% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.34% against 0.35%).
- Against the market: long side 0.14% a year (Sharpe 0.35), short side 0.21% (Sharpe 0.38; positive = its names lagged the market); long share 40%. Raw: long 1.70%, short -1.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.06% | 0.16 | 0.08 |
| mid | 20% | 0.07% | 0.17 | 0.08 |
| high | 64% | 0.23% | 0.58 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.019% | -5.5% | 295 |
| HTI@2004-11-01 | HALO | 0.019% | 5.4% | 600 |
| PCG@2004-01-02 | PCG | 0.017% | 4.8% | 600 |
| ESPR@2013-06-26 | ESPR | -0.016% | -4.4% | 340 |
| RRGB@2004-01-02 | RRGB | 0.015% | 4.4% | 600 |
| XENT@2014-07-24 | XENT | -0.015% | -4.4% | 305 |
| ILMN@2004-01-02 | ILMN | -0.015% | -4.1% | 600 |
| MASI@2007-08-08 | MASI | 0.014% | 4.1% | 600 |
| ALNY@2004-05-28 | ALNY | -0.014% | -4.0% | 600 |
| MW@2004-01-02 | TLRD | -0.014% | -3.9% | 465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00117 | 83.9% | 0.0980% | 2.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00123 | 74.1% | -0.0911% | -2.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00100 | 81.1% | 0.0814% | 2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00091 | 87.7% | -0.0799% | -2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00076 | 98.0% | 0.0747% | 2.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00092 | 77.5% | -0.0714% | -2.0% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00101 | 69.6% | 0.0706% | 2.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00090 | 73.9% | -0.0668% | -1.9% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00124 | -52.4% | 0.0651% | 1.8% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00114 | 56.9% | 0.0651% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -65% of the gross P&L (11% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.12% against 0.11%).
- Against the market: long side -0.02% a year (Sharpe -0.14), short side 0.13% (Sharpe 0.54; positive = its names lagged the market); long share -21%. Raw: long -0.06%, short 0.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | -0.07% | -0.45 | 0.02 |
| mid | 86% | 0.10% | 0.56 | 0.02 |
| high | 73% | 0.08% | 0.51 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRGB@2004-01-02 | RRGB | 0.011% | 9.6% | 120 |
| FOSL@2004-01-02 | FOSL | -0.010% | -9.3% | 98 |
| HTI@2004-11-01 | HALO | 0.010% | 9.2% | 120 |
| KRA@2009-12-17 | KRA | 0.008% | 7.3% | 117 |
| CAKE@2004-01-02 | CAKE | 0.008% | 6.9% | 120 |
| PCG@2004-01-02 | PCG | 0.008% | 6.9% | 120 |
| DDS@2004-01-02 | DDS | 0.007% | 6.5% | 120 |
| TGI@2004-01-02 | TGI | 0.007% | 6.4% | 120 |
| VOLC@2006-06-15 |  | -0.007% | -6.2% | 38 |
| CNK@2007-04-24 | CNK | 0.007% | 6.1% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00091 | 87.7% | -0.0799% | -7.2% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00110 | 57.4% | -0.0629% | -5.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00108 | 55.3% | -0.0597% | -5.4% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00101 | 50.6% | -0.0512% | -4.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00057 | -84.5% | -0.0481% | -4.3% | yes |
| 2019-10-10 | PCG@2004-01-02 | PCG | -0.00141 | -29.1% | 0.0409% | 3.7% |  |
| 2013-02-21 | PAY@2005-04-29 | PAY | -0.00096 | -42.8% | 0.0409% | 3.7% |  |
| 2021-11-10 | GPAC@2015-10-29 | PRPL | 0.00167 | -24.5% | -0.0408% | -3.7% |  |
| 2018-01-12 | ATRA@2014-10-16 | ATRA | -0.00118 | 27.5% | -0.0326% | -2.9% |  |
| 2018-05-10 | MDCA@2004-01-02 | MDCA | 0.00107 | -29.2% | -0.0313% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | 1.39 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **52,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
