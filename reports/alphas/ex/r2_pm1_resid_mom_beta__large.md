# r2_pm1_resid_mom_beta__large

Main, only the more liquid half of the universe.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 13% / 25% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0112 / 5.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.57% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 1.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.17 |
| residual Sharpe after momentum and reversal | 0.47 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.16 |
| rank IC x 100 | 0.67 | 0.66 |
| IC t-stat | 4.85 | 3.72 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.54 |
| Sharpe, gross, best-net half-life | 0.46 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.87 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.47** | 1.03 | 0.00 | 0.91 |
| unsmoothed (h0) | 0.50 | 0.47 | 1.03 | 0.00 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.18 | 0.02 | -0.05 | -0.02 | 0.91 | -0.01 | 0.40 | 0.16 | -0.36 | -0.36 | -0.31 | -0.28 | 0.30 | 0.87 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.50 | 0.93% | 1.29% | 10.2% |
| 2 | 0.31 | 0.49 | 1.50% | 0.64% | 5.0% |
| 5 | 0.33 | 0.48 | 1.58% | 0.47% | 3.8% |
| 10 | 0.33 | 0.46 | 1.57% | 0.39% | 3.1% |
| 20 | 0.32 | 0.45 | 1.52% | 0.34% | 2.7% |
| 40 | 0.32 | 0.44 | 1.46% | 0.31% | 2.4% |
| 60 | 0.32 | 0.44 | 1.46% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.68 | 0.67 | 0.67 | 0.67 | 0.66 | 0.65 | 0.64 | 0.64 | 0.63 | 0.64 | 0.62 | 0.60 | 0.59 | 0.60 | 0.59 | 0.59 | 0.58 | 0.58 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 0.77 | 0.38 | 0.77 | 0.38 | 0.77 | 0.60 |
| 2013 | 0.62 | 1.01 | 0.52 | 1.01 | 0.52 | 0.93 | 0.73 |
| 2014 | 0.50 | 0.79 | 0.31 | 0.79 | 0.31 | 0.40 | 0.19 |
| 2015 | 1.62 | 1.47 | 1.21 | 1.47 | 1.21 | 1.47 | 1.35 |
| 2016 | -0.10 | -0.93 | -1.31 | -0.93 | -1.31 | -0.99 | -1.15 |
| 2017 | 0.79 | 1.02 | 0.61 | 1.02 | 0.61 | 0.84 | 0.67 |
| 2018 | 0.76 | 0.65 | 0.30 | 0.65 | 0.30 | 0.54 | 0.39 |
| 2019 | 0.11 | -0.38 | -0.68 | -0.38 | -0.68 | -0.42 | -0.55 |
| 2020 | 1.07 | 0.46 | 0.26 | 0.46 | 0.26 | 0.54 | 0.45 |
| 2021 | 0.71 | 0.66 | 0.34 | 0.66 | 0.34 | 0.74 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -55% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.38% against 2.46%).
- Against the market: long side 1.27% a year (Sharpe 0.36), short side 1.19% (Sharpe 0.48; positive = its names lagged the market); long share 52%. Raw: long 9.13%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 35% | 0.86% | 0.45 | 0.34 |
| high | 65% | 1.60% | 0.46 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.076% | 3.1% | 2517 |
| ARIA@2004-01-02 |  | 0.069% | 2.8% | 1119 |
| SHOP@2015-05-21 | SHOP | 0.066% | 2.7% | 1358 |
| LL@2007-11-09 | LL | 0.065% | 2.6% | 1027 |
| ENPH@2012-03-30 | ENPH | 0.064% | 2.6% | 653 |
| STNE@2018-10-25 | STNE | 0.058% | 2.4% | 544 |
| INHX@2004-06-04 |  | 0.054% | 2.2% | 39 |
| TCK@2006-06-29 | TECK | 0.053% | 2.2% | 2432 |
| CCw@2015-06-19 | CC | 0.053% | 2.2% | 1023 |
| TSLA@2010-06-29 | TSLA | 0.050% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00352 | 140.1% | 0.4929% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00189 | 199.7% | 0.3772% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00096 | 295.4% | -0.2827% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00289 | 97.6% | -0.2819% | -1.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00358 | 69.2% | 0.2479% | 1.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00306 | 72.9% | 0.2227% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00310 | 70.5% | 0.2185% | 0.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00269 | 76.2% | -0.2051% | -0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00203 | 98.0% | 0.1990% | 0.8% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.00486 | 37.3% | -0.1814% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.64 | 1.18 |

## Trials

Trials in this window, every evaluation counted: **7,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
