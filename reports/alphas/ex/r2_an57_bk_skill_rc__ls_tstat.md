# r2_an57_bk_skill_rc__ls_tstat

As ls with the skill as a t-statistic.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 13% / 33% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.47 |
| residual Sharpe after momentum and reversal | 0.49 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.53 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.61 | 1.13 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.58 |
| Sharpe, gross, best-net half-life | 0.40 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.38 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.49** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.49 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.05 | -0.03 | -0.01 | -0.02 | 0.05 | 0.03 | 0.01 | 0.02 | -0.03 | -0.07 | -0.04 | 0.00 | -0.05 | 0.02 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.48 | -1.06% | 1.66% | 13.2% |
| 2 | -0.46 | 0.40 | -0.77% | 1.18% | 9.3% |
| 5 | -0.54 | 0.21 | -0.86% | 0.95% | 7.5% |
| 10 | -0.74 | -0.07 | -1.12% | 0.77% | 6.1% |
| 20 | -0.92 | -0.32 | -1.30% | 0.60% | 4.8% |
| 40 | -1.08 | -0.53 | -1.42% | 0.47% | 3.7% |
| 60 | -1.11 | -0.59 | -1.43% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.00 | 0.00 | -0.00 | -0.02 | -0.03 | -0.04 | -0.05 | -0.06 | -0.05 | -0.07 | -0.08 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.04 | -0.99 | 0.04 | -0.99 | 0.14 | -0.66 |
| 2013 | -0.13 | 0.58 | -0.76 | 0.58 | -0.76 | 0.06 | -0.96 |
| 2014 | -0.00 | 1.47 | 0.29 | 1.47 | 0.29 | 1.74 | 0.80 |
| 2015 | 0.07 | 1.94 | 0.75 | 1.94 | 0.75 | 1.26 | 0.33 |
| 2016 | -0.02 | 0.06 | -1.06 | 0.06 | -1.06 | 0.03 | -0.84 |
| 2017 | 0.16 | 0.83 | -0.38 | 0.83 | -0.38 | 0.86 | -0.07 |
| 2018 | 0.01 | -0.17 | -1.36 | -0.17 | -1.36 | -0.20 | -1.13 |
| 2019 | -0.06 | -0.74 | -1.76 | -0.74 | -1.76 | -0.39 | -1.19 |
| 2020 | 0.24 | 1.29 | 0.40 | 1.29 | 0.40 | 0.78 | 0.06 |
| 2021 | 0.07 | -0.26 | -1.21 | -0.26 | -1.21 | -0.12 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 36% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.90% against 0.85%).
- Against the market: long side 1.01% a year (Sharpe 0.66), short side -0.14% (Sharpe -0.09; positive = its names lagged the market); long share 116%. Raw: long 8.87%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.17% | 0.20 | 0.16 |
| mid | -9% | -0.08% | -0.07 | 0.31 |
| high | 89% | 0.76% | 0.59 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.092% | 10.8% | 1674 |
| DK@2006-05-04 | DK | -0.081% | -9.5% | 1665 |
| SPWRA@2008-09-30 | SPWR | 0.081% | 9.5% | 1105 |
| OIS@2004-01-02 | OIS | 0.066% | 7.8% | 897 |
| ARIA@2004-01-02 |  | 0.063% | 7.4% | 348 |
| AVII@2004-01-02 | SRPT | 0.063% | 7.4% | 1040 |
| GME@2004-01-02 | GME | -0.062% | -7.3% | 982 |
| EV@2004-01-02 | EV | -0.061% | -7.1% | 1086 |
| XEC@2004-01-02 |  | 0.060% | 7.1% | 1598 |
| KORS@2011-12-15 | CPRI | 0.057% | 6.7% | 1258 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00384 | 106.0% | 0.4064% | 4.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00514 | 74.6% | 0.3833% | 4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00261 | 134.8% | -0.3524% | -4.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00532 | -66.0% | 0.3508% | 4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00290 | 112.4% | -0.3262% | -3.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00655 | 48.1% | -0.3152% | -3.7% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00473 | 62.4% | 0.2950% | 3.5% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00484 | 59.3% | 0.2868% | 3.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00515 | 54.5% | -0.2807% | -3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00281 | 99.8% | -0.2807% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.06 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **93,711**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
