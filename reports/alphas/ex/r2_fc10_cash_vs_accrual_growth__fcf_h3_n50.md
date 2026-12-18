# r2_fc10_cash_vs_accrual_growth__fcf_h3_n50

__fcf held 3 sessions from the 10-Q, on sessions with at least 50 live names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.74** |
| Sharpe, gross, unsmoothed | 1.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.74 / 1.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.75 / 1.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 15% / -6% |
| rank IC (1 session ahead), mean | 0.0237 |
| IC information ratio, annualised | 4.78 |
| IC t-stat (Newey-West, 10 lags) | 6.63 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0237 / 6.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.03 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.74 | 1.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.74 | 1.72 |
| residual Sharpe after momentum and reversal | 1.74 | 1.72 |
| Sharpe, gross, returns clipped at ±30% | 1.75 | 1.74 |
| rank IC x 100 | 2.37 | 2.34 |
| IC t-stat | 6.63 | 6.49 |
| P&L t-stat, gross, unsmoothed | 5.03 | 5.03 |
| Sharpe, gross, best-net half-life | 0.87 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.42 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.74 | **1.74** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.74 | 1.74 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.01 | -0.01 | 0.00 | -0.04 | 0.07 | 0.02 | -0.02 | 0.02 | -0.01 | 0.02 | 0.02 | -0.00 | 0.05 | 0.02 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 1.74 | -0.59% | 3.47% | 27.5% |
| 2 | -0.17 | 1.49 | -0.27% | 2.58% | 20.5% |
| 5 | -0.28 | 1.17 | -0.50% | 2.48% | 19.7% |
| 10 | -0.37 | 0.91 | -0.76% | 2.49% | 19.7% |
| 20 | -0.29 | 1.11 | -0.49% | 2.14% | 16.9% |
| 40 | 0.44 | 0.87 | 0.75% | 0.50% | 4.0% |
| 60 | 0.41 | 0.83 | 0.69% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.37 | 1.19 | 0.99 | 0.67 | 0.84 | 0.12 | 0.24 | 0.43 | 0.63 | 0.65 | 0.32 | -0.02 | -0.01 | 0.09 | 0.09 | 0.38 | 0.16 | 0.16 | 0.12 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.33 | 1.90 | -0.80 | 1.90 | -0.80 | 1.96 | 1.46 |
| 2013 | 3.24 | 2.83 | -0.02 | 2.83 | -0.02 | -0.22 | -0.78 |
| 2014 | 0.46 | 0.42 | -1.88 | 0.42 | -1.88 | 0.05 | -0.47 |
| 2015 | 2.99 | 2.65 | 0.72 | 2.65 | 0.72 | 2.00 | 1.43 |
| 2016 | 2.88 | 2.80 | 1.00 | 2.80 | 1.00 | 0.83 | 0.39 |
| 2017 | 5.36 | 4.81 | 2.52 | 4.81 | 2.52 | 1.85 | 1.38 |
| 2018 | 3.31 | 1.47 | -0.47 | 1.47 | -0.47 | 1.87 | 1.41 |
| 2019 | 1.42 | 1.25 | -1.45 | 1.25 | -1.45 | 1.37 | 0.98 |
| 2020 | 0.17 | -0.13 | -1.61 | -0.13 | -1.61 | -1.83 | -2.17 |
| 2021 | 1.86 | 1.17 | -1.20 | 1.17 | -1.20 | 1.87 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.74

- Top 1% of name-days: 14% of the gross P&L (15% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.75 (return a year 2.96% against 2.94%).
- Against the market: long side 1.91% a year (Sharpe 1.33), short side 1.04% (Sharpe 0.70; positive = its names lagged the market); long share 65%. Raw: long 2.50%, short 0.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.65% | 1.38 | 0.08 |
| mid | 21% | 0.62% | 0.60 | 0.08 |
| high | 23% | 0.67% | 0.66 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CREE@2004-01-02 | WOLF | -0.114% | -3.9% | 40 |
| HRIw@2016-06-20 | HRI | -0.102% | -3.5% | 34 |
| VRNS@2014-02-28 | VRNS | 0.080% | 2.7% | 60 |
| SLAB@2004-01-02 | SLAB | 0.079% | 2.7% | 103 |
| ENTA@2013-03-21 | ENTA | 0.076% | 2.6% | 60 |
| VRSN@2004-01-02 | VRSN | 0.075% | 2.5% | 115 |
| ACXM@2004-01-02 | RAMP | -0.071% | -2.4% | 87 |
| CERN@2004-01-02 | CERN | -0.069% | -2.4% | 114 |
| URI@2004-01-02 | URI | -0.063% | -2.1% | 28 |
| GTN@2004-01-02 | GTN | -0.061% | -2.1% | 93 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.04275 | 18.9% | -0.8062% | -2.7% |  |
| 2018-02-16 | VRNS@2014-02-28 | VRNS | 0.06723 | 8.4% | 0.5630% | 1.9% |  |
| 2015-03-19 | NLNK@2011-11-11 | NLNK | 0.06925 | 6.7% | 0.4637% | 1.6% |  |
| 2018-02-05 | EGHT@2004-01-02 | EGHT | 0.09267 | -4.6% | -0.4224% | -1.4% |  |
| 2020-02-04 | CREE@2004-01-02 | CREE | -0.04980 | 7.9% | -0.3957% | -1.3% |  |
| 2018-02-05 | CMCSA@2004-01-02 | CMCSA | -0.08395 | -4.6% | 0.3901% | 1.3% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.04211 | 9.3% | 0.3899% | 1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00400 | 95.9% | -0.3838% | -1.3% |  |
| 2014-05-16 | RAX@2008-08-08 | RAX | 0.02139 | 17.7% | 0.3793% | 1.3% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.02674 | -14.2% | 0.3790% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.19 | 2.15 | 2.07 |

## Trials

Trials in this window, every evaluation counted: **50,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
