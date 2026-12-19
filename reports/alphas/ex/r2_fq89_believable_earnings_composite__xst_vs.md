# r2_fq89_believable_earnings_composite__xst_vs

__xst sized by inverse volatility.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 10% / 25% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 2.68 |
| IC t-stat (Newey-West, 10 lags) | 7.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 7.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.19 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.33 |
| residual Sharpe after momentum and reversal | 1.18 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.43 |
| rank IC x 100 | 0.68 | 0.92 |
| IC t-stat | 7.62 | 5.80 |
| P&L t-stat, gross, unsmoothed | 3.19 | 0.94 |
| Sharpe, gross, best-net half-life | 1.15 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.36 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.18** | 0.11 | -0.04 | 0.14 |
| unsmoothed (h0) | 1.15 | 1.18 | 0.11 | -0.04 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.17 | -0.14 | 0.07 | 0.04 | -0.21 | 0.30 | 0.11 | 0.29 | 0.13 | -0.16 | -0.35 | 0.06 | -0.31 | 0.13 | 0.36 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 1.15 | 0.96% | 0.40% | 3.2% |
| 2 | 0.65 | 1.08 | 0.91% | 0.35% | 2.8% |
| 5 | 0.62 | 1.03 | 0.86% | 0.33% | 2.6% |
| 10 | 0.59 | 1.00 | 0.83% | 0.32% | 2.5% |
| 20 | 0.60 | 1.01 | 0.83% | 0.31% | 2.5% |
| 40 | 0.63 | 1.04 | 0.87% | 0.31% | 2.4% |
| 60 | 0.66 | 1.06 | 0.90% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.66 | 0.65 | 0.64 | 0.63 | 0.63 | 0.63 | 0.62 | 0.62 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -0.56 | -1.12 | -0.56 | -1.12 | -0.56 | -1.12 |
| 2013 | 0.09 | -1.16 | -1.82 | -1.16 | -1.82 | -1.16 | -1.82 |
| 2014 | 0.92 | 1.08 | 0.49 | 1.08 | 0.49 | 1.08 | 0.49 |
| 2015 | 1.00 | 2.69 | 2.18 | 2.69 | 2.18 | 2.69 | 2.18 |
| 2016 | 0.40 | 1.14 | 0.61 | 1.14 | 0.61 | 1.14 | 0.61 |
| 2017 | 0.84 | 1.59 | 1.01 | 1.59 | 1.01 | 1.59 | 1.01 |
| 2018 | 1.19 | 3.42 | 2.95 | 3.42 | 2.95 | 3.42 | 2.95 |
| 2019 | 0.28 | -0.12 | -0.62 | -0.12 | -0.62 | -0.12 | -0.62 |
| 2020 | 0.19 | 0.03 | -0.32 | 0.03 | -0.32 | 0.03 | -0.32 |
| 2021 | 1.45 | 2.93 | 2.57 | 2.93 | 2.57 | 2.93 | 2.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: -19% of the gross P&L (10% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.74% against 1.62%).
- Against the market: long side 1.00% a year (Sharpe 0.61), short side 0.59% (Sharpe 0.48; positive = its names lagged the market); long share 63%. Raw: long 8.87%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.81% | 1.20 | 0.29 |
| mid | 26% | 0.42% | 0.63 | 0.32 |
| high | 23% | 0.38% | 0.47 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.047% | 2.9% | 2517 |
| MED@2004-01-02 | MED | 0.045% | 2.8% | 2465 |
| DPZ@2004-07-13 | DPZ | 0.044% | 2.7% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.044% | 2.7% | 2468 |
| MANH@2004-01-02 | MANH | 0.041% | 2.5% | 2480 |
| FTNT@2009-11-18 | FTNT | 0.039% | 2.4% | 2456 |
| ENTG@2004-01-02 | ENTG | 0.038% | 2.3% | 2479 |
| HEI@2004-01-02 | HEI | 0.038% | 2.3% | 2517 |
| IT@2004-01-02 | IT | 0.036% | 2.2% | 2517 |
| UBNT@2011-10-14 | UI | 0.036% | 2.2% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1914% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00106 | 99.8% | 0.1053% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00079 | 124.5% | -0.0981% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00105 | -89.9% | 0.0945% | 0.6% | yes |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00127 | 71.5% | -0.0904% | -0.6% |  |
| 2015-10-26 | PNY@2004-01-02 | PNY | -0.00228 | 36.9% | -0.0842% | -0.5% |  |
| 2015-07-01 | WPO@2004-01-02 | GHC | -0.00232 | -35.5% | 0.0824% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00074 | 110.5% | -0.0823% | -0.5% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | 0.00159 | 51.3% | 0.0818% | 0.5% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00223 | -35.7% | 0.0796% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.62 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **89,623**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
