# r2_fq53_multiple_residual_quality__nodum

As the main score without the SIC dummies (one intercept; industry left to the evaluator's neutralisation).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 13% / -84% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.24 |
| residual Sharpe after momentum and reversal | 0.51 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.21 |
| rank IC x 100 | -0.23 | -0.41 |
| IC t-stat | -1.49 | -2.13 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.72 |
| Sharpe, gross, best-net half-life | 0.20 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.65 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.51** | -0.42 | 0.07 | 0.45 |
| unsmoothed (h0) | 0.20 | 0.51 | -0.42 | 0.07 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.32 | -0.05 | 0.07 | -0.01 | -0.65 | -0.07 | -0.48 | -0.05 | 0.34 | 0.41 | 0.44 | 0.42 | -0.25 | 0.65 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.20 | -0.19% | 0.51% | 4.0% |
| 2 | -0.08 | 0.13 | -0.23% | 0.35% | 2.8% |
| 5 | -0.13 | 0.06 | -0.38% | 0.31% | 2.5% |
| 10 | -0.17 | 0.02 | -0.50% | 0.29% | 2.3% |
| 20 | -0.21 | -0.03 | -0.60% | 0.28% | 2.2% |
| 40 | -0.24 | -0.06 | -0.68% | 0.27% | 2.1% |
| 60 | -0.24 | -0.06 | -0.68% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.24 | -0.26 | -0.28 | -0.28 | -0.29 | -0.30 | -0.30 | -0.31 | -0.31 | -0.31 | -0.33 | -0.34 | -0.35 | -0.35 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.58 | 0.20 | 0.58 | 0.20 | 0.58 | 0.20 |
| 2013 | 0.54 | 1.57 | 1.13 | 1.57 | 1.13 | 1.57 | 1.13 |
| 2014 | 0.77 | 2.25 | 1.86 | 2.25 | 1.86 | 2.25 | 1.86 |
| 2015 | -0.44 | 0.11 | -0.27 | 0.11 | -0.27 | 0.11 | -0.27 |
| 2016 | 0.54 | 2.14 | 1.78 | 2.14 | 1.78 | 2.14 | 1.78 |
| 2017 | -0.55 | -0.82 | -1.15 | -0.82 | -1.15 | -0.82 | -1.15 |
| 2018 | -0.78 | -1.09 | -1.38 | -1.09 | -1.38 | -1.09 | -1.38 |
| 2019 | -0.94 | -0.54 | -0.77 | -0.54 | -0.77 | -0.54 | -0.77 |
| 2020 | -1.36 | -1.18 | -1.36 | -1.18 | -1.36 | -1.18 | -1.36 |
| 2021 | 0.14 | 1.18 | 1.01 | 1.18 | 1.01 | 1.18 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 75% of the gross P&L (13% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.54% against 0.57%).
- Against the market: long side 0.66% a year (Sharpe 0.47), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 115%. Raw: long 8.54%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.48% | 0.49 | 0.32 |
| mid | 14% | 0.08% | 0.05 | 0.34 |
| high | 2% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.106% | -18.5% | 565 |
| TSLA@2010-06-29 | TSLA | -0.068% | -11.8% | 2478 |
| TWP@2004-01-02 | TREX | -0.058% | -10.1% | 2471 |
| MPWR@2004-11-19 | MPWR | -0.057% | -10.0% | 2468 |
| CVNA@2017-04-28 | CVNA | -0.053% | -9.3% | 903 |
| MGNX@2013-10-10 | MGNX | 0.052% | 9.2% | 1742 |
| DPZ@2004-07-13 | DPZ | -0.048% | -8.3% | 2477 |
| RGEN@2004-01-02 | RGEN | -0.048% | -8.3% | 1911 |
| CPRT@2004-01-02 | CPRT | -0.047% | -8.3% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.047% | -8.3% | 2468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00260 | 151.2% | -0.3933% | -6.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00180 | 170.8% | 0.3082% | 5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00163 | 172.2% | -0.2805% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2322% | 4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00166 | 130.4% | 0.2161% | 3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00121 | 168.1% | 0.2026% | 3.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00171 | 98.0% | 0.1680% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1639% | 2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00136 | 120.1% | -0.1632% | -2.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00175 | 92.4% | 0.1616% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.23 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **67,209**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
