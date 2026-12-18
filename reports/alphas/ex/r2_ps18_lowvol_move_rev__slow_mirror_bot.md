# r2_ps18_lowvol_move_rev__slow_mirror_bot

Mirror, slowest third, less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.14 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.35% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.12 |
| residual Sharpe after momentum and reversal | 0.99 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.11 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.92 | 1.87 |
| P&L t-stat, gross, unsmoothed | 3.58 | 3.27 |
| Sharpe, gross, best-net half-life | 0.25 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.27 | **0.99** | 0.02 | 0.40 | 0.42 |
| unsmoothed (h0) | 1.27 | 0.99 | 0.02 | 0.40 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.21 | -0.11 | -0.09 | 0.05 | 0.10 | -0.57 | -0.29 | -0.25 | -0.21 | 0.26 | 0.34 | 0.25 | 0.27 | -0.17 | 0.50 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.14 | 1.27 | -7.29% | 9.99% | 79.3% |
| 2 | -1.74 | 0.83 | -4.06% | 5.75% | 45.7% |
| 5 | -1.21 | 0.60 | -2.80% | 3.92% | 31.1% |
| 10 | -0.82 | 0.53 | -1.87% | 2.81% | 22.3% |
| 20 | -0.52 | 0.46 | -1.18% | 1.97% | 15.7% |
| 40 | -0.38 | 0.34 | -0.86% | 1.39% | 11.0% |
| 60 | -0.36 | 0.25 | -0.82% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.04 | -0.10 | -0.10 | -0.04 | -0.04 | -0.11 | -0.09 | -0.08 | 0.03 | 0.06 | 0.04 | -0.00 | 0.03 | -0.03 | 0.10 | 0.00 | 0.04 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.91 | -3.72 | 2.91 | -3.72 | 1.14 | 0.35 |
| 2013 | 0.17 | 2.68 | -5.31 | 2.68 | -5.31 | 0.46 | -0.45 |
| 2014 | 0.18 | 1.41 | -4.77 | 1.41 | -4.77 | 1.10 | 0.14 |
| 2015 | 0.03 | 1.06 | -5.52 | 1.06 | -5.52 | -1.31 | -1.93 |
| 2016 | -0.07 | 0.56 | -4.60 | 0.56 | -4.60 | 1.32 | 0.50 |
| 2017 | 0.20 | 1.50 | -5.44 | 1.50 | -5.44 | 0.00 | -0.85 |
| 2018 | 0.00 | 0.45 | -5.01 | 0.45 | -5.01 | -0.83 | -1.51 |
| 2019 | -0.01 | 1.09 | -5.20 | 1.09 | -5.20 | 1.62 | 0.92 |
| 2020 | 0.30 | 2.14 | 0.12 | 2.14 | 0.12 | -0.12 | -0.43 |
| 2021 | -0.10 | 0.25 | -4.26 | 0.25 | -4.26 | 0.41 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.27

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.93% against 2.95%).
- Against the market: long side 1.81% a year (Sharpe 0.55), short side 1.16% (Sharpe 0.30; positive = its names lagged the market); long share 61%. Raw: long 9.68%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 2.23% | 1.22 | 0.73 |
| mid | 25% | 0.72% | 0.63 | 0.27 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCB@2004-01-02 |  | 0.097% | 3.3% | 1312 |
| ROLL@2005-08-10 | ROLL | 0.093% | 3.2% | 2206 |
| SBCF@2004-01-02 | SBCF | 0.087% | 2.9% | 1078 |
| COKE@2004-01-02 | COKE | -0.082% | -2.8% | 1339 |
| FULT@2004-01-02 | FULT | 0.078% | 2.7% | 2454 |
| SLAB@2004-01-02 | SLAB | 0.077% | 2.6% | 903 |
| SYKE@2004-01-02 | SYKE | 0.077% | 2.6% | 1763 |
| CVI@2007-10-23 | CVI | -0.068% | -2.3% | 830 |
| TSAI@2004-01-02 | ACIW | 0.064% | 2.2% | 1617 |
| HOMB@2006-06-23 | HOMB | 0.063% | 2.1% | 2409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00594 | 92.6% | 0.5499% | 1.9% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00667 | 47.2% | -0.3150% | -1.1% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00872 | 33.8% | -0.2949% | -1.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00360 | 65.8% | 0.2370% | 0.8% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00675 | -35.0% | -0.2363% | -0.8% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00682 | -32.8% | 0.2237% | 0.8% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | 0.00664 | -33.5% | -0.2228% | -0.8% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00655 | -32.9% | 0.2151% | 0.7% |  |
| 2017-06-02 | CKH@2004-01-02 | CKH | 0.00486 | -39.7% | -0.1929% | -0.7% |  |
| 2020-03-13 | MSA@2004-01-02 | MSA | 0.00905 | 20.8% | 0.1883% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.04 | -3.32 |

## Trials

Trials in this window, every evaluation counted: **20,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
