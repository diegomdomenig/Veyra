# r2_ea19_streak_break__fade21_z

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; held 21 sessions; z-scored (the run length sizes the position).

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 44% / 4% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -1.01 |
| IC t-stat (Newey-West, 10 lags) | -2.16 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0056 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.41 |
| residual Sharpe after momentum and reversal | 0.69 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.42 |
| rank IC x 100 | -0.52 | -0.67 |
| IC t-stat | -2.16 | -3.19 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.43 |
| Sharpe, gross, best-net half-life | 0.43 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.04 |
| best-net half-life | 10 | 60 |
| style R² | 0.03 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.69** | -0.02 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.58 | 0.69 | -0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.11 | 0.03 | -0.01 | -0.04 | -0.04 | 0.11 | 0.02 | -0.04 | 0.02 | -0.00 | 0.04 | -0.01 | -0.04 | 0.03 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.58 | -0.08% | 1.15% | 9.2% |
| 2 | -0.10 | 0.41 | -0.19% | 0.86% | 6.8% |
| 5 | -0.05 | 0.43 | -0.09% | 0.76% | 6.0% |
| 10 | -0.00 | 0.43 | -0.01% | 0.69% | 5.5% |
| 20 | -0.30 | 0.03 | -0.60% | 0.44% | 3.5% |
| 40 | -0.16 | 0.15 | -0.28% | 0.33% | 2.6% |
| 60 | -0.01 | 0.31 | -0.01% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.39 | -0.48 | -0.37 | -0.35 | -0.33 | -0.23 | -0.41 | -0.34 | -0.50 | -0.34 | -0.17 | -0.11 | -0.12 | -0.01 | -0.12 | -0.18 | -0.14 | -0.26 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.13 | -0.85 | -1.37 | -0.85 | -1.37 | 0.10 | -0.23 |
| 2014 | -0.69 | -0.35 | -1.32 | -0.35 | -1.32 | 0.20 | -0.34 |
| 2015 | -0.06 | 1.13 | 0.29 | 1.13 | 0.29 | 0.24 | -0.31 |
| 2016 | -0.54 | -0.51 | -1.33 | -0.51 | -1.33 | 0.14 | -0.35 |
| 2017 | -1.21 | 0.35 | -0.37 | 0.35 | -0.37 | 0.43 | -0.06 |
| 2018 | -1.06 | 0.29 | -0.53 | 0.29 | -0.53 | 0.26 | -0.18 |
| 2019 | -1.43 | 1.16 | 0.27 | 1.16 | 0.27 | -0.21 | -0.79 |
| 2020 | 0.87 | 2.10 | 1.72 | 2.10 | 1.72 | 1.55 | 1.19 |
| 2021 | -0.25 | 0.29 | -0.44 | 0.29 | -0.44 | 0.67 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 122% of the gross P&L (44% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.13% against 1.18%).
- Against the market: long side 1.18% a year (Sharpe 0.69), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 3.49%, short -2.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.14% | 0.10 | 0.13 |
| mid | 115% | 1.35% | 0.97 | 0.14 |
| high | -26% | -0.31% | -0.35 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | -0.106% | -9.0% | 561 |
| REVG@2017-01-27 | REVG | 0.102% | 8.6% | 288 |
| ASPS@2009-08-10 | ASPS | 0.101% | 8.6% | 870 |
| ESPR@2013-06-26 | ESPR | 0.100% | 8.5% | 843 |
| AGIO@2013-07-24 | AGIO | -0.091% | -7.7% | 893 |
| CXO@2007-08-03 | CXO | 0.082% | 6.9% | 893 |
| GKOS@2015-06-25 | GKOS | 0.080% | 6.8% | 642 |
| PTEN@2004-01-02 | PTEN | -0.075% | -6.4% | 814 |
| KNL@2004-12-14 |  | -0.074% | -6.3% | 955 |
| VRX@2004-01-02 | BHC | -0.074% | -6.3% | 1009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01444 | 74.1% | 1.0708% | 9.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01237 | 65.2% | -0.8064% | -6.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01238 | 60.8% | -0.7531% | -6.4% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01567 | 39.1% | 0.6121% | 5.2% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00946 | -60.5% | -0.5728% | -4.9% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | 0.01595 | 35.4% | 0.5647% | 4.8% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01212 | -45.4% | 0.5504% | 4.7% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | 0.01166 | 45.3% | 0.5281% | 4.5% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.01307 | 40.3% | 0.5269% | 4.5% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | -0.01346 | 39.1% | -0.5269% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.28 | -0.91 |

## Trials

Trials in this window, every evaluation counted: **50,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
