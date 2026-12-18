# r2_pm6_id_mom_term__m12_7

T-stat of the industry-relative intraday return over months 12-7.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.05 |
| residual Sharpe after momentum and reversal | 0.35 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.24 |
| rank IC x 100 | 0.46 | 0.53 |
| IC t-stat | 3.81 | 2.98 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.14 |
| Sharpe, gross, best-net half-life | 0.52 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.35** | 0.38 | 0.01 | 0.46 |
| unsmoothed (h0) | 0.38 | 0.09 | 0.43 | 0.03 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | -0.00 | 0.04 | -0.03 | -0.13 | 0.66 | -0.01 | 0.45 | 0.05 | -0.28 | -0.32 | -0.12 | -0.24 | 0.20 | 0.55 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.38 | -0.84% | 1.59% | 12.6% |
| 2 | -0.01 | 0.36 | -0.02% | 0.73% | 5.8% |
| 5 | 0.10 | 0.39 | 0.25% | 0.53% | 4.2% |
| 10 | 0.16 | 0.42 | 0.41% | 0.43% | 3.4% |
| 20 | 0.20 | 0.44 | 0.51% | 0.37% | 2.9% |
| 40 | 0.26 | 0.49 | 0.65% | 0.33% | 2.6% |
| 60 | 0.30 | 0.52 | 0.77% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.45 | 0.46 | 0.47 | 0.49 | 0.49 | 0.50 | 0.49 | 0.49 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 1.71 | 1.43 | 1.60 | 0.69 | 1.71 | 1.43 |
| 2013 | 0.31 | 1.53 | 1.22 | 1.36 | 0.19 | 1.53 | 1.22 |
| 2014 | 0.30 | 0.60 | 0.25 | 0.31 | -0.75 | 0.60 | 0.25 |
| 2015 | 1.20 | 1.43 | 1.23 | 1.57 | 0.98 | 1.43 | 1.23 |
| 2016 | -0.19 | -0.58 | -0.79 | -0.77 | -1.52 | -0.58 | -0.79 |
| 2017 | 0.49 | 1.09 | 0.82 | 1.15 | 0.26 | 1.09 | 0.82 |
| 2018 | 0.70 | 0.77 | 0.53 | 0.81 | 0.03 | 0.77 | 0.53 |
| 2019 | 0.04 | -0.62 | -0.81 | -0.81 | -1.49 | -0.62 | -0.81 |
| 2020 | 0.30 | 0.41 | 0.19 | -0.76 | -1.24 | 0.41 | 0.19 |
| 2021 | 0.72 | 0.18 | 0.01 | 0.74 | 0.16 | 0.18 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -69% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.42% against 1.34%).
- Against the market: long side 0.60% a year (Sharpe 0.41), short side 0.73% (Sharpe 0.54; positive = its names lagged the market); long share 45%. Raw: long 8.46%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.76% | 0.73 | 0.34 |
| mid | 39% | 0.52% | 0.41 | 0.34 |
| high | 5% | 0.06% | 0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.053% | -3.9% | 525 |
| AMC@2013-12-18 | AMC | -0.045% | -3.4% | 1491 |
| EHTH@2006-10-13 | EHTH | 0.038% | 2.8% | 1824 |
| LPSN@2004-01-02 | LPSN | 0.036% | 2.7% | 2517 |
| WLT@2004-01-02 | WLT | 0.036% | 2.7% | 670 |
| APPY@2007-08-28 | RIOT | -0.034% | -2.5% | 439 |
| ZONA@2004-01-02 | RPRX | 0.033% | 2.5% | 674 |
| FSLR@2006-11-17 | FSLR | -0.033% | -2.5% | 2517 |
| FTCH@2018-09-21 | FTCH | -0.032% | -2.4% | 568 |
| FLGT@2016-09-29 | FLGT | 0.031% | 2.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00211 | 145.0% | 0.3065% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2651% | -2.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00281 | 85.8% | -0.2414% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00213 | 95.2% | -0.2032% | -1.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00237 | 74.3% | -0.1758% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1683% | -1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00133 | 109.7% | 0.1459% | 1.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00180 | 76.3% | 0.1376% | 1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00152 | 87.3% | 0.1329% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00087 | 146.0% | -0.1277% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -103% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.02% against 1.00%).
- Against the market: long side 0.47% a year (Sharpe 0.34), short side 0.51% (Sharpe 0.37; positive = its names lagged the market); long share 48%. Raw: long 8.35%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.51% | 0.47 | 0.34 |
| mid | 60% | 0.60% | 0.50 | 0.34 |
| high | -12% | -0.12% | -0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.045% | -4.5% | 525 |
| LPSN@2004-01-02 | LPSN | 0.041% | 4.1% | 2517 |
| AMC@2013-12-18 | AMC | -0.035% | -3.5% | 1491 |
| WLT@2004-01-02 | WLT | 0.033% | 3.3% | 670 |
| GME@2004-01-02 | GME | -0.030% | -3.0% | 2285 |
| TGH@2007-10-10 | TGH | 0.030% | 3.0% | 2517 |
| NAV@2004-01-02 |  | 0.029% | 2.9% | 2411 |
| AVII@2004-01-02 | SRPT | -0.028% | -2.8% | 2328 |
| FSLR@2006-11-17 | FSLR | -0.027% | -2.7% | 2517 |
| INFN@2007-06-07 | INFN | -0.026% | -2.6% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2223% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1950% | 2.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00183 | 85.8% | -0.1574% | -1.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00168 | 74.3% | -0.1251% | -1.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00160 | -75.5% | 0.1211% | 1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00145 | 83.0% | -0.1207% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00113 | 103.9% | -0.1172% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00079 | 146.0% | -0.1154% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00095 | 120.1% | 0.1139% | 1.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00149 | 76.3% | 0.1139% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.47 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **4,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
