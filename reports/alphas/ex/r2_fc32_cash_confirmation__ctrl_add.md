# r2_fc32_cash_confirmation__ctrl_add

Control on the main's book: 0.5 e + 0.5 c (the two surprises added, no interaction), held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -280% / 12% / 40% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 2.40 |
| IC t-stat (Newey-West, 10 lags) | 6.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 7.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.18 |
| residual Sharpe after momentum and reversal | 0.03 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.26 |
| rank IC x 100 | 0.53 | 0.59 |
| IC t-stat | 6.89 | 6.90 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.55 |
| Sharpe, gross, best-net half-life | 0.17 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.21 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.03** | 0.25 | 0.00 | 0.44 |
| unsmoothed (h0) | 0.28 | 0.03 | 0.25 | 0.00 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | -0.03 | 0.02 | -0.02 | -0.08 | 0.60 | -0.00 | 0.20 | 0.18 | -0.22 | -0.25 | 0.01 | -0.14 | 0.32 | 0.50 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.28 | -0.81% | 1.03% | 8.2% |
| 2 | -0.44 | 0.11 | -0.77% | 0.71% | 5.6% |
| 5 | -0.39 | 0.07 | -0.67% | 0.55% | 4.4% |
| 10 | -0.31 | 0.09 | -0.55% | 0.46% | 3.7% |
| 20 | -0.21 | 0.16 | -0.37% | 0.40% | 3.2% |
| 40 | -0.15 | 0.18 | -0.28% | 0.35% | 2.8% |
| 60 | -0.14 | 0.17 | -0.26% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.47 | 0.45 | 0.43 | 0.41 | 0.39 | 0.38 | 0.39 | 0.38 | 0.37 | 0.38 | 0.36 | 0.37 | 0.36 | 0.35 | 0.35 | 0.36 | 0.34 | 0.35 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.17 | 0.30 | 1.17 | 0.30 | 2.03 | 1.68 |
| 2013 | 0.32 | -1.32 | -2.59 | -1.32 | -2.59 | -0.66 | -1.13 |
| 2014 | 0.68 | 1.58 | 0.39 | 1.58 | 0.39 | 0.97 | 0.47 |
| 2015 | 1.20 | 1.92 | 1.13 | 1.92 | 1.13 | 1.48 | 1.16 |
| 2016 | 0.68 | 0.02 | -0.84 | 0.02 | -0.84 | -1.02 | -1.34 |
| 2017 | 0.94 | 1.23 | 0.33 | 1.23 | 0.33 | 0.32 | 0.00 |
| 2018 | 0.35 | 0.23 | -0.71 | 0.23 | -0.71 | 0.55 | 0.19 |
| 2019 | -0.26 | -1.89 | -2.85 | -1.89 | -2.85 | -2.32 | -2.71 |
| 2020 | -0.05 | -1.43 | -1.83 | -1.43 | -1.83 | -1.02 | -1.23 |
| 2021 | 0.95 | 2.84 | 2.08 | 2.84 | 2.08 | 2.07 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -280% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.56% against 0.47%).
- Against the market: long side 0.50% a year (Sharpe 0.42), short side -0.04% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.37%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.24% | 0.29 | 0.29 |
| mid | -1% | -0.01% | -0.01 | 0.32 |
| high | 51% | 0.24% | 0.24 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.062% | 13.2% | 2284 |
| FSLR@2006-11-17 | FSLR | 0.047% | 9.9% | 2270 |
| NFLX@2004-01-02 | NFLX | 0.046% | 9.9% | 2321 |
| HPQ@2004-01-02 | HPQ | 0.044% | 9.4% | 2334 |
| GME@2004-01-02 | GME | -0.043% | -9.2% | 1858 |
| CSC@2004-01-02 |  | -0.040% | -8.5% | 994 |
| ANR@2005-02-15 | ANR | 0.038% | 8.0% | 503 |
| ABFS@2004-01-02 | ARCB | 0.037% | 7.8% | 2159 |
| STRP@2013-08-01 |  | -0.036% | -7.6% | 505 |
| CDE@2004-01-02 | CDE | 0.035% | 7.3% | 1647 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01416 | 18.5% | -0.2625% | -5.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00233 | 103.9% | -0.2418% | -5.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1635% | -3.5% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.01250 | 10.8% | 0.1348% | 2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1334% | -2.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00141 | 92.5% | 0.1301% | 2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1293% | -2.8% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01387 | 9.3% | 0.1287% | 2.7% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00283 | -42.8% | 0.1213% | 2.6% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00645 | 18.8% | -0.1212% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.46 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **78,199**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
