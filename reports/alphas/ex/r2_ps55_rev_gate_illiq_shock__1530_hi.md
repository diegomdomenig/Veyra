# r2_ps55_rev_gate_illiq_shock__1530_hi

-Z_3 at 15:30 only in the top third of I at 15:30.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.52** |
| Sharpe, gross, unsmoothed | 1.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.56 / 1.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 4.69 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 4.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.46 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 14.7% |
| cost-model cost a year | 5.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / 1.06% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.52 | 1.05 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.52 | 0.95 |
| residual Sharpe after momentum and reversal | 1.32 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.56 | 1.06 |
| rank IC x 100 | 0.42 | 0.43 |
| IC t-stat | 4.69 | 3.89 |
| P&L t-stat, gross, unsmoothed | 4.21 | 2.95 |
| Sharpe, gross, best-net half-life | 0.99 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.52 | **1.32** | 0.01 | 0.62 | 0.41 |
| unsmoothed (h0) | 1.52 | 1.32 | 0.01 | 0.62 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.35 | 0.06 | -0.12 | 0.08 | 0.23 | -0.35 | -0.61 | -0.12 | -0.24 | 0.18 | 0.29 | 0.20 | 0.20 | -0.06 | 0.59 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.46 | 1.52 | -8.98% | 14.27% | 113.3% |
| 2 | -0.54 | 1.52 | -1.84% | 6.71% | 53.2% |
| 5 | -0.05 | 1.35 | -0.17% | 4.05% | 32.1% |
| 10 | 0.18 | 1.21 | 0.51% | 2.71% | 21.5% |
| 20 | 0.22 | 0.99 | 0.62% | 1.85% | 14.7% |
| 40 | 0.14 | 0.72 | 0.38% | 1.34% | 10.6% |
| 60 | 0.05 | 0.56 | 0.15% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.18 | 0.00 | -0.05 | -0.09 | -0.05 | -0.03 | -0.09 | -0.10 | -0.12 | -0.01 | 0.03 | 0.05 | -0.11 | -0.09 | -0.01 | 0.05 | 0.03 | -0.01 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.60 | -5.79 | 1.60 | -5.79 | 2.19 | 0.95 |
| 2013 | 0.38 | 2.26 | -6.13 | 2.26 | -6.13 | 0.68 | -0.83 |
| 2014 | 0.35 | 0.93 | -5.34 | 0.93 | -5.34 | -0.01 | -0.95 |
| 2015 | 0.54 | 0.99 | -3.77 | 0.99 | -3.77 | -0.71 | -1.43 |
| 2016 | 0.39 | 2.44 | -1.95 | 2.44 | -1.95 | 2.53 | 1.50 |
| 2017 | 0.60 | 3.22 | -3.87 | 3.22 | -3.87 | 1.90 | 0.60 |
| 2018 | 0.47 | 1.99 | -3.93 | 1.99 | -3.93 | 1.45 | 0.18 |
| 2019 | 0.05 | 0.12 | -5.23 | 0.12 | -5.23 | 2.13 | 1.02 |
| 2020 | 0.85 | 2.56 | 0.75 | 2.56 | 0.75 | 1.12 | 0.76 |
| 2021 | 0.18 | 0.64 | -2.94 | 0.64 | -2.94 | 1.16 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.52

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.56 (return a year 5.45% against 5.55%).
- Against the market: long side 3.43% a year (Sharpe 1.16), short side 2.12% (Sharpe 1.01; positive = its names lagged the market); long share 62%. Raw: long 11.31%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 3.69% | 2.16 | 0.33 |
| mid | 25% | 1.41% | 0.81 | 0.34 |
| high | 8% | 0.44% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.071% | 1.3% | 688 |
| UCO@2004-01-02 | AROC | 0.055% | 1.0% | 751 |
| GLNG@2004-01-02 | GLNG | 0.054% | 1.0% | 865 |
| DBD@2004-01-02 | DBD | 0.053% | 0.9% | 694 |
| PTCT@2013-06-20 | PTCT | 0.052% | 0.9% | 561 |
| GEB@2004-01-02 | INO | -0.051% | -0.9% | 414 |
| SPPI@2004-01-02 | SPPI | 0.048% | 0.9% | 590 |
| RF@2004-01-02 | RF | -0.047% | -0.9% | 912 |
| KPTI@2013-11-06 | KPTI | -0.047% | -0.8% | 562 |
| CPA@2005-12-15 | CPA | -0.047% | -0.8% | 803 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00316 | 124.5% | 0.3933% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00314 | 119.6% | 0.3754% | 0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00385 | 71.5% | 0.2751% | 0.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00273 | 98.0% | -0.2674% | -0.5% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00406 | 65.2% | -0.2646% | -0.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00342 | -72.0% | -0.2461% | -0.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00275 | 88.3% | 0.2432% | 0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00266 | 83.0% | -0.2204% | -0.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00313 | 69.6% | -0.2177% | -0.4% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00330 | -65.9% | -0.2176% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.27 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **59,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
