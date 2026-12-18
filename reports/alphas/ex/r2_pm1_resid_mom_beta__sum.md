# r2_pm1_resid_mom_beta__sum

Unscaled residual sum over 12-1 months.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.32 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 17% / 25% |
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.76 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 4.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.57% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.19 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.42 | 0.17 |
| residual Sharpe after momentum and reversal | 0.32 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.17 |
| rank IC x 100 | 0.87 | 0.95 |
| IC t-stat | 4.76 | 3.93 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.56 |
| Sharpe, gross, best-net half-life | 0.42 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.10 |
| best-net half-life | 10 | 20 |
| style R² | 0.94 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.32** | 1.14 | -0.01 | 0.95 |
| unsmoothed (h0) | 0.42 | 0.28 | 1.15 | -0.00 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.20 | -0.02 | -0.02 | 0.02 | 0.95 | 0.00 | 0.36 | 0.15 | -0.32 | -0.37 | -0.27 | -0.32 | 0.27 | 0.94 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.42 | 0.83% | 1.20% | 9.5% |
| 2 | 0.26 | 0.43 | 1.41% | 0.61% | 4.9% |
| 5 | 0.29 | 0.43 | 1.56% | 0.48% | 3.8% |
| 10 | 0.30 | 0.42 | 1.57% | 0.41% | 3.3% |
| 20 | 0.29 | 0.41 | 1.51% | 0.37% | 2.9% |
| 40 | 0.28 | 0.40 | 1.44% | 0.35% | 2.8% |
| 60 | 0.29 | 0.41 | 1.47% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.86 | 0.86 | 0.86 | 0.87 | 0.88 | 0.87 | 0.88 | 0.86 | 0.85 | 0.86 | 0.85 | 0.84 | 0.83 | 0.82 | 0.83 | 0.83 | 0.82 | 0.81 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 0.65 | 0.47 | 0.59 | 0.22 | 0.68 | 0.51 |
| 2013 | 0.64 | 0.78 | 0.58 | 0.78 | 0.37 | 0.80 | 0.61 |
| 2014 | 0.56 | 0.63 | 0.43 | 0.95 | 0.54 | 0.51 | 0.32 |
| 2015 | 2.21 | 1.35 | 1.25 | 1.30 | 1.09 | 1.32 | 1.22 |
| 2016 | 0.12 | -1.16 | -1.32 | -1.09 | -1.40 | -1.22 | -1.37 |
| 2017 | 1.02 | 0.55 | 0.38 | 0.71 | 0.37 | 0.56 | 0.41 |
| 2018 | 1.13 | 0.62 | 0.46 | 0.71 | 0.41 | 0.58 | 0.43 |
| 2019 | 0.15 | -0.32 | -0.46 | -0.30 | -0.57 | -0.33 | -0.45 |
| 2020 | 1.06 | 0.33 | 0.24 | 0.15 | -0.02 | 0.37 | 0.28 |
| 2021 | 1.13 | 1.02 | 0.88 | 0.91 | 0.63 | 1.07 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: -53% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 2.15% against 2.28%).
- Against the market: long side 1.24% a year (Sharpe 0.36), short side 1.06% (Sharpe 0.36; positive = its names lagged the market); long share 54%. Raw: long 9.09%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.00 | 0.35 |
| mid | 63% | 1.44% | 0.62 | 0.35 |
| high | 36% | 0.83% | 0.38 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.068% | 3.0% | 989 |
| TGTX@2013-05-30 | TGTX | 0.063% | 2.8% | 1579 |
| FLGT@2016-09-29 | FLGT | 0.061% | 2.7% | 442 |
| ARIA@2004-01-02 |  | 0.060% | 2.6% | 1257 |
| SDRL@2010-04-15 | SDRL | 0.058% | 2.5% | 1151 |
| AXSM@2015-11-19 | AXSM | 0.056% | 2.5% | 695 |
| TROX@2012-06-18 | TROX | 0.052% | 2.3% | 1658 |
| AEGR@2010-10-22 | AEGR | 0.051% | 2.3% | 817 |
| OMI@2004-01-02 | OMI | 0.051% | 2.2% | 2367 |
| BLNK@2018-02-14 | BLNK | 0.051% | 2.2% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00253 | 140.1% | 0.3545% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00172 | 199.7% | 0.3439% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3098% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00208 | 145.0% | 0.3019% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00205 | 130.0% | -0.2670% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00151 | 168.1% | -0.2537% | -1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00220 | 103.9% | 0.2281% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00235 | 96.0% | -0.2252% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2102% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00214 | 98.0% | 0.2096% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -60% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 2.15% against 2.27%).
- Against the market: long side 1.27% a year (Sharpe 0.37), short side 1.02% (Sharpe 0.34; positive = its names lagged the market); long share 55%. Raw: long 9.12%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.06% | -0.03 | 0.35 |
| mid | 66% | 1.50% | 0.64 | 0.35 |
| high | 37% | 0.83% | 0.37 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.069% | 3.0% | 989 |
| ARIA@2004-01-02 |  | 0.061% | 2.7% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.060% | 2.6% | 442 |
| SDRL@2010-04-15 | SDRL | 0.055% | 2.4% | 1151 |
| TGTX@2013-05-30 | TGTX | 0.055% | 2.4% | 1579 |
| TROX@2012-06-18 | TROX | 0.054% | 2.4% | 1658 |
| AXSM@2015-11-19 | AXSM | 0.054% | 2.4% | 695 |
| AEGR@2010-10-22 | AEGR | 0.052% | 2.3% | 817 |
| BLNK@2018-02-14 | BLNK | 0.050% | 2.2% | 336 |
| SHOP@2015-05-21 | SHOP | 0.049% | 2.2% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00179 | 199.7% | 0.3567% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00246 | 140.1% | 0.3444% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3085% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00178 | 168.1% | -0.2989% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00204 | 145.0% | 0.2961% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00200 | 130.0% | -0.2603% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2536% | -1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00221 | 103.9% | 0.2296% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00232 | 96.0% | -0.2226% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00202 | 97.6% | -0.1971% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.93 | 1.08 |

## Trials

Trials in this window, every evaluation counted: **8,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
