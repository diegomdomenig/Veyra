# r2_in25_sell_abnormal_breadth__z

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 63 sessions, z-scored.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 14% / -51% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.60 |
| residual Sharpe after momentum and reversal | 1.15 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.60 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -1.03 | -1.00 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.97 |
| Sharpe, gross, best-net half-life | 0.34 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.03 |
| best-net half-life | 5 | 5 |
| style R² | 0.54 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **1.15** | -0.27 | 0.01 | 0.55 |
| unsmoothed (h0) | 0.51 | 1.15 | -0.27 | 0.01 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.12 | -0.19 | 0.02 | 0.04 | 0.01 | -0.70 | -0.03 | -0.28 | -0.16 | 0.28 | 0.28 | 0.25 | 0.22 | -0.25 | 0.54 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.51 | -0.38% | 0.96% | 7.6% |
| 2 | -0.16 | 0.39 | -0.26% | 0.65% | 5.2% |
| 5 | -0.13 | 0.34 | -0.22% | 0.54% | 4.3% |
| 10 | -0.15 | 0.27 | -0.26% | 0.47% | 3.7% |
| 20 | -0.18 | 0.18 | -0.33% | 0.41% | 3.2% |
| 40 | -0.19 | 0.13 | -0.36% | 0.35% | 2.8% |
| 60 | -0.18 | 0.12 | -0.35% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.09 | -0.11 | -0.11 | -0.09 | -0.10 | -0.09 | -0.09 | -0.09 | -0.08 | -0.08 | -0.08 | -0.07 | -0.08 | -0.08 | -0.10 | -0.11 | -0.11 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.33 | -0.70 | 0.33 | -0.70 | 0.18 | -0.49 |
| 2013 | 0.01 | 1.42 | 0.24 | 1.42 | 0.24 | 1.25 | 0.52 |
| 2014 | 0.00 | 0.15 | -0.98 | 0.15 | -0.98 | -0.13 | -0.84 |
| 2015 | -0.31 | -0.84 | -1.61 | -0.84 | -1.61 | -1.00 | -1.48 |
| 2016 | 0.33 | 2.50 | 1.62 | 2.50 | 1.62 | 2.36 | 1.82 |
| 2017 | -0.17 | 0.60 | -0.23 | 0.60 | -0.23 | 0.13 | -0.39 |
| 2018 | -0.35 | 0.19 | -0.72 | 0.19 | -0.72 | 0.24 | -0.35 |
| 2019 | 0.36 | 2.26 | 1.45 | 2.26 | 1.45 | 1.80 | 1.30 |
| 2020 | -0.22 | -0.41 | -0.84 | -0.41 | -0.84 | -0.51 | -0.78 |
| 2021 | -0.13 | 0.54 | -0.16 | 0.54 | -0.16 | 0.42 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 75% of the gross P&L (14% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.83% against 0.83%).
- Against the market: long side 0.44% a year (Sharpe 0.55), short side 0.41% (Sharpe 0.30; positive = its names lagged the market); long share 52%. Raw: long 8.30%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.77% | 1.06 | 0.31 |
| mid | 25% | 0.21% | 0.25 | 0.33 |
| high | -18% | -0.15% | -0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -11.0% | 2285 |
| RUN@2015-08-05 | RUN | -0.059% | -7.1% | 1048 |
| NVTA@2015-02-12 | NVTA | -0.052% | -6.3% | 819 |
| FLGT@2016-09-29 | FLGT | -0.052% | -6.3% | 442 |
| NVDA@2004-01-02 | NVDA | -0.050% | -6.0% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.046% | -5.5% | 2517 |
| FMI@2013-09-25 |  | -0.043% | -5.2% | 655 |
| OIS@2004-01-02 | OIS | 0.042% | 5.0% | 2075 |
| RUBI@2014-04-02 | MGNI | -0.037% | -4.5% | 714 |
| SAM@2004-01-02 | SAM | -0.037% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00241 | 134.8% | -0.3243% | -3.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00243 | 103.9% | -0.2524% | -3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00243 | 92.7% | -0.2252% | -2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00104 | 199.7% | -0.2078% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00204 | 95.2% | -0.1945% | -2.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00238 | 67.9% | -0.1616% | -1.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00258 | 59.0% | -0.1519% | -1.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00264 | 54.5% | -0.1435% | -1.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00238 | -60.0% | 0.1425% | 1.7% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00243 | 58.7% | -0.1423% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.14 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **51,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
