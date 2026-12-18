# r2_ea19_streak_break__fade21_miss

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; the broken beat runs only (long side); held 21 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 275% / 40% / 6% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0047 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 6.1% |
| cost-model cost a year | 3.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.62 |
| residual Sharpe after momentum and reversal | 0.70 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.62 |
| rank IC x 100 | -0.30 | -0.27 |
| IC t-stat | -1.07 | -1.03 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.89 |
| Sharpe, gross, best-net half-life | 0.58 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.70** | -0.03 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.58 | 0.70 | -0.03 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.06 | -0.11 | 0.16 | -0.10 | -0.04 | -0.09 | 0.17 | -0.02 | 0.05 | 0.04 | 0.04 | 0.03 | 0.01 | -0.06 | 0.08 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.58 | 0.07% | 0.77% | 6.1% |
| 2 | -0.19 | 0.26 | -0.30% | 0.61% | 4.8% |
| 5 | -0.25 | 0.17 | -0.40% | 0.57% | 4.5% |
| 10 | -0.30 | 0.11 | -0.52% | 0.57% | 4.5% |
| 20 | -0.39 | -0.04 | -0.75% | 0.47% | 3.8% |
| 40 | -0.39 | -0.07 | -0.62% | 0.30% | 2.4% |
| 60 | -0.40 | -0.07 | -0.57% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.41 | -0.48 | -0.47 | -0.58 | -0.41 | -0.44 | -0.52 | -0.55 | -0.36 | -0.41 | -0.40 | -0.43 | -0.24 | -0.24 | -0.28 | -0.45 | -0.15 | -0.32 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.07 | 0.66 | 0.25 | 0.66 | 0.25 | 0.66 | 0.25 |
| 2014 | 0.31 | 0.49 | -0.39 | 0.49 | -0.39 | 0.49 | -0.39 |
| 2015 | -0.21 | 0.87 | 0.23 | 0.87 | 0.23 | 0.87 | 0.23 |
| 2016 | 0.21 | -0.08 | -0.80 | -0.08 | -0.80 | -0.08 | -0.80 |
| 2017 | -0.31 | 0.93 | 0.41 | 0.93 | 0.41 | 0.93 | 0.41 |
| 2018 | -1.17 | 0.08 | -0.79 | 0.08 | -0.79 | 0.08 | -0.79 |
| 2019 | -1.36 | -0.07 | -0.99 | -0.07 | -0.99 | -0.07 | -0.99 |
| 2020 | 0.80 | 1.68 | 1.34 | 1.68 | 1.34 | 1.68 | 1.34 |
| 2021 | -0.44 | 0.06 | -0.60 | 0.06 | -0.60 | 0.06 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 275% of the gross P&L (40% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.87% against 0.91%).
- Against the market: long side 1.20% a year (Sharpe 0.70), short side -0.29% (Sharpe -0.33; positive = its names lagged the market); long share 131%. Raw: long 2.65%, short -1.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.38% | 0.37 | 0.09 |
| mid | 92% | 0.83% | 0.76 | 0.10 |
| high | -34% | -0.31% | -0.43 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.126% | 13.9% | 616 |
| GKOS@2015-06-25 | GKOS | 0.103% | 11.3% | 487 |
| KNL@2004-12-14 |  | -0.088% | -9.6% | 663 |
| PTEN@2004-01-02 | PTEN | -0.078% | -8.6% | 566 |
| VRX@2004-01-02 | BHC | -0.069% | -7.6% | 714 |
| JBLU@2004-01-02 | JBLU | 0.067% | 7.4% | 714 |
| EXAS@2004-01-02 | EXAS | -0.066% | -7.3% | 714 |
| USCR@2011-02-01 |  | 0.062% | 6.8% | 548 |
| LPI@2011-12-15 | LPI | 0.059% | 6.4% | 484 |
| RRC@2004-01-02 | RRC | -0.058% | -6.4% | 640 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01732 | 74.1% | 1.2845% | 14.1% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01738 | 39.1% | 0.6787% | 7.5% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.01078 | -60.5% | -0.6525% | -7.2% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | 0.01839 | 35.4% | 0.6511% | 7.2% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.01612 | 40.3% | 0.6500% | 7.2% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | 0.01293 | 45.3% | 0.5855% | 6.4% |  |
| 2020-03-24 | BLI@2004-01-02 | BIG | 0.01693 | 32.7% | 0.5540% | 6.1% |  |
| 2020-03-24 | HIBB@2004-01-02 | HIBB | 0.01731 | 31.2% | 0.5408% | 6.0% |  |
| 2021-06-07 | USCR@2011-02-01 | USCR | 0.01796 | 29.3% | 0.5258% | 5.8% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.01557 | 33.5% | 0.5211% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.24 | -0.66 |

## Trials

Trials in this window, every evaluation counted: **50,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
