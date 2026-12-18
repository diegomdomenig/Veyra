# r2_ps14_liq_matched_horizon_rev__slow_z3_bot

__slow_z3 within the less liquid half.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.20 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 0.99 |
| residual Sharpe after momentum and reversal | 0.79 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.98 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.48 | 1.46 |
| P&L t-stat, gross, unsmoothed | 3.16 | 2.91 |
| Sharpe, gross, best-net half-life | 0.36 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **0.79** | 0.01 | 0.43 | 0.44 |
| unsmoothed (h0) | 1.12 | 0.79 | 0.01 | 0.43 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.21 | -0.10 | -0.09 | 0.05 | 0.11 | -0.57 | -0.31 | -0.25 | -0.20 | 0.25 | 0.34 | 0.26 | 0.27 | -0.16 | 0.50 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.20 | 1.12 | -7.77% | 10.24% | 81.3% |
| 2 | -1.71 | 0.74 | -4.18% | 5.76% | 45.7% |
| 5 | -1.16 | 0.54 | -2.83% | 3.90% | 31.0% |
| 10 | -0.73 | 0.53 | -1.76% | 2.79% | 22.1% |
| 20 | -0.40 | 0.52 | -0.96% | 1.95% | 15.5% |
| 40 | -0.24 | 0.44 | -0.58% | 1.36% | 10.8% |
| 60 | -0.22 | 0.36 | -0.52% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.05 | -0.10 | -0.10 | -0.05 | -0.05 | -0.09 | -0.09 | -0.08 | 0.01 | 0.06 | 0.02 | -0.01 | 0.02 | -0.02 | 0.09 | 0.02 | 0.04 | -0.07 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.89 | -3.84 | 2.89 | -3.84 | 1.39 | 0.62 |
| 2013 | 0.22 | 2.76 | -5.41 | 2.76 | -5.41 | 0.94 | 0.05 |
| 2014 | 0.16 | 1.06 | -5.03 | 1.06 | -5.03 | 1.50 | 0.57 |
| 2015 | -0.02 | 1.33 | -5.25 | 1.33 | -5.25 | -1.22 | -1.81 |
| 2016 | -0.08 | 0.35 | -4.83 | 0.35 | -4.83 | 1.68 | 0.90 |
| 2017 | 0.17 | 1.15 | -5.87 | 1.15 | -5.87 | 0.42 | -0.41 |
| 2018 | 0.10 | 0.34 | -5.03 | 0.34 | -5.03 | -0.75 | -1.39 |
| 2019 | 0.01 | 0.80 | -5.53 | 0.80 | -5.53 | 1.26 | 0.61 |
| 2020 | 0.12 | 2.00 | 0.05 | 2.00 | 0.05 | -0.19 | -0.47 |
| 2021 | -0.20 | -0.08 | -4.45 | -0.08 | -4.45 | 0.51 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.69% against 2.72%).
- Against the market: long side 1.77% a year (Sharpe 0.53), short side 0.97% (Sharpe 0.25; positive = its names lagged the market); long share 65%. Raw: long 9.64%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 2.05% | 1.07 | 0.73 |
| mid | 25% | 0.67% | 0.58 | 0.27 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.098% | 3.6% | 2206 |
| TCB@2004-01-02 |  | 0.087% | 3.2% | 1312 |
| SBCF@2004-01-02 | SBCF | 0.086% | 3.1% | 1078 |
| SLAB@2004-01-02 | SLAB | 0.082% | 3.0% | 903 |
| COKE@2004-01-02 | COKE | -0.079% | -2.9% | 1339 |
| FULT@2004-01-02 | FULT | 0.078% | 2.9% | 2454 |
| CVI@2007-10-23 | CVI | -0.076% | -2.8% | 830 |
| GBCI@2004-01-02 | GBCI | -0.068% | -2.5% | 2517 |
| TSAI@2004-01-02 | ACIW | 0.068% | 2.5% | 1617 |
| SYKE@2004-01-02 | SYKE | 0.067% | 2.4% | 1763 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00537 | 92.6% | 0.4974% | 1.8% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.01097 | 33.8% | -0.3709% | -1.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00453 | 65.8% | 0.2978% | 1.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00621 | 47.2% | -0.2932% | -1.1% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | 0.00664 | -33.5% | -0.2229% | -0.8% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00637 | -32.8% | 0.2090% | 0.8% |  |
| 2020-03-18 | NANO@2004-01-02 | ONTO | -0.00726 | -26.5% | 0.1926% | 0.7% |  |
| 2018-02-21 | QUAD@2010-07-06 | QUAD | -0.00731 | 26.2% | -0.1915% | -0.7% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00545 | -35.0% | -0.1910% | -0.7% |  |
| 2017-06-02 | CKH@2004-01-02 | CKH | 0.00472 | -39.7% | -0.1874% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.03 | -3.32 |

## Trials

Trials in this window, every evaluation counted: **12,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
