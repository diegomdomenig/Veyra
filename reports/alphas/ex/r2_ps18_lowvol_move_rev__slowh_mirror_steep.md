# r2_ps18_lowvol_move_rev__slowh_mirror_steep

Steeper mirror, slower half of slow.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.76 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.13 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 11.8% |
| cost-model cost a year | 3.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.22 |
| residual Sharpe after momentum and reversal | 1.24 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.22 |
| rank IC x 100 | 0.21 | 0.29 |
| IC t-stat | 2.75 | 2.89 |
| P&L t-stat, gross, unsmoothed | 3.76 | 3.46 |
| Sharpe, gross, best-net half-life | 0.57 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.63 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.24** | 0.00 | 0.45 | 0.61 |
| unsmoothed (h0) | 1.39 | 1.24 | 0.00 | 0.45 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | -0.13 | -0.11 | 0.08 | 0.13 | -0.61 | -0.36 | -0.26 | -0.25 | 0.32 | 0.37 | 0.30 | 0.27 | -0.19 | 0.63 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.13 | 1.39 | -6.74% | 9.47% | 75.2% |
| 2 | -1.34 | 1.23 | -3.12% | 5.71% | 45.4% |
| 5 | -0.72 | 1.09 | -1.67% | 3.97% | 31.5% |
| 10 | -0.35 | 1.01 | -0.81% | 2.89% | 23.0% |
| 20 | -0.16 | 0.83 | -0.37% | 2.07% | 16.4% |
| 40 | -0.13 | 0.57 | -0.31% | 1.48% | 11.8% |
| 60 | -0.16 | 0.42 | -0.41% | 1.23% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.12 | 0.02 | -0.04 | 0.00 | 0.08 | -0.05 | -0.08 | -0.06 | 0.06 | 0.11 | 0.10 | 0.03 | 0.04 | 0.02 | 0.10 | -0.03 | 0.02 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 4.40 | -3.95 | 4.40 | -3.95 | 1.48 | 0.49 |
| 2013 | 0.19 | 2.16 | -7.59 | 2.16 | -7.59 | 0.66 | -0.62 |
| 2014 | 0.21 | 0.60 | -6.81 | 0.60 | -6.81 | -0.00 | -1.13 |
| 2015 | 0.20 | 2.08 | -5.55 | 2.08 | -5.55 | -0.60 | -1.36 |
| 2016 | -0.14 | 0.23 | -6.20 | 0.23 | -6.20 | 1.19 | 0.09 |
| 2017 | 0.30 | 2.09 | -6.38 | 2.09 | -6.38 | -0.01 | -1.00 |
| 2018 | 0.22 | 1.07 | -5.41 | 1.07 | -5.41 | -0.27 | -1.07 |
| 2019 | 0.16 | 1.60 | -6.18 | 1.60 | -6.18 | 2.44 | 1.58 |
| 2020 | 0.36 | 2.07 | 0.19 | 2.07 | 0.19 | 0.47 | 0.14 |
| 2021 | 0.08 | 0.84 | -3.54 | 0.84 | -3.54 | 1.35 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 2.99% against 2.98%).
- Against the market: long side 1.61% a year (Sharpe 0.68), short side 1.39% (Sharpe 0.46; positive = its names lagged the market); long share 54%. Raw: long 9.49%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.16% | 1.09 | 0.39 |
| mid | 35% | 1.05% | 1.08 | 0.29 |
| high | 26% | 0.78% | 0.84 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBCT@2007-05-14 | PBCT | 0.038% | 1.3% | 2351 |
| UHS@2004-01-02 | UHS | 0.038% | 1.3% | 1700 |
| COKE@2004-01-02 | COKE | -0.035% | -1.2% | 1799 |
| CVI@2007-10-23 | CVI | -0.033% | -1.1% | 1200 |
| SBCF@2004-01-02 | SBCF | 0.032% | 1.1% | 1161 |
| ROLL@2005-08-10 | ROLL | 0.031% | 1.0% | 2391 |
| USM@2004-01-02 | USM | 0.031% | 1.0% | 2517 |
| AMG@2004-01-02 | AMG | 0.031% | 1.0% | 1907 |
| TCB@2004-01-02 |  | 0.030% | 1.0% | 1924 |
| IBP@2014-02-13 | IBP | -0.029% | -1.0% | 740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00221 | 92.6% | 0.2043% | 0.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00195 | 62.9% | -0.1229% | -0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00157 | 71.5% | 0.1120% | 0.4% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00169 | -62.3% | -0.1051% | -0.4% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00222 | 41.8% | 0.0926% | 0.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00196 | 47.2% | -0.0926% | -0.3% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.00268 | -32.9% | 0.0882% | 0.3% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00177 | -48.9% | 0.0867% | 0.3% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00245 | -35.0% | -0.0858% | -0.3% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.00253 | -33.0% | 0.0836% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.23 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **21,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
