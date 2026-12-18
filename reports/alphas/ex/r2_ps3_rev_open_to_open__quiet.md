# r2_ps3_rev_open_to_open__quiet

Catalogue main only where today's 09:30-15:30 dollar volume is below the cross-sectional median of its own norm: a gap without volume is pressure, not news.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.19 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 14% / 7% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.05 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.85 |
| annual return, net of 5 bps | -1.97% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.05% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.54 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.32 | -0.03 |
| residual Sharpe after momentum and reversal | 0.19 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.55 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.10 | -0.19 |
| P&L t-stat, gross, unsmoothed | 0.96 | -0.11 |
| Sharpe, gross, best-net half-life | 0.00 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.19** | -0.00 | 0.58 | 0.66 |
| unsmoothed (h0) | 0.32 | -0.10 | 0.04 | 0.35 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.33 | 0.08 | -0.11 | 0.05 | 0.23 | -0.59 | -0.42 | -0.30 | -0.24 | 0.28 | 0.37 | 0.21 | 0.25 | -0.15 | 0.67 | -1.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.45 | 0.32 | -19.96% | 20.56% | 163.2% |
| 2 | -3.05 | 0.75 | -8.09% | 9.83% | 78.0% |
| 5 | -1.75 | 0.73 | -4.55% | 6.21% | 49.3% |
| 10 | -1.15 | 0.64 | -2.94% | 4.33% | 34.4% |
| 20 | -0.86 | 0.43 | -2.17% | 3.01% | 23.8% |
| 40 | -0.77 | 0.16 | -1.96% | 2.11% | 16.7% |
| 60 | -0.76 | 0.00 | -1.97% | 1.73% | 13.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.04 | -0.17 | -0.10 | -0.03 | -0.06 | -0.02 | -0.17 | -0.02 | -0.03 | -0.04 | 0.07 | -0.02 | -0.13 | -0.00 | -0.07 | 0.03 | -0.06 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.56 | -6.68 | -0.20 | -12.48 | 0.46 | -0.63 |
| 2013 | -0.40 | 1.58 | -6.96 | -0.47 | -15.75 | 0.72 | -0.50 |
| 2014 | -0.40 | -1.47 | -7.62 | -1.68 | -13.76 | -1.16 | -2.22 |
| 2015 | 0.16 | 0.72 | -4.33 | 0.37 | -9.25 | -1.22 | -1.85 |
| 2016 | -0.23 | -0.74 | -5.77 | -0.08 | -8.73 | 1.03 | 0.13 |
| 2017 | 0.27 | 2.06 | -4.48 | 1.18 | -11.39 | 0.08 | -1.16 |
| 2018 | 0.36 | 1.19 | -4.63 | 2.10 | -8.90 | -0.99 | -1.96 |
| 2019 | -0.11 | -1.04 | -6.27 | -1.54 | -12.05 | 0.64 | -0.32 |
| 2020 | 0.32 | 2.20 | 0.57 | 1.06 | -2.53 | 0.57 | 0.16 |
| 2021 | -0.07 | 0.95 | -2.65 | 0.88 | -5.69 | -0.20 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: 90% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.02% against 1.99%).
- Against the market: long side 1.05% a year (Sharpe 0.53), short side 0.93% (Sharpe 0.82; positive = its names lagged the market); long share 53%. Raw: long 8.93%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.36% | 0.30 | 0.33 |
| mid | 48% | 0.94% | 0.77 | 0.34 |
| high | 34% | 0.68% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.043% | 2.2% | 1348 |
| LRN@2007-12-13 | LRN | -0.034% | -1.7% | 2517 |
| PVAC@2016-12-28 | PVAC | 0.031% | 1.6% | 405 |
| CLVS@2011-11-16 | CLVS | 0.030% | 1.5% | 1808 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.5% | 2517 |
| MHO@2004-01-02 | MHO | -0.029% | -1.5% | 2517 |
| GBT@2015-08-12 | GBT | 0.029% | 1.5% | 1265 |
| KNDI@2008-03-18 | KNDI | 0.028% | 1.4% | 890 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 1.4% | 1016 |
| GMS@2016-05-26 | GMS | -0.027% | -1.4% | 1074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00202 | 124.5% | 0.2511% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00159 | 146.0% | 0.2326% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1964% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00159 | 109.7% | 0.1741% | 0.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00188 | 87.0% | -0.1637% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00123 | 130.0% | -0.1594% | -0.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00181 | 85.2% | 0.1537% | 0.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00205 | 72.9% | -0.1490% | -0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00151 | 98.0% | -0.1482% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1428% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.91% against 0.85%).
- Against the market: long side 0.37% a year (Sharpe 0.18), short side 0.48% (Sharpe 0.32; positive = its names lagged the market); long share 44%. Raw: long 8.26%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.31% | -0.23 | 0.33 |
| mid | 79% | 0.68% | 0.48 | 0.34 |
| high | 56% | 0.48% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.046% | 5.4% | 602 |
| RGEN@2004-01-02 | RGEN | 0.041% | 4.8% | 894 |
| BOLD@2016-07-20 | BOLD | -0.036% | -4.3% | 210 |
| GMS@2016-05-26 | GMS | -0.036% | -4.2% | 558 |
| CLVS@2011-11-16 | CLVS | 0.035% | 4.1% | 1003 |
| GBX@2004-01-02 | GBX | 0.035% | 4.1% | 1339 |
| NBIX@2004-01-02 | NBIX | -0.033% | -3.9% | 1147 |
| SNTA@2007-02-06 | MDGL | 0.033% | 3.9% | 639 |
| RES@2004-01-02 | RES | -0.033% | -3.9% | 974 |
| CENX@2004-01-02 | CENX | 0.033% | 3.8% | 1038 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00163 | 230.9% | -0.3754% | -4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00259 | 130.0% | -0.3362% | -3.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00237 | 124.5% | 0.2955% | 3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00202 | 145.0% | 0.2927% | 3.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00272 | 106.0% | -0.2886% | -3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00286 | 87.0% | -0.2485% | -2.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00316 | 74.6% | -0.2355% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00220 | 103.9% | -0.2282% | -2.7% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | -0.00514 | 44.4% | -0.2281% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00143 | 146.0% | 0.2088% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **7,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
