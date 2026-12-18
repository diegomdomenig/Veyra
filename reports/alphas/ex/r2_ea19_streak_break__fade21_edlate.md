# r2_ea19_streak_break__fade21_edlate

EA19 DIAGNOSTIC (decision 2, not tradable): __fade21 on records last edited more than two years after the release.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.31 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 35% / 1% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0160 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 0.4% |
| cost-model cost a year | 0.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.34 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.27 | -0.08 |
| residual Sharpe after momentum and reversal | 0.29 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.35 |
| rank IC x 100 | -0.54 | 0.46 |
| IC t-stat | -0.68 | 0.56 |
| P&L t-stat, gross, unsmoothed | -0.80 | -0.29 |
| Sharpe, gross, best-net half-life | 0.29 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.29 | **0.29** | 0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.27 | -0.28 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.03 | 0.05 | -0.01 | -0.05 | 0.02 | 0.01 | 0.00 | 0.00 | -0.01 | -0.01 | 0.01 | 0.00 | -0.02 | 0.01 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.27 | -0.13% | 0.07% | 0.6% |
| 2 | -0.43 | -0.19 | -0.12% | 0.06% | 0.5% |
| 5 | -0.36 | -0.16 | -0.13% | 0.06% | 0.5% |
| 10 | -0.15 | 0.03 | -0.07% | 0.07% | 0.5% |
| 20 | 0.09 | 0.23 | 0.07% | 0.08% | 0.6% |
| 40 | 0.17 | 0.29 | 0.12% | 0.05% | 0.4% |
| 60 | 0.15 | 0.28 | 0.12% | 0.05% | 0.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.50 | -0.64 | -0.53 | -0.73 | -1.10 | 0.18 | 0.15 | 0.77 | 0.92 | 1.23 | 0.35 | 0.96 | 0.62 | 1.27 | 1.39 | 1.17 | 0.81 | 0.50 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.03 | -0.83 | -1.03 | -1.17 | -1.64 | -0.83 | -1.03 |
| 2014 | -1.11 | 0.78 | 0.50 | -0.28 | -1.22 | 0.78 | 0.50 |
| 2015 | nan | 1.10 | 0.95 | n/a | n/a | 1.10 | 0.95 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.29

- Top 1% of name-days: 123% of the gross P&L (35% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.22% against 0.21%).
- Against the market: long side 0.22% a year (Sharpe 0.34), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 1.08%, short -0.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.03% | 0.08 | 0.03 |
| mid | 116% | 0.24% | 0.50 | 0.05 |
| high | -31% | -0.07% | -0.19 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRK@2004-01-02 | CRK | 0.113% | 54.4% | 324 |
| SZI@2004-05-12 | XPO | -0.085% | -40.9% | 343 |
| ZBRA@2004-01-02 | ZBRA | -0.075% | -36.4% | 343 |
| MOH@2004-01-02 | MOH | 0.066% | 31.9% | 343 |
| BTU@2004-01-02 | BTU | -0.056% | -26.9% | 343 |
| RENT@2004-01-02 | RENT | -0.050% | -24.2% | 90 |
| USNA@2004-01-02 | USNA | 0.046% | 22.4% | 343 |
| HBI@2006-09-06 | HBI | 0.046% | 22.3% | 343 |
| DBD@2004-01-02 | DBD | -0.045% | -21.6% | 343 |
| DOX@2004-01-02 | DOX | 0.041% | 19.9% | 343 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-06 | RENT@2004-01-02 | RENT | 0.02093 | -29.7% | -0.6212% | -30.1% |  |
| 2014-02-19 | ZBRA@2004-01-02 | ZBRA | -0.01869 | 14.3% | -0.2674% | -12.9% |  |
| 2013-12-02 | IR@2004-01-02 | IR | 0.01076 | -22.2% | -0.2388% | -11.6% |  |
| 2014-04-25 | DV@2004-01-02 | DV | 0.01619 | 13.9% | 0.2258% | 10.9% |  |
| 2014-01-24 | IGT@2004-01-02 | IGT | 0.01525 | -14.8% | -0.2255% | -10.9% |  |
| 2014-10-29 | USNA@2004-01-02 | USNA | 0.00917 | 22.4% | 0.2052% | 9.9% |  |
| 2014-04-30 | HURN@2004-10-13 | HURN | 0.01410 | 13.8% | 0.1945% | 9.4% |  |
| 2015-02-11 | RENT@2004-01-02 | RENT | 0.02096 | 9.2% | 0.1925% | 9.3% |  |
| 2014-01-22 | HURN@2004-10-13 | HURN | 0.01660 | 11.5% | 0.1907% | 9.2% |  |
| 2013-12-09 | SYY@2004-01-02 | SYY | -0.01878 | 9.6% | -0.1812% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: -56% of the gross P&L (44% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.06% against -0.06%).
- Against the market: long side -0.07% a year (Sharpe -0.29), short side 0.01% (Sharpe 0.04; positive = its names lagged the market); long share 113%. Raw: long 0.33%, short -0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 139% | -0.08% | -0.53 | 0.00 |
| mid | 22% | -0.01% | -0.07 | 0.01 |
| high | -61% | 0.04% | 0.20 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DBD@2004-01-02 | DBD | -0.028% | 46.8% | 49 |
| VNTV@2012-03-22 | VNTV | 0.023% | -39.2% | 49 |
| NBR@2004-01-02 | NBR | -0.016% | 26.5% | 49 |
| SWKS@2004-01-02 | SWKS | 0.016% | -26.5% | 49 |
| NXST@2004-01-02 | NXST | 0.015% | -24.9% | 49 |
| REGN@2004-01-02 | REGN | 0.015% | -24.7% | 49 |
| MYGN@2004-01-02 | MYGN | -0.014% | 24.1% | 49 |
| IBKR@2007-05-04 | IBKR | -0.013% | 22.7% | 49 |
| HUM@2004-01-02 | HUM | 0.013% | -22.4% | 49 |
| INCY@2004-01-02 | INCY | -0.012% | 20.9% | 49 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-24 | HUM@2004-01-02 | HUM | 0.01856 | 10.6% | 0.1963% | -33.2% |  |
| 2014-11-10 | MYGN@2004-01-02 | MYGN | 0.02092 | -6.0% | -0.1253% | 21.2% |  |
| 2014-11-13 | VSAT@2004-01-02 | VSAT | -0.02016 | 5.0% | -0.1014% | 17.1% |  |
| 2013-11-08 | BPFH@2004-01-02 | BPFH | -0.01933 | 5.2% | -0.1000% | 16.9% |  |
| 2014-05-27 | FE@2004-01-02 | FE | 0.01752 | 5.6% | 0.0974% | -16.5% |  |
| 2013-11-15 | SZI@2004-05-12 | XPO | -0.01654 | 5.7% | -0.0939% | 15.9% |  |
| 2014-11-14 | RENT@2004-01-02 | RENT | 0.02131 | 4.4% | 0.0937% | -15.8% |  |
| 2014-11-11 | RENT@2004-01-02 | RENT | 0.02127 | -4.3% | -0.0922% | 15.6% |  |
| 2013-11-18 | DBD@2004-01-02 | DBD | -0.01787 | 5.1% | -0.0911% | 15.4% |  |
| 2013-11-08 | SIVB@2004-01-02 | SIVB | -0.01941 | 4.6% | -0.0901% | 15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.16 | 1.08 |

## Trials

Trials in this window, every evaluation counted: **51,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
