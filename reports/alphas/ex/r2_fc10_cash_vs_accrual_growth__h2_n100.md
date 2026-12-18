# r2_fc10_cash_vs_accrual_growth__h2_n100

__h2_n50 with the count rule at 100 names (plateau check).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.14** |
| Sharpe, gross, unsmoothed | 2.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.16 / 2.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.20 / 2.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0263 |
| IC information ratio, annualised | 6.78 |
| IC t-stat (Newey-West, 10 lags) | 7.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0263 / 7.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.14 | 2.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.14 | 2.00 |
| residual Sharpe after momentum and reversal | 2.16 | 2.02 |
| Sharpe, gross, returns clipped at ±30% | 2.20 | 2.05 |
| rank IC x 100 | 2.63 | 2.47 |
| IC t-stat | 7.00 | 6.47 |
| P&L t-stat, gross, unsmoothed | 5.30 | 5.07 |
| Sharpe, gross, best-net half-life | 0.86 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.33 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.14 | **2.16** | 0.01 | -0.02 | 0.01 |
| unsmoothed (h0) | 2.14 | 2.16 | 0.01 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | 0.03 | 0.03 | -0.03 | 0.00 | 0.13 | 0.07 | 0.03 | -0.01 | -0.04 | -0.08 | -0.09 | -0.08 | 0.10 | 0.04 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 2.14 | -0.31% | 2.68% | 21.3% |
| 2 | -0.42 | 1.55 | -0.40% | 1.86% | 14.8% |
| 5 | -0.50 | 1.30 | -0.54% | 1.86% | 14.8% |
| 10 | -0.96 | 0.80 | -1.10% | 1.89% | 15.0% |
| 20 | -0.48 | 1.06 | -0.62% | 1.81% | 14.4% |
| 40 | 0.37 | 0.86 | 0.56% | 0.50% | 4.0% |
| 60 | 0.28 | 0.75 | 0.41% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.63 | 1.31 | 0.73 | 0.72 | 0.70 | 0.26 | 0.49 | 0.53 | 0.35 | 1.11 | 0.63 | 0.19 | -0.03 | 0.04 | 0.23 | 0.69 | 0.45 | 0.32 | 0.10 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | 0.16 | -2.21 | 0.16 | -2.21 | 1.77 | 1.12 |
| 2013 | 3.07 | 2.60 | 0.19 | 2.60 | 0.19 | 1.26 | 0.64 |
| 2014 | 1.53 | 1.93 | -0.96 | 1.93 | -0.96 | 0.49 | -0.09 |
| 2015 | 2.32 | 2.09 | -0.31 | 2.09 | -0.31 | 2.49 | 1.89 |
| 2016 | 4.54 | 2.51 | 0.23 | 2.51 | 0.23 | 0.62 | 0.06 |
| 2017 | 6.12 | 4.57 | 2.51 | 4.57 | 2.51 | 1.18 | 0.71 |
| 2018 | 3.35 | 2.66 | 0.13 | 2.66 | 0.13 | 1.26 | 0.74 |
| 2019 | 1.95 | 2.22 | -0.64 | 2.22 | -0.64 | 1.53 | 1.05 |
| 2020 | 0.83 | 1.15 | -0.88 | 1.15 | -0.88 | -2.18 | -2.60 |
| 2021 | 1.11 | 0.66 | -1.81 | 0.66 | -1.81 | 2.15 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.14

- Top 1% of name-days: 19% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 2.20 (return a year 2.43% against 2.41%).
- Against the market: long side 1.68% a year (Sharpe 1.80), short side 0.72% (Sharpe 0.75; positive = its names lagged the market); long share 70%. Raw: long 2.42%, short -0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.24% | 1.51 | 0.05 |
| mid | 26% | 0.62% | 0.94 | 0.05 |
| high | 22% | 0.54% | 0.84 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | -0.055% | -2.3% | 56 |
| MGNX@2013-10-10 | MGNX | 0.054% | 2.3% | 50 |
| ONE@2010-06-17 | ONE | 0.051% | 2.1% | 6 |
| CRAY@2004-01-02 | CRAY | 0.050% | 2.1% | 39 |
| SM@2004-01-02 | SM | 0.044% | 1.8% | 66 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 1.8% | 65 |
| CDE@2004-01-02 | CDE | -0.041% | -1.7% | 34 |
| CRBP@2015-04-16 | CRBP | 0.038% | 1.6% | 21 |
| ISIS@2004-01-02 | IONS | 0.038% | 1.6% | 76 |
| NOI@2004-01-02 | NOV | -0.036% | -1.5% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00589 | 95.9% | -0.5649% | -2.4% |  |
| 2021-02-22 | SM@2004-01-02 | SM | 0.02741 | 18.4% | 0.5037% | 2.1% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01809 | -24.9% | 0.4495% | 1.9% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | 0.02081 | 16.7% | 0.3486% | 1.5% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.01917 | 16.5% | 0.3168% | 1.3% |  |
| 2020-05-07 | CAP@2007-05-16 | CAI | 0.01449 | 20.7% | 0.2999% | 1.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00546 | 51.3% | 0.2799% | 1.2% |  |
| 2018-02-12 | OLG@2004-01-02 | BRS | 0.02559 | 10.4% | 0.2662% | 1.1% |  |
| 2021-08-12 | GEB@2004-01-02 | INO | -0.01940 | 13.3% | -0.2587% | -1.1% |  |
| 2021-02-22 | CDE@2004-01-02 | CDE | -0.01628 | 15.6% | -0.2537% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.64 | 2.03 | 1.91 |

## Trials

Trials in this window, every evaluation counted: **50,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
