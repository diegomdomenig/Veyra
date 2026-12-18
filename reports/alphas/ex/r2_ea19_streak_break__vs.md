# r2_ea19_streak_break__vs

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; held 42 sessions; inverse-volatility sizing.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.10 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.15 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 29% / 31% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.28 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.01 | 0.16 |
| residual Sharpe after momentum and reversal | 0.10 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.25 |
| rank IC x 100 | 0.36 | 0.31 |
| IC t-stat | 1.99 | 1.87 |
| P&L t-stat, gross, unsmoothed | 0.03 | 0.49 |
| Sharpe, gross, best-net half-life | 0.17 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.17 | **0.10** | 0.07 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.01 | -0.08 | 0.03 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.10 | 0.00 | -0.03 | 0.02 | 0.17 | -0.01 | -0.03 | 0.08 | -0.07 | -0.04 | -0.09 | 0.01 | 0.07 | 0.06 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.01 | -1.42% | 1.26% | 10.0% |
| 2 | -0.77 | -0.11 | -1.29% | 0.92% | 7.3% |
| 5 | -0.73 | -0.15 | -1.24% | 0.79% | 6.3% |
| 10 | -0.32 | 0.10 | -0.57% | 0.54% | 4.3% |
| 20 | -0.23 | 0.17 | -0.38% | 0.46% | 3.6% |
| 40 | -0.35 | 0.05 | -0.53% | 0.39% | 3.1% |
| 60 | -0.52 | -0.11 | -0.73% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.32 | 0.35 | 0.35 | 0.41 | 0.39 | 0.29 | 0.33 | 0.45 | 0.46 | 0.39 | 0.37 | 0.27 | 0.33 | 0.25 | 0.26 | 0.24 | 0.25 | 0.11 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.59 | -0.55 | -0.90 | 0.62 | 0.02 | -0.55 | -0.90 |
| 2014 | 0.63 | -1.03 | -1.59 | 0.05 | -1.10 | -1.03 | -1.59 |
| 2015 | -0.18 | -0.52 | -0.92 | 0.71 | -0.28 | -0.52 | -0.92 |
| 2016 | -0.00 | 0.06 | -0.41 | -0.14 | -1.01 | 0.06 | -0.41 |
| 2017 | 0.74 | -0.81 | -1.41 | -0.43 | -1.63 | -0.81 | -1.41 |
| 2018 | 0.56 | 0.52 | 0.10 | -0.32 | -1.24 | 0.52 | 0.10 |
| 2019 | 1.18 | -0.10 | -0.65 | 0.81 | -0.37 | -0.10 | -0.65 |
| 2020 | -0.06 | 1.03 | 0.72 | -0.67 | -1.32 | 1.03 | 0.72 |
| 2021 | 0.43 | 1.67 | 1.27 | 0.22 | -0.70 | 1.67 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.17

- Top 1% of name-days: 79% of the gross P&L (29% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.25% against 0.29%).
- Against the market: long side 0.40% a year (Sharpe 0.27), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 143%. Raw: long 6.33%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.20% | -0.19 | 0.26 |
| mid | 51% | 0.15% | 0.13 | 0.28 |
| high | 120% | 0.35% | 0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | -0.067% | -23.4% | 442 |
| OSUR@2004-01-02 | OSUR | -0.066% | -22.9% | 1177 |
| BWLD@2004-01-02 |  | 0.061% | 21.3% | 1157 |
| TLRY@2018-07-19 | TLRY | 0.056% | 19.4% | 588 |
| STZ@2004-01-02 | STZ | -0.055% | -19.2% | 2124 |
| BOKF@2004-01-02 | BOKF | 0.055% | 19.0% | 2124 |
| X@2004-01-02 | X | 0.054% | 18.7% | 2124 |
| ABX@2004-01-02 | GOLD | 0.054% | 18.6% | 2124 |
| BCEI@2011-12-15 |  | -0.053% | -18.2% | 1428 |
| VRX@2004-01-02 | BHC | 0.052% | 17.9% | 2124 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00675 | 65.4% | -0.4415% | -15.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00868 | -44.4% | 0.3858% | 13.4% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00435 | -72.3% | -0.3145% | -10.9% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | -0.00846 | 31.1% | -0.2626% | -9.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00340 | -75.5% | 0.2564% | 8.9% |  |
| 2016-01-28 | OSIS@2004-01-02 | OSIS | -0.00739 | -31.8% | 0.2347% | 8.1% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.00695 | 33.5% | -0.2325% | -8.1% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.00781 | -29.7% | 0.2317% | 8.0% |  |
| 2020-03-09 | BOKF@2004-01-02 | BOKF | -0.00900 | -25.5% | 0.2298% | 8.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.00577 | -39.7% | 0.2288% | 7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -2313% of the gross P&L (38% of the absolute contributions); top 10 names: 1009%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.06% against 0.02%).
- Against the market: long side 0.40% a year (Sharpe 0.25), short side -0.37% (Sharpe -0.20; positive = its names lagged the market); long share 1547%. Raw: long 5.42%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3531% | -0.56% | -0.49 | 0.21 |
| mid | -143% | -0.02% | -0.02 | 0.23 |
| high | 3774% | 0.60% | 0.59 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVT@2013-08-09 |  | -0.101% | -633.7% | 239 |
| GPAC@2015-10-29 | PRPL | -0.070% | -440.2% | 377 |
| BOKF@2004-01-02 | BOKF | 0.065% | 411.0% | 1770 |
| PPG@2004-01-02 | PPG | 0.063% | 398.5% | 1770 |
| OSUR@2004-01-02 | OSUR | -0.062% | -389.4% | 992 |
| BA@2004-01-02 | BA | 0.055% | 346.3% | 1770 |
| FITB@2004-01-02 | FITB | 0.053% | 335.3% | 1770 |
| VREX@2017-01-30 | VREX | 0.053% | 334.0% | 677 |
| MHO@2004-01-02 | MHO | 0.051% | 323.9% | 1770 |
| FDX@2004-01-02 | FDX | 0.051% | 323.7% | 1770 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01353 | 65.4% | -0.8847% | -557.1% |  |
| 2017-02-02 | MJN@2009-02-11 | MJN | -0.02098 | 21.4% | -0.4492% | -282.9% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | 0.01334 | 30.7% | 0.4101% | 258.2% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | -0.02672 | 13.4% | -0.3592% | -226.2% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00774 | 44.1% | -0.3410% | -214.8% |  |
| 2020-11-09 | AXP@2004-01-02 | AXP | -0.01540 | 21.4% | -0.3294% | -207.4% |  |
| 2015-07-07 | DEPO@2004-01-02 | DEPO | -0.00788 | 38.7% | -0.3046% | -191.9% |  |
| 2020-10-08 | ONNN@2004-01-02 | ON | 0.02630 | 11.5% | 0.3030% | 190.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00377 | 78.7% | 0.2968% | 186.9% |  |
| 2020-11-09 | JJSF@2004-01-02 | JJSF | 0.01988 | 14.4% | 0.2873% | 180.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.26 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **49,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
