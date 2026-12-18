# r2_ma31_homebuilt_surprise_index_cyclical__wei

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: the latest first print of the weekly economic index (from 2020-04; z-scored over 120 sessions) in place of the index.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.65 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 0.4% |
| cost-model cost a year | 0.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.77 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.43 |
| residual Sharpe after momentum and reversal | 0.65 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.76 |
| rank IC x 100 | 0.29 | 0.59 |
| IC t-stat | 0.96 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.94 | 1.30 |
| Sharpe, gross, best-net half-life | 0.59 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.74 |
| best-net half-life | 40 | 60 |
| style R² | 0.02 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.59 | **0.65** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.33 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | 0.03 | 0.00 | -0.05 | 0.05 | -0.03 | 0.03 | -0.04 | -0.00 | 0.04 | 0.05 | -0.00 | -0.01 | -0.05 | 0.02 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.29 | 0.07% | 0.08% | 0.6% |
| 2 | 0.16 | 0.31 | 0.10% | 0.06% | 0.5% |
| 5 | 0.29 | 0.43 | 0.17% | 0.05% | 0.4% |
| 10 | 0.22 | 0.36 | 0.13% | 0.05% | 0.4% |
| 20 | 0.27 | 0.41 | 0.16% | 0.05% | 0.4% |
| 40 | 0.45 | 0.59 | 0.26% | 0.05% | 0.4% |
| 60 | 0.38 | 0.51 | 0.22% | 0.05% | 0.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.27 | 0.35 | 0.45 | 0.47 | 0.46 | 0.38 | 0.36 | 0.33 | 0.28 | 0.25 | 0.24 | 0.17 | 0.24 | 0.30 | 0.36 | 0.30 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | 1.04 | 2.16 | 1.97 | 2.22 | 2.01 | 2.16 | 1.97 |
| 2021 | 0.10 | 1.04 | 0.66 | 0.02 | -0.46 | 1.04 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.59

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.32% against 0.34%).
- Against the market: long side 0.20% a year (Sharpe 0.49), short side 0.14% (Sharpe 0.33; positive = its names lagged the market); long share 59%. Raw: long 2.36%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.07% | -0.21 | 0.04 |
| mid | 40% | 0.14% | 0.43 | 0.04 |
| high | 82% | 0.28% | 0.63 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | -0.021% | -6.2% | 312 |
| SIG@2004-11-16 | SIG | -0.021% | -6.1% | 312 |
| SNAP@2017-03-02 | SNAP | 0.019% | 5.5% | 312 |
| CVI@2007-10-23 | CVI | -0.018% | -5.4% | 312 |
| WK@2014-12-12 | WK | 0.017% | 4.9% | 312 |
| IMO@2004-01-02 | IMO | 0.017% | 4.9% | 312 |
| XEC@2004-01-02 |  | -0.015% | -4.6% | 270 |
| KFY@2004-01-02 | KFY | -0.015% | -4.5% | 312 |
| AA@2016-11-01 | AA | 0.015% | 4.4% | 312 |
| SONO@2018-08-02 | SONO | 0.015% | 4.3% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00125 | 121.7% | 0.1521% | 4.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00190 | -75.5% | 0.1436% | 4.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00130 | -89.9% | 0.1166% | 3.4% | yes |
| 2021-10-13 | CRWD@2019-06-12 | CRWD | -0.01492 | 7.0% | -0.1045% | -3.1% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00197 | 37.8% | -0.0743% | -2.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00099 | -73.9% | -0.0734% | -2.2% |  |
| 2021-06-02 | CNST@2018-07-19 | CNST | 0.00107 | 65.9% | 0.0703% | 2.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00129 | 53.0% | 0.0684% | 2.0% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00076 | 80.4% | -0.0612% | -1.8% |  |
| 2021-06-09 | CLNE@2007-05-25 | CLNE | -0.00194 | 31.5% | -0.0610% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 27% of the gross P&L (10% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.16% against 0.18%).
- Against the market: long side 0.17% a year (Sharpe 0.41), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 92%. Raw: long 2.33%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.08% | -0.24 | 0.04 |
| mid | 54% | 0.10% | 0.30 | 0.04 |
| high | 92% | 0.16% | 0.35 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTIE@2004-01-02 | SAVA | -0.023% | -12.8% | 190 |
| SONO@2018-08-02 | SONO | 0.019% | 10.5% | 291 |
| INGN@2014-02-14 | INGN | 0.019% | 10.5% | 312 |
| SNAP@2017-03-02 | SNAP | 0.018% | 10.3% | 312 |
| SIG@2004-11-16 | SIG | -0.017% | -9.3% | 312 |
| LPI@2011-12-15 | LPI | 0.015% | 8.6% | 106 |
| AXSM@2015-11-19 | AXSM | -0.015% | -8.4% | 312 |
| LE@2014-04-07 | LE | -0.015% | -8.4% | 312 |
| WK@2014-12-12 | WK | 0.014% | 7.7% | 312 |
| AMCXV@2011-06-16 | AMCX | 0.013% | 7.4% | 312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00126 | 121.7% | 0.1528% | 8.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 6.4% | yes |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00118 | -75.5% | 0.0894% | 5.0% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00106 | -73.9% | -0.0782% | -4.4% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00116 | -61.8% | 0.0717% | 4.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00189 | 37.8% | -0.0713% | -4.0% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00141 | -47.8% | 0.0674% | 3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00067 | 95.2% | 0.0635% | 3.6% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00116 | 53.0% | 0.0613% | 3.4% |  |
| 2020-11-09 | CVI@2007-10-23 | CVI | -0.00187 | 31.5% | -0.0589% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.33 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **71,213**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
