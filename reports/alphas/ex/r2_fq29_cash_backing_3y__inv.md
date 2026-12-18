# r2_fq29_cash_backing_3y__inv

Minus net investment over 12 quarters: (D&A - capex) / average assets, annualised (the investment part of the main score).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.47** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.38 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.40 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 12% / -15% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.77% / 0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.47 | -0.37 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | -0.50 | -0.38 |
| residual Sharpe after momentum and reversal | -0.38 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | -0.30 |
| rank IC x 100 | -0.15 | -0.17 |
| IC t-stat | -2.05 | -2.06 |
| P&L t-stat, gross, unsmoothed | -1.55 | -1.19 |
| Sharpe, gross, best-net half-life | -0.47 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.64 |
| best-net half-life | 40 | 5 |
| style R² | 0.19 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.47 | **-0.38** | -0.07 | -0.01 | 0.04 |
| unsmoothed (h0) | -0.50 | -0.40 | -0.08 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | -0.18 | -0.03 | 0.04 | -0.10 | -0.19 | 0.01 | -0.25 | 0.02 | 0.17 | 0.21 | 0.18 | 0.34 | -0.22 | 0.19 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.50 | -1.35% | 0.29% | 2.3% |
| 2 | -0.81 | -0.49 | -1.31% | 0.27% | 2.1% |
| 5 | -0.80 | -0.48 | -1.28% | 0.26% | 2.1% |
| 10 | -0.79 | -0.47 | -1.27% | 0.26% | 2.1% |
| 20 | -0.82 | -0.50 | -1.30% | 0.26% | 2.1% |
| 40 | -0.79 | -0.47 | -1.24% | 0.26% | 2.0% |
| 60 | -0.79 | -0.47 | -1.24% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.14 | -0.15 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.79 | 1.42 | 1.74 | 1.34 | 1.77 | 1.40 |
| 2013 | -0.03 | -0.65 | -1.02 | -0.73 | -1.13 | -0.69 | -1.06 |
| 2014 | 0.08 | 1.23 | 0.84 | 1.51 | 1.11 | 1.20 | 0.82 |
| 2015 | -0.14 | -0.35 | -0.70 | -0.45 | -0.83 | -0.35 | -0.70 |
| 2016 | 0.22 | 0.07 | -0.28 | 0.08 | -0.29 | 0.10 | -0.25 |
| 2017 | -0.29 | -1.68 | -2.04 | -1.78 | -2.16 | -1.69 | -2.05 |
| 2018 | -0.56 | -1.67 | -2.01 | -1.53 | -1.89 | -1.60 | -1.94 |
| 2019 | 0.10 | -0.37 | -0.75 | -0.18 | -0.57 | -0.36 | -0.73 |
| 2020 | -0.89 | -2.58 | -2.86 | -2.90 | -3.17 | -2.60 | -2.87 |
| 2021 | -0.28 | 0.45 | 0.20 | 0.36 | 0.11 | 0.44 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.47

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.61% against -0.73%).
- Against the market: long side -0.75% a year (Sharpe -0.56), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 104%. Raw: long 7.10%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.01% | -0.01 | 0.31 |
| mid | 16% | -0.12% | -0.14 | 0.34 |
| high | 83% | -0.60% | -0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.084% | 11.5% | 2432 |
| DDS@2004-01-02 | DDS | 0.073% | -10.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.069% | -9.4% | 819 |
| MELI@2007-08-10 | MELI | -0.067% | 9.2% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.066% | 9.1% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.066% | -9.0% | 2016 |
| MPWR@2004-11-19 | MPWR | -0.061% | 8.4% | 2428 |
| FPL@2004-01-02 | NEE | 0.060% | -8.2% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.059% | -8.0% | 1630 |
| CDIS@2004-01-02 | HLX | 0.058% | -8.0% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00249 | 146.0% | -0.3641% | 5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 230.9% | -0.3554% | 4.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00135 | 168.1% | -0.2268% | 3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00080 | 199.7% | 0.1588% | -2.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00241 | -64.1% | 0.1548% | -2.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00196 | 72.5% | 0.1419% | -1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00127 | 110.5% | -0.1405% | 1.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00221 | 62.9% | -0.1392% | 1.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00241 | -57.8% | -0.1390% | 1.9% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00228 | 60.5% | -0.1381% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.68% against -0.81%).
- Against the market: long side -0.77% a year (Sharpe -0.57), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 95%. Raw: long 7.09%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.02% | 0.02 | 0.31 |
| mid | 19% | -0.16% | -0.18 | 0.34 |
| high | 82% | -0.67% | -0.72 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.085% | 10.4% | 2432 |
| DDS@2004-01-02 | DDS | 0.074% | -9.1% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.068% | 8.4% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.066% | -8.2% | 2016 |
| MELI@2007-08-10 | MELI | -0.066% | 8.1% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.061% | 7.6% | 2428 |
| FPL@2004-01-02 | NEE | 0.060% | -7.3% | 2517 |
| PAYC@2014-04-15 | PAYC | -0.058% | 7.1% | 1701 |
| CDIS@2004-01-02 | HLX | 0.055% | -6.8% | 1968 |
| FB@2012-05-18 | FB | -0.054% | 6.6% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 230.9% | -0.3561% | 4.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00236 | 146.0% | -0.3443% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1770% | 2.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00215 | 72.5% | 0.1559% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1487% | -1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00227 | -64.1% | 0.1455% | -1.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00127 | 110.5% | -0.1409% | 1.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00160 | 87.0% | 0.1393% | -1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00211 | 62.9% | -0.1329% | 1.6% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00217 | 60.5% | -0.1313% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.26 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **51,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
