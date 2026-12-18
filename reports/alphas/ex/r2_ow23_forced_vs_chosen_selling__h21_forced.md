# r2_ow23_forced_vs_chosen_selling__h21_forced

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); ACT, live 21 sessions, forced leg alone.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 274% / 22% / 70% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.18 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.69 |
| residual Sharpe after momentum and reversal | 0.41 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.72 |
| rank IC x 100 | -0.06 | 0.19 |
| IC t-stat | -0.47 | 1.91 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.85 |
| Sharpe, gross, best-net half-life | -0.04 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.12 |
| best-net half-life | 60 | 5 |
| style R² | 0.30 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.41** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.41 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.04 | 0.13 | -0.14 | 0.42 | 0.04 | -0.17 | 0.02 | 0.02 | -0.09 | 0.08 | 0.09 | 0.21 | 0.03 | 0.30 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.48 | -2.22% | 2.88% | 22.8% |
| 2 | -0.76 | 0.40 | -1.31% | 1.76% | 14.0% |
| 5 | -0.59 | 0.27 | -0.98% | 1.17% | 9.3% |
| 10 | -0.61 | 0.06 | -0.97% | 0.81% | 6.5% |
| 20 | -0.56 | -0.01 | -0.87% | 0.61% | 4.8% |
| 40 | -0.45 | -0.01 | -0.74% | 0.48% | 3.8% |
| 60 | -0.44 | -0.04 | -0.74% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | -0.04 | -0.08 | -0.17 | -0.30 | -0.27 | -0.17 | -0.13 | -0.04 | -0.07 | -0.11 | -0.09 | -0.17 | -0.23 | -0.18 | -0.15 | -0.09 | -0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | 1.90 | 0.15 | 1.90 | 0.15 | 0.50 | 0.09 |
| 2013 | 0.24 | 1.06 | -1.11 | 1.06 | -1.11 | 0.81 | 0.30 |
| 2014 | -0.10 | 0.92 | -0.77 | 0.92 | -0.77 | -1.47 | -1.91 |
| 2015 | -0.10 | -0.63 | -2.69 | -0.63 | -2.69 | -1.87 | -2.36 |
| 2016 | 0.23 | 1.11 | -0.72 | 1.11 | -0.72 | -0.55 | -0.97 |
| 2017 | 0.34 | 0.82 | -0.83 | 0.82 | -0.83 | 0.90 | 0.49 |
| 2018 | -0.02 | -0.47 | -2.10 | -0.47 | -2.10 | -1.38 | -1.89 |
| 2019 | 0.11 | 0.61 | -0.96 | 0.61 | -0.96 | -0.05 | -0.48 |
| 2020 | -0.21 | -0.07 | -1.26 | -0.07 | -1.26 | 0.91 | 0.65 |
| 2021 | -0.37 | -0.27 | -1.96 | -0.27 | -1.96 | 0.62 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 274% of the gross P&L (22% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.96% against 0.89%).
- Against the market: long side 1.47% a year (Sharpe 0.69), short side -0.58% (Sharpe -0.49; positive = its names lagged the market); long share 165%. Raw: long 8.33%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | -0.65% | -0.39 | 0.30 |
| mid | 116% | 1.03% | 0.69 | 0.32 |
| high | 57% | 0.51% | 0.41 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.123% | 13.8% | 892 |
| MAT@2004-01-02 | MAT | 0.098% | 11.0% | 2339 |
| CGC@2018-05-24 | CGC | 0.089% | 9.9% | 602 |
| SLCA@2012-02-01 | SLCA | 0.072% | 8.1% | 1618 |
| PBI@2004-01-02 | PBI | 0.068% | 7.6% | 1737 |
| X@2004-01-02 | X | 0.064% | 7.2% | 2339 |
| OKE@2004-01-02 | OKE | 0.057% | 6.4% | 2339 |
| HBI@2006-09-06 | HBI | 0.056% | 6.2% | 2339 |
| AA@2004-01-02 | HWM | 0.055% | 6.1% | 2339 |
| AXSM@2015-11-19 | AXSM | -0.054% | -6.0% | 644 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-03-28 | NAT@2004-01-02 | NAT | 0.11452 | 5.3% | 0.6076% | 6.8% |  |
| 2019-01-04 | MAT@2004-01-02 | MAT | 0.04591 | 12.3% | 0.5645% | 6.3% |  |
| 2019-01-04 | PBI@2004-01-02 | PBI | 0.06211 | 8.5% | 0.5306% | 6.0% |  |
| 2012-03-30 | DSX@2005-03-18 | DSX | 0.11315 | 4.1% | 0.4605% | 5.2% |  |
| 2020-10-08 | CGC@2018-05-24 | CGC | 0.02850 | 13.5% | 0.3853% | 4.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00460 | 83.0% | 0.3813% | 4.3% |  |
| 2019-01-07 | MAT@2004-01-02 | MAT | 0.04599 | 7.7% | 0.3534% | 4.0% |  |
| 2020-10-08 | VRX@2004-01-02 | BHC | 0.02843 | 12.2% | 0.3466% | 3.9% |  |
| 2018-12-26 | PBI@2004-01-02 | PBI | 0.05492 | 5.8% | 0.3202% | 3.6% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.01205 | 25.7% | 0.3095% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.07 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **28,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
