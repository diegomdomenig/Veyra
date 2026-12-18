# r2_ps56_rev_gate_ac_lag__1530_w10

__1530 with rho_1 over the last 10 sessions.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.66 / 1.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.79 / 1.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.96 |
| IC t-stat (Newey-West, 10 lags) | 7.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 7.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.65 |
| Sharpe, net, traded one session later | -1.15 |
| Sharpe, net of the cost model ($100M) | -3.54 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 1.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.68 | 1.14 |
| residual Sharpe after momentum and reversal | 1.66 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.79 | 1.19 |
| rank IC x 100 | 0.56 | 0.56 |
| IC t-stat | 7.90 | 6.59 |
| P&L t-stat, gross, unsmoothed | 4.68 | 3.31 |
| Sharpe, gross, best-net half-life | 0.52 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.68 | **1.66** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.68 | 1.66 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.14 | 0.01 | -0.05 | 0.05 | 0.15 | -0.39 | -0.23 | -0.11 | -0.25 | 0.09 | 0.19 | 0.08 | 0.12 | -0.06 | 0.27 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.65 | 1.68 | -14.37% | 16.39% | 130.1% |
| 2 | -5.33 | 1.52 | -8.05% | 10.10% | 80.1% |
| 5 | -3.50 | 1.15 | -5.38% | 6.90% | 54.7% |
| 10 | -2.53 | 0.94 | -3.84% | 5.03% | 39.9% |
| 20 | -1.81 | 0.74 | -2.77% | 3.65% | 29.0% |
| 40 | -1.21 | 0.61 | -1.96% | 2.70% | 21.4% |
| 60 | -0.99 | 0.52 | -1.67% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.07 | 0.03 | -0.03 | -0.09 | -0.08 | -0.02 | -0.06 | -0.05 | -0.09 | -0.01 | 0.02 | 0.05 | -0.02 | -0.01 | -0.08 | 0.04 | 0.04 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.24 | -16.43 | 0.24 | -16.43 | 1.88 | 0.29 |
| 2013 | 0.54 | 2.23 | -15.31 | 2.23 | -15.31 | 0.28 | -1.86 |
| 2014 | 0.55 | 0.77 | -14.47 | 0.77 | -14.47 | -0.37 | -2.27 |
| 2015 | 0.85 | 3.64 | -9.77 | 3.64 | -9.77 | -0.35 | -1.88 |
| 2016 | 0.75 | 3.13 | -9.02 | 3.13 | -9.02 | 1.58 | -0.23 |
| 2017 | 0.70 | 1.87 | -15.68 | 1.87 | -15.68 | 0.62 | -1.28 |
| 2018 | 0.74 | 3.26 | -12.53 | 3.26 | -12.53 | 1.25 | -0.43 |
| 2019 | 0.66 | 2.29 | -13.17 | 2.29 | -13.17 | 0.57 | -1.23 |
| 2020 | 0.61 | 1.45 | -5.34 | 1.45 | -5.34 | 1.09 | 0.05 |
| 2021 | -0.02 | -0.35 | -11.08 | -0.35 | -11.08 | -0.83 | -1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.68

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.79 (return a year 2.30% against 2.27%).
- Against the market: long side 0.86% a year (Sharpe 1.14), short side 1.41% (Sharpe 1.84; positive = its names lagged the market); long share 38%. Raw: long 8.75%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.53% | 2.04 | 0.33 |
| mid | 19% | 0.43% | 0.55 | 0.34 |
| high | 14% | 0.31% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.033% | 1.4% | 2517 |
| AIMT@2015-08-06 |  | 0.028% | 1.2% | 930 |
| PRTA@2012-12-21 | PRTA | 0.028% | 1.2% | 1911 |
| SCHN@2004-01-02 | SCHN | 0.028% | 1.2% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.027% | 1.2% | 2517 |
| GME@2004-01-02 | GME | -0.027% | -1.2% | 2285 |
| CLVS@2011-11-16 | CLVS | -0.026% | -1.2% | 1913 |
| ATRO@2004-01-02 | ATRO | 0.025% | 1.1% | 1831 |
| APPN@2017-05-25 | APPN | 0.025% | 1.1% | 861 |
| TMSTw@2014-06-19 | TMST | 0.025% | 1.1% | 1174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00077 | 281.1% | -0.2160% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1817% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1722% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00084 | 199.7% | -0.1668% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00115 | 124.5% | 0.1427% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1387% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1254% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1189% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00100 | 112.4% | -0.1123% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1103% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.41 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **67,923**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
