# r2_an57_bk_skill_rc__ls

Long-short in skill: x = a * (2p - 1), following the top half and fading the bottom half.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 9.4% |
| cost-model cost a year | 2.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.52 |
| residual Sharpe after momentum and reversal | 0.62 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.58 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.96 | 1.18 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.79 |
| Sharpe, gross, best-net half-life | 0.54 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.28 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.62** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.62 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.04 | -0.04 | -0.01 | -0.03 | 0.03 | 0.05 | -0.01 | 0.03 | -0.01 | -0.05 | -0.03 | 0.00 | -0.05 | 0.02 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.59 | -0.85% | 1.66% | 13.2% |
| 2 | -0.30 | 0.54 | -0.51% | 1.18% | 9.4% |
| 5 | -0.35 | 0.38 | -0.57% | 0.95% | 7.6% |
| 10 | -0.58 | 0.08 | -0.90% | 0.77% | 6.1% |
| 20 | -0.81 | -0.22 | -1.17% | 0.60% | 4.8% |
| 40 | -0.99 | -0.45 | -1.32% | 0.47% | 3.8% |
| 60 | -1.02 | -0.51 | -1.33% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.00 | 0.03 | 0.01 | 0.02 | -0.00 | -0.01 | 0.00 | 0.01 | -0.00 | -0.03 | -0.03 | -0.04 | -0.04 | -0.03 | -0.05 | -0.07 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.04 | -0.97 | 0.04 | -0.97 | 0.16 | -0.63 |
| 2013 | -0.02 | 0.74 | -0.49 | 0.74 | -0.49 | 0.29 | -0.66 |
| 2014 | -0.13 | 1.26 | 0.13 | 1.26 | 0.13 | 1.48 | 0.57 |
| 2015 | 0.14 | 1.77 | 0.59 | 1.77 | 0.59 | 1.06 | 0.14 |
| 2016 | 0.07 | 0.47 | -0.61 | 0.47 | -0.61 | 0.51 | -0.34 |
| 2017 | 0.26 | 0.72 | -0.47 | 0.72 | -0.47 | 0.76 | -0.15 |
| 2018 | -0.04 | -0.17 | -1.33 | -0.17 | -1.33 | -0.14 | -1.05 |
| 2019 | -0.06 | -0.40 | -1.40 | -0.40 | -1.40 | -0.10 | -0.88 |
| 2020 | 0.21 | 1.35 | 0.48 | 1.35 | 0.48 | 0.89 | 0.18 |
| 2021 | 0.07 | 0.19 | -0.71 | 0.19 | -0.71 | 0.56 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 39% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.09% against 1.06%).
- Against the market: long side 1.07% a year (Sharpe 0.68), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.93%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.27% | 0.29 | 0.16 |
| mid | 6% | 0.06% | 0.05 | 0.31 |
| high | 69% | 0.73% | 0.55 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.082% | 7.7% | 1639 |
| SPWRA@2008-09-30 | SPWR | 0.081% | 7.7% | 1063 |
| GME@2004-01-02 | GME | -0.080% | -7.6% | 982 |
| FOLD@2007-05-31 | FOLD | 0.067% | 6.3% | 364 |
| HAL@2004-01-02 | HAL | -0.066% | -6.2% | 1509 |
| ARIA@2004-01-02 |  | 0.064% | 6.0% | 348 |
| AVII@2004-01-02 | SRPT | 0.063% | 6.0% | 1039 |
| MWK@2019-06-12 | ATER | 0.062% | 5.8% | 65 |
| XEC@2004-01-02 |  | 0.062% | 5.8% | 1578 |
| DK@2006-05-04 | DK | -0.062% | -5.8% | 1665 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00335 | 134.8% | -0.4521% | -4.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00551 | 74.6% | 0.4111% | 3.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00539 | -66.0% | 0.3557% | 3.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00314 | 106.0% | 0.3326% | 3.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00557 | -59.5% | 0.3316% | 3.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00519 | 62.4% | 0.3235% | 3.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00285 | 112.4% | -0.3205% | -3.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00453 | 70.5% | 0.3193% | 3.0% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00565 | -53.5% | 0.3024% | 2.8% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00549 | 54.5% | -0.2990% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.00 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,487**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
