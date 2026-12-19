# r2_fc33_accruals_at_filing__z_h10

The main held 10 sessions, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 28% / 6% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.43 |
| IC t-stat (Newey-West, 10 lags) | 6.71 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0113 / 5.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.35 | 1.31 |
| residual Sharpe after momentum and reversal | 1.34 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.30 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.71 | 6.67 |
| P&L t-stat, gross, unsmoothed | 4.30 | 4.13 |
| Sharpe, gross, best-net half-life | 0.74 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.35 | **1.34** | -0.07 | 0.05 | 0.01 |
| unsmoothed (h0) | 1.35 | 1.34 | -0.07 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | -0.08 | 0.00 | -0.02 | -0.08 | -0.11 | -0.03 | -0.14 | -0.02 | 0.10 | 0.11 | 0.03 | 0.09 | -0.09 | 0.05 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 1.35 | 0.62% | 4.34% | 34.4% |
| 2 | 0.10 | 1.01 | 0.30% | 2.44% | 19.4% |
| 5 | 0.00 | 0.85 | 0.00% | 1.64% | 13.0% |
| 10 | -0.00 | 0.74 | -0.00% | 1.28% | 10.1% |
| 20 | 0.19 | 0.67 | 0.37% | 0.67% | 5.3% |
| 40 | 0.36 | 0.74 | 0.70% | 0.51% | 4.1% |
| 60 | 0.33 | 0.68 | 0.68% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.28 | 0.18 | 0.19 | 0.17 | 0.16 | 0.14 | 0.11 | 0.07 | 0.08 | 0.06 | 0.05 | 0.08 | 0.05 | 0.08 | 0.09 | 0.05 | 0.02 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.12 | -1.21 | 0.12 | -1.21 | 1.31 | 0.96 |
| 2013 | 0.36 | 2.29 | 0.20 | 2.29 | 0.20 | 1.56 | 1.00 |
| 2014 | 0.49 | 2.30 | 0.82 | 2.30 | 0.82 | -0.60 | -0.98 |
| 2015 | 0.23 | 1.37 | 0.09 | 1.37 | 0.09 | -0.59 | -1.00 |
| 2016 | 0.61 | 3.81 | 2.43 | 3.81 | 2.43 | 2.42 | 1.99 |
| 2017 | 0.56 | 3.02 | 1.77 | 3.02 | 1.77 | 1.52 | 1.17 |
| 2018 | 0.25 | 0.28 | -1.12 | 0.28 | -1.12 | 2.06 | 1.63 |
| 2019 | 0.17 | -0.17 | -1.38 | -0.17 | -1.38 | 2.53 | 2.10 |
| 2020 | 0.27 | 1.00 | 0.25 | 1.00 | 0.25 | -1.90 | -2.25 |
| 2021 | 0.15 | 0.58 | -0.46 | 0.58 | -0.46 | 0.67 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.35

- Top 1% of name-days: 32% of the gross P&L (28% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 5.02% against 5.12%).
- Against the market: long side 3.56% a year (Sharpe 0.94), short side 1.54% (Sharpe 0.42; positive = its names lagged the market); long share 70%. Raw: long 8.53%, short -3.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 2.96% | 1.05 | 0.21 |
| mid | 29% | 1.51% | 0.61 | 0.21 |
| high | 13% | 0.65% | 0.27 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.347% | -6.8% | 298 |
| MYOV@2016-10-27 | MYOV | 0.308% | 6.0% | 80 |
| LE@2014-04-07 | LE | -0.279% | -5.4% | 246 |
| APPY@2007-08-28 | RIOT | 0.235% | 4.6% | 60 |
| DOMO@2018-06-29 | DOMO | 0.217% | 4.2% | 44 |
| FRAN@2011-07-22 | FRAN | -0.213% | -4.2% | 197 |
| GMCR@2004-01-02 | GMCR | 0.208% | 4.1% | 140 |
| FLXN@2014-02-12 |  | -0.205% | -4.0% | 200 |
| CONN@2004-01-02 | CONN | 0.200% | 3.9% | 220 |
| PAMT@2012-03-22 | HEAR | 0.190% | 3.7% | 140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.08090 | 38.2% | 3.0908% | 6.0% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.07044 | 25.3% | -1.7826% | -3.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.02248 | 71.9% | 1.6168% | 3.2% |  |
| 2021-09-02 | XSPL@2018-05-03 | BBIG | 0.10082 | -15.2% | -1.5305% | -3.0% |  |
| 2020-04-08 | GCO@2004-01-02 | GCO | -0.05973 | 23.9% | -1.4248% | -2.8% |  |
| 2017-08-28 | IMMU@2004-01-02 | IMMU | 0.09766 | 14.1% | 1.3736% | 2.7% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | 0.06383 | 21.1% | 1.3437% | 2.6% |  |
| 2021-04-14 | APPY@2007-08-28 | RIOT | -0.08485 | -15.4% | 1.3030% | 2.5% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | 0.02810 | 45.2% | 1.2707% | 2.5% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.03049 | 38.4% | 1.1699% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.21 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **81,433**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
