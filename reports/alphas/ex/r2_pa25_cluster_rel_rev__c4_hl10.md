# r2_pa25_cluster_rel_rev__c4_hl10

__c4 with the half-life capped at 10 sessions.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.75** |
| Sharpe, gross, unsmoothed | 1.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.65 / 1.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.77 / 1.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.48 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.56 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 16.3% |
| cost-model cost a year | 5.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.08% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.75 | 1.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.75 | 1.38 |
| residual Sharpe after momentum and reversal | 1.65 | 1.27 |
| Sharpe, gross, returns clipped at ±30% | 1.77 | 1.39 |
| rank IC x 100 | 0.21 | 0.18 |
| IC t-stat | 2.04 | 1.62 |
| P&L t-stat, gross, unsmoothed | 4.48 | 3.86 |
| Sharpe, gross, best-net half-life | 1.51 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.15 |
| best-net half-life | 5 | 10 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.75 | **1.65** | -0.02 | 0.33 | 0.41 |
| unsmoothed (h0) | 1.75 | 1.65 | -0.02 | 0.33 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.30 | 0.04 | -0.08 | 0.04 | 0.21 | -0.12 | -0.47 | -0.01 | -0.24 | 0.10 | 0.20 | 0.12 | 0.12 | 0.02 | 0.34 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 1.75 | -3.03% | 6.19% | 49.1% |
| 2 | -0.15 | 1.47 | -0.30% | 2.92% | 23.2% |
| 5 | 0.18 | 1.51 | 0.32% | 2.06% | 16.3% |
| 10 | 0.18 | 1.29 | 0.28% | 1.55% | 12.3% |
| 20 | 0.08 | 0.89 | 0.13% | 1.03% | 8.1% |
| 40 | -0.03 | 0.51 | -0.05% | 0.66% | 5.3% |
| 60 | -0.06 | 0.38 | -0.11% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.12 | 0.18 | 0.07 | 0.04 | 0.12 | 0.10 | 0.07 | 0.16 | 0.12 | 0.07 | 0.03 | 0.04 | 0.01 | 0.03 | 0.03 | 0.03 | -0.04 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.91 | -1.63 | 2.91 | -1.63 | 1.36 | -0.36 |
| 2013 | 0.16 | 0.58 | -4.62 | 0.58 | -4.62 | 0.17 | -1.98 |
| 2014 | 0.10 | 0.55 | -3.88 | 0.55 | -3.88 | 1.20 | -0.50 |
| 2015 | 0.12 | 1.40 | -2.69 | 1.40 | -2.69 | 1.05 | -0.47 |
| 2016 | 0.45 | 1.45 | -2.44 | 1.45 | -2.44 | 2.19 | 0.62 |
| 2017 | 0.23 | 2.44 | -2.04 | 2.44 | -2.04 | 1.95 | 0.01 |
| 2018 | -0.25 | 0.72 | -3.71 | 0.72 | -3.71 | -0.08 | -1.94 |
| 2019 | 0.07 | 2.03 | -2.06 | 2.03 | -2.06 | 2.36 | 0.73 |
| 2020 | 0.71 | 3.19 | 1.50 | 3.19 | 1.50 | 2.58 | 1.93 |
| 2021 | 0.01 | 1.71 | -1.05 | 1.71 | -1.05 | 1.65 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.75

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.77 (return a year 3.37% against 3.41%).
- Against the market: long side 1.57% a year (Sharpe 1.15), short side 1.84% (Sharpe 1.25; positive = its names lagged the market); long share 46%. Raw: long 9.45%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.09% | 1.06 | 0.29 |
| mid | 25% | 0.86% | 0.78 | 0.33 |
| high | 43% | 1.46% | 1.40 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.058% | 1.7% | 1269 |
| PHM@2004-01-02 | PHM | 0.057% | 1.7% | 1206 |
| HP@2004-01-02 | HP | 0.057% | 1.7% | 1412 |
| ARMK@2013-12-12 | ARMK | 0.052% | 1.5% | 271 |
| FSLR@2006-11-17 | FSLR | -0.046% | -1.3% | 1042 |
| DATA@2013-05-17 | DATA | 0.045% | 1.3% | 681 |
| TEX@2004-01-02 | TEX | 0.043% | 1.2% | 1261 |
| BLMN@2012-08-08 | BLMN | 0.042% | 1.2% | 1009 |
| CAKE@2004-01-02 | CAKE | 0.040% | 1.2% | 1798 |
| WRLD@2004-01-02 | WRLD | 0.040% | 1.2% | 742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00212 | 114.4% | 0.2425% | 0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00281 | -81.4% | -0.2286% | -0.7% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00330 | 64.9% | 0.2143% | 0.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00289 | -73.9% | 0.2136% | 0.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00282 | 72.4% | -0.2041% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00179 | 108.0% | -0.1930% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00205 | -89.9% | 0.1840% | 0.5% | yes |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00371 | -49.4% | 0.1834% | 0.5% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | -0.00324 | 56.4% | -0.1828% | -0.5% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.00448 | -39.9% | 0.1787% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.13 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **48,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
