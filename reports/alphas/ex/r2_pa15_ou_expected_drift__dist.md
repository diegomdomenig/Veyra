# r2_pa15_ou_expected_drift__dist

Control: (m - X) / sigma_e on the same names: the expected drift with one speed for every name.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.46 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.67 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.38 | 1.07 |
| residual Sharpe after momentum and reversal | 1.08 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.15 |
| rank IC x 100 | 0.26 | 0.25 |
| IC t-stat | 3.65 | 3.33 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.75 |
| Sharpe, gross, best-net half-life | 1.00 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.38 | **1.08** | 0.05 | 0.26 | 0.42 |
| unsmoothed (h0) | 1.38 | 1.08 | 0.05 | 0.26 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | 0.09 | -0.05 | 0.01 | 0.22 | 0.04 | -0.19 | 0.14 | -0.19 | -0.03 | -0.03 | -0.03 | -0.08 | 0.03 | 0.12 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 1.38 | -2.60% | 4.51% | 35.8% |
| 2 | -0.41 | 1.19 | -0.57% | 1.97% | 15.6% |
| 5 | -0.06 | 1.14 | -0.07% | 1.35% | 10.7% |
| 10 | 0.24 | 1.20 | 0.32% | 1.06% | 8.4% |
| 20 | 0.27 | 1.08 | 0.37% | 0.84% | 6.7% |
| 40 | 0.35 | 1.03 | 0.48% | 0.68% | 5.4% |
| 60 | 0.38 | 1.00 | 0.52% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.25 | 0.25 | 0.21 | 0.22 | 0.19 | 0.16 | 0.16 | 0.15 | 0.14 | 0.11 | 0.08 | 0.08 | 0.08 | 0.10 | 0.11 | 0.08 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 3.27 | -1.76 | 3.27 | -1.76 | 1.86 | 1.04 |
| 2013 | 0.11 | 1.24 | -4.34 | 1.24 | -4.34 | 0.96 | -0.00 |
| 2014 | 0.28 | 1.52 | -2.94 | 1.52 | -2.94 | 1.85 | 1.08 |
| 2015 | 0.42 | 1.81 | -2.61 | 1.81 | -2.61 | 0.70 | 0.02 |
| 2016 | 0.27 | 0.14 | -4.00 | 0.14 | -4.00 | 1.04 | 0.34 |
| 2017 | 0.05 | -0.49 | -4.94 | -0.49 | -4.94 | 0.18 | -0.59 |
| 2018 | 0.15 | 1.60 | -2.99 | 1.60 | -2.99 | 0.52 | -0.22 |
| 2019 | 0.06 | 0.38 | -3.14 | 0.38 | -3.14 | 0.42 | -0.25 |
| 2020 | 0.26 | 2.24 | 0.78 | 2.24 | 0.78 | 0.92 | 0.56 |
| 2021 | 0.56 | 2.40 | -0.29 | 2.40 | -0.29 | 2.04 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.38

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.26% against 2.16%).
- Against the market: long side 0.91% a year (Sharpe 1.13), short side 1.25% (Sharpe 1.38; positive = its names lagged the market); long share 42%. Raw: long 8.79%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.54% | 0.71 | 0.33 |
| mid | 43% | 0.93% | 1.07 | 0.33 |
| high | 32% | 0.69% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.029% | -1.3% | 2141 |
| CLB@2004-01-02 | CLB | -0.029% | -1.3% | 2406 |
| CAKE@2004-01-02 | CAKE | 0.028% | 1.3% | 2479 |
| MOH@2004-01-02 | MOH | 0.027% | 1.3% | 2401 |
| MSTR@2004-01-02 | MSTR | 0.027% | 1.2% | 2398 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.2% | 704 |
| FARO@2004-01-02 | FARO | 0.024% | 1.1% | 2441 |
| INSM@2004-01-02 | INSM | 0.024% | 1.1% | 1928 |
| DOMO@2018-06-29 | DOMO | -0.024% | -1.1% | 549 |
| OKE@2004-01-02 | OKE | -0.024% | -1.1% | 2317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1395% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1244% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00109 | 109.7% | -0.1191% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00082 | 145.0% | 0.1185% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00102 | 112.4% | 0.1151% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1123% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1059% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00125 | 81.1% | -0.1012% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00111 | -87.3% | -0.0967% | -0.4% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00108 | 88.3% | 0.0957% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.37 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **27,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
