# r2_pm1_resid_mom_beta__sum

Unscaled residual sum over 12-1 months.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.29 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.42 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 17% / 25% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.56% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.18 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.42 | 0.17 |
| residual Sharpe after momentum and reversal | 0.29 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.18 |
| rank IC x 100 | 0.89 | 0.96 |
| IC t-stat | 4.79 | 3.95 |
| P&L t-stat, gross, unsmoothed | 1.40 | 0.55 |
| Sharpe, gross, best-net half-life | 0.42 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.09 |
| best-net half-life | 10 | 20 |
| style R² | 0.94 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.29** | 1.14 | -0.01 | 0.95 |
| unsmoothed (h0) | 0.42 | 0.25 | 1.16 | -0.00 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.18 | -0.02 | -0.02 | 0.04 | 0.96 | 0.01 | 0.37 | 0.14 | -0.25 | -0.36 | -0.28 | -0.19 | 0.29 | 0.94 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.42 | 0.81% | 1.19% | 9.5% |
| 2 | 0.26 | 0.42 | 1.40% | 0.61% | 4.9% |
| 5 | 0.29 | 0.43 | 1.55% | 0.48% | 3.8% |
| 10 | 0.30 | 0.42 | 1.56% | 0.41% | 3.3% |
| 20 | 0.29 | 0.41 | 1.51% | 0.37% | 2.9% |
| 40 | 0.28 | 0.40 | 1.45% | 0.35% | 2.8% |
| 60 | 0.29 | 0.41 | 1.48% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.87 | 0.87 | 0.87 | 0.88 | 0.89 | 0.89 | 0.89 | 0.87 | 0.86 | 0.87 | 0.86 | 0.84 | 0.83 | 0.83 | 0.84 | 0.83 | 0.83 | 0.82 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 0.58 | 0.39 | 0.53 | 0.15 | 0.60 | 0.43 |
| 2013 | 0.61 | 0.85 | 0.64 | 0.84 | 0.43 | 0.87 | 0.69 |
| 2014 | 0.62 | 0.60 | 0.40 | 0.89 | 0.50 | 0.50 | 0.31 |
| 2015 | 2.17 | 1.31 | 1.20 | 1.25 | 1.04 | 1.28 | 1.18 |
| 2016 | 0.09 | -1.20 | -1.36 | -1.11 | -1.42 | -1.26 | -1.41 |
| 2017 | 1.02 | 0.50 | 0.33 | 0.68 | 0.35 | 0.50 | 0.35 |
| 2018 | 1.14 | 0.67 | 0.52 | 0.75 | 0.45 | 0.63 | 0.49 |
| 2019 | 0.20 | -0.28 | -0.41 | -0.25 | -0.52 | -0.28 | -0.40 |
| 2020 | 1.11 | 0.37 | 0.28 | 0.18 | 0.01 | 0.41 | 0.33 |
| 2021 | 1.15 | 0.97 | 0.84 | 0.85 | 0.58 | 1.02 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: -54% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.20% against 2.27%).
- Against the market: long side 1.25% a year (Sharpe 0.36), short side 1.05% (Sharpe 0.35; positive = its names lagged the market); long share 54%. Raw: long 9.07%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.08% | -0.04 | 0.35 |
| mid | 65% | 1.48% | 0.63 | 0.35 |
| high | 38% | 0.87% | 0.39 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.068% | 3.0% | 989 |
| TGTX@2013-05-30 | TGTX | 0.063% | 2.8% | 1558 |
| FLGT@2016-09-29 | FLGT | 0.061% | 2.7% | 442 |
| ARIA@2004-01-02 |  | 0.060% | 2.6% | 1257 |
| SDRL@2010-04-15 | SDRL | 0.058% | 2.5% | 1151 |
| AXSM@2015-11-19 | AXSM | 0.057% | 2.5% | 695 |
| TROX@2012-06-18 | TROX | 0.053% | 2.3% | 1658 |
| OMI@2004-01-02 | OMI | 0.052% | 2.3% | 2367 |
| AEGR@2010-10-22 | AEGR | 0.052% | 2.3% | 817 |
| SHOP@2015-05-21 | SHOP | 0.051% | 2.3% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00255 | 140.1% | 0.3576% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00159 | 199.7% | 0.3169% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3065% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00207 | 145.0% | 0.3007% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00207 | 130.0% | -0.2689% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00153 | 168.1% | -0.2565% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00238 | 96.0% | -0.2286% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2099% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00214 | 98.0% | 0.2093% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00206 | 97.6% | -0.2014% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -58% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 2.20% against 2.25%).
- Against the market: long side 1.29% a year (Sharpe 0.38), short side 0.99% (Sharpe 0.33; positive = its names lagged the market); long share 56%. Raw: long 9.11%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.15% | -0.08 | 0.35 |
| mid | 68% | 1.53% | 0.65 | 0.35 |
| high | 39% | 0.87% | 0.39 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.069% | 3.1% | 989 |
| ARIA@2004-01-02 |  | 0.061% | 2.7% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.060% | 2.6% | 442 |
| TROX@2012-06-18 | TROX | 0.055% | 2.5% | 1658 |
| SDRL@2010-04-15 | SDRL | 0.055% | 2.4% | 1151 |
| AXSM@2015-11-19 | AXSM | 0.055% | 2.4% | 695 |
| TGTX@2013-05-30 | TGTX | 0.055% | 2.4% | 1558 |
| AEGR@2010-10-22 | AEGR | 0.052% | 2.3% | 817 |
| BLNK@2018-02-14 | BLNK | 0.051% | 2.3% | 336 |
| SHOP@2015-05-21 | SHOP | 0.050% | 2.2% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00251 | 140.1% | 0.3520% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00164 | 199.7% | 0.3277% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 230.9% | -0.3033% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00180 | 168.1% | -0.3022% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00204 | 145.0% | 0.2955% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00203 | 130.0% | -0.2644% | -1.2% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00140 | 188.8% | -0.2634% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2482% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00234 | 96.0% | -0.2244% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00206 | 97.6% | -0.2014% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.94 | 1.07 |

## Trials

Trials in this window, every evaluation counted: **1,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
