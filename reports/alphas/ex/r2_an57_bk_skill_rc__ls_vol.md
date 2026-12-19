# r2_an57_bk_skill_rc__ls_vol

As ls with the volatility-scaled skill.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / 75% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.24 |
| residual Sharpe after momentum and reversal | 0.34 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.32 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.27 | 0.46 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.79 |
| Sharpe, gross, best-net half-life | 0.19 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.63 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.34** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.29 | 0.34 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.03 | -0.03 | -0.01 | -0.04 | 0.05 | 0.05 | 0.01 | 0.04 | -0.01 | -0.07 | -0.02 | -0.01 | -0.04 | 0.02 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.29 | -1.39% | 1.66% | 13.2% |
| 2 | -0.65 | 0.19 | -1.10% | 1.18% | 9.3% |
| 5 | -0.69 | 0.05 | -1.12% | 0.95% | 7.5% |
| 10 | -0.86 | -0.19 | -1.30% | 0.77% | 6.1% |
| 20 | -0.99 | -0.38 | -1.39% | 0.60% | 4.8% |
| 40 | -1.10 | -0.56 | -1.46% | 0.47% | 3.7% |
| 60 | -1.14 | -0.62 | -1.47% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | -0.02 | 0.00 | -0.01 | -0.00 | 0.00 | 0.00 | 0.02 | -0.00 | 0.03 | 0.00 | -0.02 | -0.01 | -0.04 | -0.01 | -0.03 | -0.04 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.92 | -0.08 | 0.92 | -0.08 | 0.80 | 0.02 |
| 2013 | 0.04 | 0.73 | -0.53 | 0.73 | -0.53 | 0.33 | -0.64 |
| 2014 | -0.02 | 0.53 | -0.58 | 0.53 | -0.58 | 0.45 | -0.40 |
| 2015 | 0.01 | 1.28 | 0.10 | 1.28 | 0.10 | 0.80 | -0.13 |
| 2016 | 0.05 | 0.74 | -0.29 | 0.74 | -0.29 | 0.40 | -0.42 |
| 2017 | 0.16 | -0.08 | -1.34 | -0.08 | -1.34 | -0.06 | -1.03 |
| 2018 | -0.24 | -1.79 | -3.02 | -1.79 | -3.02 | -1.44 | -2.41 |
| 2019 | -0.01 | 0.02 | -0.99 | 0.02 | -0.99 | 0.38 | -0.40 |
| 2020 | 0.15 | 0.56 | -0.38 | 0.56 | -0.38 | 0.05 | -0.72 |
| 2021 | -0.14 | -0.14 | -1.03 | -0.14 | -1.03 | 0.00 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.61% against 0.52%).
- Against the market: long side 0.72% a year (Sharpe 0.46), short side -0.19% (Sharpe -0.12; positive = its names lagged the market); long share 136%. Raw: long 8.59%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.20% | 0.22 | 0.16 |
| mid | -51% | -0.27% | -0.23 | 0.31 |
| high | 114% | 0.60% | 0.45 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.078% | 14.9% | 1099 |
| RAX@2008-08-08 | RAX | 0.067% | 12.7% | 850 |
| X@2004-01-02 | X | 0.065% | 12.5% | 1674 |
| W@2014-10-02 | W | 0.063% | 12.1% | 1111 |
| ARIA@2004-01-02 |  | 0.062% | 11.7% | 348 |
| BOLD@2016-07-20 |  | 0.061% | 11.6% | 205 |
| EV@2004-01-02 | EV | -0.059% | -11.2% | 1086 |
| OAS@2010-06-17 | OAS | 0.057% | 10.9% | 1422 |
| MWK@2019-06-12 | ATER | 0.055% | 10.5% | 65 |
| SOLR@2008-07-24 |  | -0.054% | -10.4% | 261 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00488 | 106.0% | 0.5169% | 9.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00573 | 74.6% | 0.4272% | 8.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00313 | 112.4% | -0.3517% | -6.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00566 | -59.5% | 0.3367% | 6.4% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00499 | -66.0% | 0.3291% | 6.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00342 | -92.8% | -0.3177% | -6.1% | yes |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00504 | 62.4% | 0.3143% | 6.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00349 | -87.3% | -0.3051% | -5.8% | yes |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00512 | 54.5% | -0.2791% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00202 | 134.8% | -0.2722% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **93,683**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
