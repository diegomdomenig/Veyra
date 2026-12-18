# r2_fl18_accountability_cluster__small

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; half-life 63 sessions, cut at 252; the less liquid half only (63-session dollar-volume rank through t-1; names outside at 0).

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -311% / 24% / -97% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.78 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0036 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.4% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.18 |
| residual Sharpe after momentum and reversal | 0.37 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.05 |
| rank IC x 100 | -0.29 | -0.20 |
| IC t-stat | -1.78 | -1.35 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.54 |
| Sharpe, gross, best-net half-life | 0.31 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.04 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.37** | -0.06 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.37 | -0.06 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.10 | 0.04 | 0.03 | -0.10 | -0.09 | 0.01 | -0.08 | 0.04 | 0.09 | 0.07 | 0.09 | 0.03 | -0.07 | 0.03 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.33 | 0.08% | 0.55% | 4.4% |
| 2 | 0.05 | 0.31 | 0.14% | 0.43% | 3.4% |
| 5 | -0.01 | 0.24 | -0.02% | 0.39% | 3.1% |
| 10 | -0.10 | 0.14 | -0.25% | 0.37% | 2.9% |
| 20 | -0.22 | 0.02 | -0.56% | 0.35% | 2.8% |
| 40 | -0.37 | -0.12 | -0.88% | 0.33% | 2.6% |
| 60 | -0.43 | -0.19 | -1.01% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.28 | -0.25 | -0.28 | -0.28 | -0.27 | -0.25 | -0.26 | -0.25 | -0.26 | -0.28 | -0.28 | -0.29 | -0.30 | -0.30 | -0.31 | -0.30 | -0.31 | -0.29 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | -1.55 | -1.94 | -1.55 | -1.94 | -1.56 | -1.89 |
| 2013 | 0.38 | 2.94 | 2.58 | 2.94 | 2.58 | 2.86 | 2.54 |
| 2014 | -0.77 | 0.71 | 0.31 | 0.71 | 0.31 | 0.60 | 0.25 |
| 2015 | 0.02 | 0.77 | 0.47 | 0.77 | 0.47 | 0.67 | 0.41 |
| 2016 | 0.47 | 0.32 | -0.01 | 0.32 | -0.01 | 0.44 | 0.15 |
| 2017 | -0.72 | -0.03 | -0.35 | -0.03 | -0.35 | 0.05 | -0.21 |
| 2018 | 0.12 | 1.32 | 1.04 | 1.32 | 1.04 | 1.34 | 1.09 |
| 2019 | -0.44 | -0.59 | -0.90 | -0.59 | -0.90 | -0.74 | -1.01 |
| 2020 | -0.72 | -0.95 | -1.18 | -0.95 | -1.18 | -0.90 | -1.10 |
| 2021 | -0.58 | 1.21 | 0.94 | 1.21 | 0.94 | 1.11 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -311% of the gross P&L (24% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.43% against 0.88%).
- Against the market: long side 0.43% a year (Sharpe 0.17), short side 0.45% (Sharpe 0.13; positive = its names lagged the market); long share 49%. Raw: long 8.30%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.76% | 0.32 | 0.70 |
| mid | 13% | 0.12% | 0.07 | 0.30 |
| high | 0% | 0.00% | 0.36 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.180% | -20.6% | 441 |
| TEN@2004-01-02 | TEN | 0.166% | 18.9% | 744 |
| BRKS@2004-01-02 | BRKS | -0.150% | -17.2% | 2268 |
| ADPT@2014-06-25 | ADPT | 0.146% | 16.7% | 226 |
| CWEI@2004-01-02 | CWEI | -0.144% | -16.4% | 1187 |
| NSTG@2013-06-26 | NSTG | -0.144% | -16.4% | 635 |
| MDP@2004-01-02 | MDP | -0.143% | -16.3% | 1988 |
| PI@2016-07-21 | PI | -0.139% | -15.8% | 1057 |
| CYRX@2015-07-24 | CYRX | -0.130% | -14.8% | 490 |
| BE@2018-07-25 | BE | -0.130% | -14.8% | 176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00534 | 170.8% | -0.9112% | -10.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00996 | -75.9% | 0.7556% | 8.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00848 | -68.0% | 0.5766% | 6.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00739 | 74.6% | -0.5512% | -6.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00585 | -85.4% | 0.4991% | 5.7% | yes |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00784 | 59.0% | -0.4626% | -5.3% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00711 | -64.1% | 0.4555% | 5.2% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00958 | 45.2% | -0.4330% | -4.9% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.00819 | 52.3% | -0.4279% | -4.9% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00716 | -57.4% | 0.4110% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.17 | 3.85 |

## Trials

Trials in this window, every evaluation counted: **13,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
