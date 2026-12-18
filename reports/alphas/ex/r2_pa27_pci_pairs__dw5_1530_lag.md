# r2_pa27_pci_pairs__dw5_1530_lag

__dw5_1530 served by the previous rebuild's pairs and hedge (every spread value out of sample).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.48** |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.36 / 1.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.56 / 1.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.87 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / 0.98% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.48 | 1.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.48 | 1.32 |
| residual Sharpe after momentum and reversal | 1.36 | 1.27 |
| Sharpe, gross, returns clipped at ±30% | 1.56 | 1.38 |
| rank IC x 100 | 0.38 | 0.37 |
| IC t-stat | 3.44 | 3.08 |
| P&L t-stat, gross, unsmoothed | 3.94 | 3.64 |
| Sharpe, gross, best-net half-life | 1.27 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.41 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.48 | **1.36** | 0.00 | 0.48 | 0.58 |
| unsmoothed (h0) | 1.48 | 1.36 | 0.00 | 0.48 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | -0.02 | -0.08 | 0.06 | 0.19 | -0.44 | -0.44 | -0.12 | -0.31 | 0.23 | 0.29 | 0.19 | 0.20 | -0.09 | 0.50 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 1.48 | -4.36% | 7.56% | 60.0% |
| 2 | -0.65 | 1.41 | -1.43% | 4.30% | 34.1% |
| 5 | -0.16 | 1.45 | -0.33% | 3.13% | 24.8% |
| 10 | 0.12 | 1.39 | 0.24% | 2.41% | 19.2% |
| 20 | 0.34 | 1.27 | 0.75% | 1.79% | 14.2% |
| 40 | 0.25 | 0.91 | 0.58% | 1.33% | 10.5% |
| 60 | 0.16 | 0.72 | 0.40% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.06 | 0.09 | 0.07 | 0.02 | -0.07 | -0.09 | -0.01 | 0.01 | 0.02 | 0.09 | 0.10 | 0.07 | 0.03 | 0.07 | 0.10 | 0.06 | -0.03 | -0.09 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 3.23 | -2.42 | 3.23 | -2.42 | 2.65 | 1.73 |
| 2013 | 0.57 | 3.68 | -3.92 | 3.68 | -3.92 | 2.13 | 0.45 |
| 2014 | 0.31 | 0.72 | -5.24 | 0.72 | -5.24 | -0.14 | -1.47 |
| 2015 | 0.41 | 2.11 | -3.59 | 2.11 | -3.59 | -0.48 | -1.60 |
| 2016 | 0.24 | 1.15 | -3.98 | 1.15 | -3.98 | 2.68 | 1.43 |
| 2017 | 0.73 | 3.24 | -3.59 | 3.24 | -3.59 | 1.03 | -0.30 |
| 2018 | 0.01 | 1.18 | -4.74 | 1.18 | -4.74 | -0.75 | -1.99 |
| 2019 | -0.11 | -0.05 | -5.26 | -0.05 | -5.26 | 1.53 | 0.47 |
| 2020 | 0.92 | 2.47 | 1.05 | 2.47 | 1.05 | 2.17 | 1.68 |
| 2021 | 0.02 | 0.54 | -2.14 | 0.54 | -2.14 | 1.56 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.48

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.56 (return a year 3.44% against 3.45%).
- Against the market: long side 1.99% a year (Sharpe 1.14), short side 1.46% (Sharpe 0.92; positive = its names lagged the market); long share 58%. Raw: long 9.87%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.62% | 1.58 | 0.28 |
| mid | 22% | 0.77% | 0.66 | 0.33 |
| high | 31% | 1.06% | 1.04 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.066% | -1.9% | 1105 |
| GCO@2004-01-02 | GCO | 0.051% | 1.5% | 2265 |
| MTW@2004-01-02 | MTW | 0.040% | 1.1% | 2327 |
| MTDR@2012-02-02 | MTDR | -0.038% | -1.1% | 1904 |
| TTD@2016-09-21 | TTD | 0.037% | 1.1% | 921 |
| CIEN@2004-01-02 | CIEN | 0.035% | 1.0% | 2202 |
| PBCT@2007-05-14 | PBCT | 0.035% | 1.0% | 2517 |
| PCG@2004-01-02 | PCG | -0.034% | -1.0% | 1974 |
| NAV@2004-01-02 | NAV | 0.034% | 1.0% | 1836 |
| CAKE@2004-01-02 | CAKE | 0.034% | 1.0% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00184 | 146.0% | 0.2686% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00191 | 119.6% | 0.2290% | 0.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00236 | 91.1% | -0.2148% | -0.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00281 | 73.1% | 0.2053% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1904% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00211 | 74.6% | -0.1578% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00144 | 108.0% | 0.1556% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00121 | 124.5% | 0.1510% | 0.4% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00214 | 70.0% | -0.1500% | -0.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00193 | 72.0% | 0.1393% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.27 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **69,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
