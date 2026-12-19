# r2_fq86_fscore__big

The F-score in the 1,000 largest names by previous-close market cap only (complement of variant c).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.18 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1087% / 11% / 389% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 4.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | -0.13 |
| residual Sharpe after momentum and reversal | -0.18 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.06 |
| rank IC x 100 | 0.25 | 0.26 |
| IC t-stat | 4.61 | 3.83 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.40 |
| Sharpe, gross, best-net half-life | -0.16 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.49 |
| best-net half-life | 60 | 2 |
| style R² | 0.17 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **-0.18** | 0.10 | -0.00 | 0.08 |
| unsmoothed (h0) | -0.08 | -0.18 | 0.10 | -0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | -0.20 | 0.05 | 0.02 | -0.18 | 0.13 | 0.06 | 0.07 | 0.16 | -0.01 | -0.01 | 0.23 | 0.01 | 0.08 | 0.17 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.08 | -0.97% | 0.61% | 4.8% |
| 2 | -0.55 | -0.12 | -0.85% | 0.42% | 3.3% |
| 5 | -0.57 | -0.17 | -0.88% | 0.36% | 2.9% |
| 10 | -0.60 | -0.23 | -0.92% | 0.33% | 2.6% |
| 20 | -0.62 | -0.26 | -0.94% | 0.30% | 2.3% |
| 40 | -0.57 | -0.22 | -0.85% | 0.27% | 2.1% |
| 60 | -0.50 | -0.16 | -0.74% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.22 | 0.23 | 0.23 | 0.22 | 0.21 | 0.20 | 0.20 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.50 | -1.22 | -0.50 | -1.22 | -0.93 | -1.35 |
| 2013 | -0.03 | -1.97 | -2.67 | -1.97 | -2.67 | -1.45 | -1.86 |
| 2014 | 0.37 | 0.86 | 0.14 | 0.86 | 0.14 | 0.46 | 0.03 |
| 2015 | 0.38 | 0.75 | 0.12 | 0.75 | 0.12 | 0.67 | 0.30 |
| 2016 | 0.11 | -0.37 | -0.99 | -0.37 | -0.99 | -0.75 | -1.13 |
| 2017 | 0.55 | 1.42 | 0.74 | 1.42 | 0.74 | 0.40 | -0.01 |
| 2018 | 0.24 | -0.47 | -1.13 | -0.47 | -1.13 | -0.77 | -1.16 |
| 2019 | -0.15 | -1.37 | -1.99 | -1.37 | -1.99 | -1.70 | -2.08 |
| 2020 | 0.13 | -1.31 | -1.74 | -1.31 | -1.74 | -0.45 | -0.77 |
| 2021 | 0.71 | 1.65 | 1.27 | 1.65 | 1.27 | 1.54 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: 1087% of the gross P&L (11% of the absolute contributions); top 10 names: 389%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against -0.12%).
- Against the market: long side -0.06% a year (Sharpe -0.02), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 48%. Raw: long 7.83%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | 0.02% | 0.08 | 0.03 |
| mid | -149% | 0.18% | 0.20 | 0.33 |
| high | 264% | -0.31% | -0.26 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.079% | 66.9% | 2507 |
| REGN@2004-01-02 | REGN | -0.060% | 50.7% | 2516 |
| ALNY@2004-05-28 | ALNY | -0.059% | 50.3% | 2140 |
| W@2014-10-02 | W | -0.056% | 48.0% | 1543 |
| MELI@2007-08-10 | MELI | -0.054% | 45.7% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.051% | 43.2% | 855 |
| MRVL@2004-01-02 | MRVL | -0.050% | 42.7% | 2366 |
| MU@2004-01-02 | MU | -0.049% | 41.5% | 2517 |
| MDB@2017-10-19 | MDB | -0.047% | 40.2% | 772 |
| TDSC@2004-01-02 | DDD | 0.047% | -39.9% | 707 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00230 | 95.2% | -0.2187% | 18.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00158 | 112.2% | -0.1776% | 15.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00302 | 55.4% | 0.1674% | -14.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00163 | -89.9% | 0.1462% | -12.4% | yes |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00248 | 56.9% | -0.1414% | 12.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00196 | -72.0% | 0.1411% | -12.0% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00250 | 55.5% | -0.1384% | 11.8% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.00293 | -42.5% | -0.1245% | 10.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00235 | -51.5% | -0.1208% | 10.3% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00209 | 55.9% | -0.1167% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.28 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **82,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
