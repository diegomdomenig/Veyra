# r2_pa15_ou_expected_drift__kmed_exj

__kmed, no position for 5 sessions after a JUMP day (gated).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 1.07% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.93 |
| residual Sharpe after momentum and reversal | 1.19 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.95 |
| rank IC x 100 | 0.04 | -0.00 |
| IC t-stat | 0.32 | -0.04 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.65 |
| Sharpe, gross, best-net half-life | 0.99 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.32 |
| best-net half-life | 5 | 5 |
| style R² | 0.51 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.19** | -0.17 | 0.45 | 0.52 |
| unsmoothed (h0) | 1.22 | 1.19 | -0.17 | 0.45 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | -0.02 | -0.12 | 0.08 | 0.27 | -0.42 | -0.39 | -0.08 | -0.33 | 0.19 | 0.28 | 0.20 | 0.19 | -0.08 | 0.51 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 1.22 | -0.79% | 3.67% | 29.1% |
| 2 | 0.36 | 1.15 | 0.87% | 1.68% | 13.3% |
| 5 | 0.41 | 0.99 | 0.97% | 1.15% | 9.1% |
| 10 | 0.32 | 0.78 | 0.80% | 0.88% | 7.0% |
| 20 | 0.18 | 0.53 | 0.48% | 0.69% | 5.5% |
| 40 | 0.02 | 0.29 | 0.07% | 0.55% | 4.4% |
| 60 | -0.06 | 0.17 | -0.20% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.05 | 0.01 | -0.02 | -0.01 | -0.04 | -0.06 | -0.09 | -0.08 | -0.09 | -0.15 | -0.13 | -0.14 | -0.17 | -0.17 | -0.19 | -0.22 | -0.22 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.96 | 0.71 | 2.96 | 0.71 | 2.56 | 1.80 |
| 2013 | 0.10 | 1.00 | -1.94 | 1.00 | -1.94 | 0.06 | -0.92 |
| 2014 | 0.11 | 0.14 | -2.40 | 0.14 | -2.40 | 0.27 | -0.64 |
| 2015 | -0.50 | -0.57 | -2.74 | -0.57 | -2.74 | -1.14 | -1.90 |
| 2016 | 0.44 | 2.16 | -0.06 | 2.16 | -0.06 | 2.73 | 1.94 |
| 2017 | 0.06 | 0.45 | -2.21 | 0.45 | -2.21 | 0.11 | -0.77 |
| 2018 | -0.47 | 0.20 | -2.11 | 0.20 | -2.11 | -0.75 | -1.52 |
| 2019 | -0.05 | 0.63 | -1.47 | 0.63 | -1.47 | 1.44 | 0.71 |
| 2020 | 0.15 | 2.27 | 1.57 | 2.27 | 1.57 | 1.83 | 1.55 |
| 2021 | 0.11 | 2.26 | 0.78 | 2.26 | 0.78 | 1.88 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.19% against 3.13%).
- Against the market: long side 1.56% a year (Sharpe 1.18), short side 1.57% (Sharpe 1.15; positive = its names lagged the market); long share 50%. Raw: long 9.44%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.83% | 0.83 | 0.33 |
| mid | 40% | 1.26% | 1.20 | 0.33 |
| high | 33% | 1.04% | 0.86 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.034% | 1.1% | 2349 |
| TGI@2004-01-02 | TGI | 0.032% | 1.0% | 2349 |
| INSM@2004-01-02 | INSM | 0.031% | 1.0% | 1884 |
| MGNX@2013-10-10 | MGNX | 0.030% | 0.9% | 1337 |
| SM@2004-01-02 | SM | -0.027% | -0.8% | 2120 |
| WLL@2004-01-02 | WLL | -0.026% | -0.8% | 1734 |
| TRUP@2014-07-18 | TRUP | -0.026% | -0.8% | 801 |
| GKOS@2015-06-25 | GKOS | 0.026% | 0.8% | 1210 |
| BOOT@2014-10-30 | BOOT | -0.025% | -0.8% | 1270 |
| LL@2007-11-09 | LL | 0.025% | 0.8% | 1888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00128 | 170.8% | 0.2183% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1809% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 130.4% | 0.1429% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00127 | 109.7% | 0.1398% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1173% | -0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1125% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00116 | 95.1% | -0.1106% | -0.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00124 | 88.3% | 0.1097% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1026% | 0.3% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00175 | 55.7% | -0.0972% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.05 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **30,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
