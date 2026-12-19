# r2_nw39_channel_reaction_drift__g_leg

Single group LEG (legal): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 35% / 118% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 1.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.20 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | 0.20 |
| residual Sharpe after momentum and reversal | 0.28 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.20 |
| rank IC x 100 | -0.01 | -0.00 |
| IC t-stat | -0.26 | -0.04 |
| P&L t-stat, gross, unsmoothed | -0.82 | 0.65 |
| Sharpe, gross, best-net half-life | 0.26 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.28** | 0.02 | -0.06 | 0.00 |
| unsmoothed (h0) | -0.24 | -0.23 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.01 | -0.01 | -0.01 | 0.02 | 0.02 | 0.05 | 0.01 | 0.08 | -0.01 | 0.00 | -0.04 | 0.04 | 0.01 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.24 | -2.37% | 1.41% | 11.2% |
| 2 | -0.42 | -0.16 | -4.09% | 2.40% | 19.1% |
| 5 | -0.22 | -0.01 | -1.92% | 1.68% | 13.4% |
| 10 | -0.07 | 0.09 | -0.62% | 1.20% | 9.5% |
| 20 | 0.09 | 0.23 | 0.65% | 0.79% | 6.3% |
| 40 | 0.11 | 0.25 | 0.70% | 0.60% | 4.8% |
| 60 | 0.13 | 0.26 | 0.77% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.00 | 0.02 | 0.10 | -0.01 | -0.01 | 0.04 | 0.04 | -0.00 | -0.02 | 0.01 | 0.13 | 0.02 | -0.06 | 0.01 | -0.01 | -0.01 | 0.03 | -0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.01 | 0.81 | -0.24 | -0.62 | 1.01 | 0.81 |
| 2013 | 0.36 | 1.20 | 1.00 | 0.07 | -0.37 | 1.20 | 1.00 |
| 2014 | -0.04 | 0.06 | -0.17 | 0.75 | -0.00 | 0.06 | -0.17 |
| 2015 | 0.20 | 0.45 | 0.33 | -0.00 | -0.37 | 0.45 | 0.33 |
| 2016 | -0.00 | 0.82 | 0.68 | -1.82 | -2.29 | 0.82 | 0.68 |
| 2017 | -0.16 | 0.10 | -0.06 | -0.72 | -1.08 | 0.10 | -0.06 |
| 2018 | -0.17 | 0.99 | 0.85 | -0.47 | -1.00 | 0.99 | 0.85 |
| 2019 | -0.02 | -0.66 | -0.80 | -0.89 | -1.13 | -0.66 | -0.80 |
| 2020 | -0.38 | -0.45 | -0.53 | n/a | n/a | -0.45 | -0.53 |
| 2021 | -0.06 | -0.02 | -0.13 | -0.94 | -1.17 | -0.02 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 43% of the gross P&L (35% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.64% against 1.55%).
- Against the market: long side 0.20% a year (Sharpe 0.04), short side 1.40% (Sharpe 0.26; positive = its names lagged the market); long share 12%. Raw: long 7.79%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.78% | 0.25 | 0.15 |
| mid | -32% | -0.49% | -0.14 | 0.23 |
| high | 82% | 1.27% | 0.29 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCAU@2014-10-13 | STLA | -0.959% | -61.8% | 1356 |
| VRX@2004-01-02 | BHC | 0.920% | 59.3% | 1233 |
| ACOR@2006-02-10 | ACOR | 0.587% | 37.8% | 1929 |
| TSLA@2010-06-29 | TSLA | 0.566% | 36.5% | 2224 |
| KRYS@2017-09-20 | KRYS | -0.454% | -29.3% | 228 |
| MJES@2005-01-26 | PTE | 0.417% | 26.9% | 272 |
| BA@2004-01-02 | BA | 0.392% | 25.3% | 2485 |
| TRUE@2014-05-16 | TRUE | 0.389% | 25.1% | 1076 |
| QDEL@2004-01-02 | QDEL | -0.345% | -22.3% | 684 |
| WKHS@2016-01-07 | WKHS | 0.320% | 20.6% | 137 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.11867 | 44.0% | -5.2182% | -33.7% |  |
| 2015-07-24 | TRUE@2014-05-16 | TRUE | -0.08379 | -35.7% | 2.9891% | 19.3% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | -0.08762 | -28.2% | 2.4678% | 15.9% |  |
| 2021-02-09 | GLUU@2007-03-22 | GLUU | -0.06986 | 34.9% | -2.4403% | -15.8% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | 0.04450 | -49.3% | -2.1916% | -14.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.05269 | 38.3% | -2.0204% | -13.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03824 | -51.5% | 1.9681% | 12.7% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | -0.04068 | -43.6% | 1.7745% | 11.5% |  |
| 2020-10-20 | CSIQ@2006-11-09 | CSIQ | 0.14863 | 11.8% | 1.7553% | 11.3% |  |
| 2020-11-05 | CSIQ@2006-11-09 | CSIQ | 0.13128 | 12.0% | 1.5703% | 10.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.12% against -0.92%).
- Against the market: long side -0.61% a year (Sharpe -0.20), short side -0.27% (Sharpe -0.11; positive = its names lagged the market); long share 69%. Raw: long 0.53%, short -1.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | 0.48% | 0.37 | 0.01 |
| mid | -23% | 0.21% | 0.08 | 0.03 |
| high | 176% | -1.62% | -0.62 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AOL@2009-12-10 | AOL | 0.549% | -59.7% | 15 |
| GILD@2004-01-02 | GILD | -0.244% | 26.5% | 26 |
| MYL@2004-01-02 | MYL | -0.232% | 25.3% | 68 |
| IMA@2004-01-02 |  | -0.227% | 24.7% | 10 |
| ACOR@2006-02-10 | ACOR | -0.226% | 24.5% | 18 |
| ACTG@2004-01-02 | ACTG | 0.225% | -24.4% | 46 |
| UTHR@2004-01-02 | UTHR | 0.206% | -22.4% | 14 |
| NAV@2004-01-02 | NAV | -0.198% | 21.5% | 12 |
| ANR@2005-02-15 | ANR | -0.190% | 20.7% | 10 |
| ALNY@2004-05-28 | ALNY | -0.190% | 20.7% | 17 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.14760 | 43.3% | 6.3942% | -69.6% |  |
| 2016-07-15 | IMA@2004-01-02 | ALR | -0.20213 | 10.6% | -2.1366% | 23.2% |  |
| 2014-11-06 | EPZM@2013-05-31 | EPZM | -0.13050 | -11.4% | 1.4915% | -16.2% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | 0.10307 | -14.3% | -1.4778% | 16.1% |  |
| 2016-02-26 | X@2004-01-02 | X | -0.25614 | 5.7% | -1.4665% | 16.0% |  |
| 2012-02-01 | NUVA@2004-05-13 | NUVA | 0.15888 | 8.8% | 1.4052% | -15.3% |  |
| 2013-12-06 | AUXL@2004-07-23 | AUXL | -0.11753 | 12.0% | -1.4046% | 15.3% |  |
| 2013-10-30 | SNTA@2007-02-06 | SNTA | -0.15180 | -9.0% | 1.3715% | -14.9% |  |
| 2018-12-26 | FB@2012-05-18 | FB | -0.16524 | 8.2% | -1.3479% | 14.7% |  |
| 2016-07-08 | FCAU@2014-10-13 | FCAU | -0.18752 | 7.0% | -1.3113% | 14.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.04 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **76,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
