# r2_fq86_fscore__cont_big

__cont in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -167% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 6.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 6.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.11 |
| residual Sharpe after momentum and reversal | 0.23 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.18 |
| rank IC x 100 | 0.37 | 0.39 |
| IC t-stat | 6.04 | 5.43 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.34 |
| Sharpe, gross, best-net half-life | 0.26 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.22 |
| best-net half-life | 60 | 0 |
| style R² | 0.20 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.23** | 0.16 | -0.02 | 0.18 |
| unsmoothed (h0) | 0.33 | 0.23 | 0.16 | -0.02 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | -0.06 | 0.07 | -0.01 | -0.13 | 0.27 | 0.11 | 0.18 | 0.13 | -0.13 | -0.21 | 0.08 | -0.20 | 0.17 | 0.20 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.33 | -0.26% | 0.57% | 4.6% |
| 2 | -0.11 | 0.25 | -0.19% | 0.38% | 3.0% |
| 5 | -0.16 | 0.18 | -0.27% | 0.33% | 2.6% |
| 10 | -0.20 | 0.12 | -0.34% | 0.30% | 2.4% |
| 20 | -0.20 | 0.11 | -0.33% | 0.27% | 2.2% |
| 40 | -0.12 | 0.18 | -0.20% | 0.25% | 2.0% |
| 60 | -0.04 | 0.26 | -0.07% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.35 | 0.33 | 0.32 | 0.31 | 0.31 | 0.30 | 0.29 | 0.28 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -0.58 | -1.13 | -0.58 | -1.13 | -1.52 | -1.84 |
| 2013 | -0.01 | -2.05 | -2.71 | -2.05 | -2.71 | -2.21 | -2.63 |
| 2014 | 0.45 | 1.10 | 0.47 | 1.10 | 0.47 | 0.27 | -0.14 |
| 2015 | 0.48 | 0.66 | 0.13 | 0.66 | 0.13 | 0.53 | 0.20 |
| 2016 | 0.06 | -0.48 | -1.01 | -0.48 | -1.01 | -0.42 | -0.75 |
| 2017 | 0.84 | 2.30 | 1.77 | 2.30 | 1.77 | 1.70 | 1.34 |
| 2018 | 0.60 | 1.30 | 0.81 | 1.30 | 0.81 | 0.91 | 0.60 |
| 2019 | -0.04 | -1.79 | -2.35 | -1.79 | -2.35 | -1.75 | -2.09 |
| 2020 | 0.25 | -0.43 | -0.81 | -0.43 | -0.81 | 1.13 | 0.88 |
| 2021 | 0.80 | 2.22 | 1.87 | 2.22 | 1.87 | 1.89 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -167% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.69% against 0.57%).
- Against the market: long side 0.27% a year (Sharpe 0.10), short side 0.29% (Sharpe 0.13; positive = its names lagged the market); long share 48%. Raw: long 8.15%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.16% | 0.70 | 0.03 |
| mid | 55% | 0.31% | 0.35 | 0.33 |
| high | 17% | 0.10% | 0.07 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.093% | -16.4% | 2507 |
| DPZ@2004-07-13 | DPZ | 0.068% | 11.9% | 2475 |
| ALNY@2004-05-28 | ALNY | -0.066% | -11.7% | 2140 |
| NVDA@2004-01-02 | NVDA | 0.064% | 11.3% | 2517 |
| INTU@2004-01-02 | INTU | 0.059% | 10.5% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.058% | 10.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.058% | 10.3% | 2420 |
| FLT@2010-12-15 | FLT | -0.057% | -10.0% | 2413 |
| ENPH@2012-03-30 | ENPH | 0.056% | 9.9% | 566 |
| CREE@2004-01-02 | WOLF | -0.056% | -9.8% | 2277 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00238 | 95.2% | -0.2268% | -4.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00184 | 112.2% | -0.2063% | -3.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00223 | -89.9% | 0.2007% | 3.5% | yes |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00176 | 108.3% | -0.1905% | -3.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00242 | -72.0% | 0.1739% | 3.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00283 | -52.5% | -0.1486% | -2.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00218 | 66.3% | 0.1444% | 2.5% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00294 | -48.7% | -0.1431% | -2.5% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00306 | 42.4% | 0.1300% | 2.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00234 | 55.4% | 0.1296% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.36 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **84,149**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
