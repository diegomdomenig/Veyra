# r2_in25_sell_abnormal_breadth__w21_small

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 21 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.42 / 1.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 62% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.66 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 1.16 |
| residual Sharpe after momentum and reversal | 1.42 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 1.09 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.37 | 1.08 |
| P&L t-stat, gross, unsmoothed | 3.66 | 3.62 |
| Sharpe, gross, best-net half-life | 0.70 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.27 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.42** | -0.12 | -0.01 | 0.12 |
| unsmoothed (h0) | 1.18 | 1.42 | -0.12 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.18 | 0.05 | 0.02 | -0.05 | -0.48 | 0.05 | -0.19 | -0.05 | 0.20 | 0.24 | 0.23 | 0.16 | -0.18 | 0.27 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 1.18 | -0.66% | 2.27% | 18.0% |
| 2 | -0.20 | 0.89 | -0.33% | 1.50% | 11.9% |
| 5 | -0.07 | 0.82 | -0.12% | 1.16% | 9.2% |
| 10 | 0.08 | 0.79 | 0.12% | 0.90% | 7.1% |
| 20 | 0.15 | 0.70 | 0.26% | 0.68% | 5.4% |
| 40 | 0.09 | 0.51 | 0.16% | 0.52% | 4.1% |
| 60 | 0.01 | 0.38 | 0.02% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.11 | 0.05 | 0.04 | 0.07 | 0.09 | 0.06 | 0.05 | 0.09 | 0.09 | 0.12 | 0.12 | 0.12 | 0.12 | 0.10 | 0.11 | 0.13 | 0.16 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.92 | -0.89 | 0.92 | -0.89 | 0.50 | -0.16 |
| 2013 | -0.10 | -0.63 | -2.70 | -0.63 | -2.70 | 0.46 | -0.23 |
| 2014 | 0.25 | 0.84 | -1.14 | 0.84 | -1.14 | 0.66 | -0.09 |
| 2015 | 0.28 | 0.89 | -0.72 | 0.89 | -0.72 | -0.61 | -1.09 |
| 2016 | -0.03 | 2.53 | 0.83 | 2.53 | 0.83 | 2.71 | 2.16 |
| 2017 | 0.17 | 0.18 | -1.61 | 0.18 | -1.61 | 0.43 | -0.15 |
| 2018 | -0.25 | 0.21 | -1.43 | 0.21 | -1.43 | 0.38 | -0.20 |
| 2019 | 0.50 | 3.25 | 1.65 | 3.25 | 1.65 | 2.39 | 1.81 |
| 2020 | -0.12 | 0.09 | -0.97 | 0.09 | -0.97 | -0.79 | -1.17 |
| 2021 | 0.16 | 3.67 | 2.11 | 3.67 | 2.11 | 2.12 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 124% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.69% against 1.86%).
- Against the market: long side 1.13% a year (Sharpe 0.46), short side 0.74% (Sharpe 0.35; positive = its names lagged the market); long share 60%. Raw: long 8.99%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.38% | 1.04 | 0.66 |
| mid | 26% | 0.48% | 0.45 | 0.34 |
| high | -0% | -0.00% | -0.35 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CASH@2005-01-12 | CASH | -0.068% | -3.6% | 1257 |
| UFPI@2004-01-02 | UFPI | 0.058% | 3.1% | 2517 |
| BPFH@2004-01-02 |  | 0.054% | 2.9% | 2411 |
| LPSN@2004-01-02 | LPSN | 0.052% | 2.8% | 2211 |
| RSC@2004-01-02 | REX | 0.052% | 2.8% | 1614 |
| GPRE@2006-03-15 | GPRE | -0.052% | -2.8% | 1584 |
| MXWL@2004-01-02 | MXWL | -0.052% | -2.8% | 901 |
| GPI@2004-01-02 | GPI | 0.051% | 2.8% | 2306 |
| AERI@2013-10-25 | AERI | -0.049% | -2.6% | 1357 |
| HOMB@2006-06-23 | HOMB | 0.049% | 2.6% | 2474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00234 | 151.2% | 0.3545% | 1.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00461 | -75.5% | 0.3480% | 1.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00466 | 72.5% | 0.3380% | 1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00275 | 114.4% | 0.3145% | 1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00229 | 112.4% | 0.2573% | 1.4% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.00602 | 37.7% | -0.2269% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00231 | -87.3% | 0.2016% | 1.1% | yes |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.00412 | -47.8% | -0.1969% | -1.1% |  |
| 2020-10-29 | CASH@2005-01-12 | CASH | -0.00773 | 25.4% | -0.1964% | -1.1% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.00612 | 31.6% | -0.1932% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.05 | -2.19 |

## Trials

Trials in this window, every evaluation counted: **54,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
