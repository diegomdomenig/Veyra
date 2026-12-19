# r2_ps2_rev_three_leg__1530_leg_b_bot

Minus the open -> VWAP leg (3 days, d = t to 15:30) within the less liquid half.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.17 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.96 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 16.1% |
| cost-model cost a year | 7.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.53% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.52 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.49 |
| residual Sharpe after momentum and reversal | 0.48 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.55 |
| rank IC x 100 | 0.27 | 0.23 |
| IC t-stat | 2.54 | 2.05 |
| P&L t-stat, gross, unsmoothed | 2.37 | 1.52 |
| Sharpe, gross, best-net half-life | 0.56 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.48** | 0.04 | 0.55 | 0.37 |
| unsmoothed (h0) | 0.88 | 0.48 | 0.04 | 0.55 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.35 | 0.07 | -0.13 | 0.07 | 0.24 | -0.24 | -0.63 | -0.03 | -0.27 | 0.12 | 0.23 | 0.11 | 0.16 | 0.01 | 0.55 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 0.88 | -7.30% | 10.00% | 79.4% |
| 2 | -0.91 | 0.74 | -3.26% | 5.67% | 45.0% |
| 5 | -0.49 | 0.69 | -1.71% | 3.89% | 30.9% |
| 10 | -0.24 | 0.67 | -0.81% | 2.83% | 22.4% |
| 20 | -0.14 | 0.56 | -0.47% | 2.03% | 16.1% |
| 40 | -0.19 | 0.34 | -0.62% | 1.48% | 11.7% |
| 60 | -0.26 | 0.20 | -0.85% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | -0.08 | -0.09 | -0.13 | -0.14 | -0.11 | -0.03 | -0.09 | -0.15 | -0.19 | 0.02 | 0.14 | 0.09 | 0.01 | -0.06 | -0.14 | -0.00 | 0.03 | -0.00 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.96 | -2.74 | 2.96 | -2.74 | 2.32 | 1.21 |
| 2013 | 0.43 | 2.41 | -3.78 | 2.41 | -3.78 | -0.07 | -1.38 |
| 2014 | 0.05 | -0.39 | -4.81 | -0.39 | -4.81 | -0.79 | -1.58 |
| 2015 | 0.10 | 0.11 | -3.99 | 0.11 | -3.99 | -0.54 | -1.34 |
| 2016 | 0.47 | 1.57 | -2.37 | 1.57 | -2.37 | 0.41 | -0.42 |
| 2017 | 0.16 | 0.14 | -4.68 | 0.14 | -4.68 | 0.51 | -0.52 |
| 2018 | 0.48 | 2.69 | -2.18 | 2.69 | -2.18 | -0.20 | -1.21 |
| 2019 | -0.20 | -2.06 | -6.40 | -2.06 | -6.40 | 0.33 | -0.62 |
| 2020 | 0.59 | 1.69 | 0.32 | 1.69 | 0.32 | 1.34 | 1.00 |
| 2021 | 0.20 | 0.70 | -2.02 | 0.70 | -2.02 | 1.60 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.04% against 2.95%).
- Against the market: long side 1.40% a year (Sharpe 0.57), short side 1.56% (Sharpe 0.67; positive = its names lagged the market); long share 47%. Raw: long 9.28%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 2.81% | 1.22 | 0.66 |
| mid | 5% | 0.15% | 0.09 | 0.34 |
| high | 0% | 0.00% | 0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.066% | -2.2% | 297 |
| SUPN@2012-05-01 | SUPN | 0.061% | 2.1% | 1482 |
| ASPS@2009-08-10 | ASPS | -0.059% | -2.0% | 1848 |
| HNI@2004-01-02 | HNI | 0.054% | 1.8% | 2517 |
| SAH@2004-01-02 | SAH | 0.047% | 1.6% | 2517 |
| ROLL@2005-08-10 | ROLL | 0.045% | 1.5% | 2456 |
| MBI@2004-01-02 | MBI | -0.043% | -1.5% | 1710 |
| KELYA@2004-01-02 | KELYA | 0.042% | 1.4% | 2309 |
| SKYW@2004-01-02 | SKYW | 0.042% | 1.4% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.041% | 1.4% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4161% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 230.9% | -0.3176% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00175 | 145.0% | 0.2531% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00136 | 170.8% | 0.2327% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00169 | 130.0% | -0.2197% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00186 | 112.4% | -0.2094% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00185 | 110.5% | 0.2049% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00105 | 193.5% | 0.2028% | 0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00234 | 85.3% | -0.1992% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1988% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.12 | -0.56 |

## Trials

Trials in this window, every evaluation counted: **77,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
