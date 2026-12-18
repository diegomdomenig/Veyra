# r2_ow46_press_levered_hf__w5

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; look-back w = 5 sessions.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.42 / 1.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 16% / 11% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.49 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 8.1% |
| cost-model cost a year | 3.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.92 |
| residual Sharpe after momentum and reversal | 1.42 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.95 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 2.39 | 2.20 |
| P&L t-stat, gross, unsmoothed | 3.33 | 3.03 |
| Sharpe, gross, best-net half-life | 0.47 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.42** | -0.02 | -0.18 | 0.09 |
| unsmoothed (h0) | 1.10 | 1.42 | -0.02 | -0.18 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | 0.07 | 0.04 | -0.02 | 0.01 | 0.33 | 0.09 | 0.18 | 0.07 | -0.18 | -0.20 | -0.21 | -0.18 | 0.14 | 0.16 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | 1.10 | -5.58% | 7.80% | 61.9% |
| 2 | -1.05 | 0.90 | -2.39% | 4.17% | 33.1% |
| 5 | -0.72 | 0.68 | -1.62% | 2.90% | 23.0% |
| 10 | -0.55 | 0.52 | -1.22% | 2.14% | 17.0% |
| 20 | -0.32 | 0.50 | -0.72% | 1.57% | 12.4% |
| 40 | -0.15 | 0.49 | -0.34% | 1.18% | 9.3% |
| 60 | -0.08 | 0.47 | -0.19% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.13 | 0.09 | 0.12 | 0.08 | 0.07 | 0.12 | 0.03 | 0.02 | 0.03 | 0.05 | -0.01 | 0.01 | 0.08 | 0.08 | 0.09 | 0.15 | 0.15 | 0.12 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.35 | -4.42 | 1.35 | -4.42 | -0.02 | -0.90 |
| 2013 | -0.29 | -2.28 | -9.70 | -2.28 | -9.70 | -1.51 | -2.52 |
| 2014 | 0.31 | 1.88 | -2.45 | 1.88 | -2.45 | 2.13 | 1.43 |
| 2015 | 0.70 | 2.27 | -0.99 | 2.27 | -0.99 | 1.49 | 1.08 |
| 2016 | 0.04 | 1.84 | -1.20 | 1.84 | -1.20 | 0.08 | -0.53 |
| 2017 | -0.08 | 0.76 | -3.35 | 0.76 | -3.35 | -0.03 | -0.72 |
| 2018 | 0.30 | 0.45 | -3.55 | 0.45 | -3.55 | 0.62 | 0.00 |
| 2019 | 0.75 | 2.34 | -1.21 | 2.34 | -1.21 | -0.25 | -0.90 |
| 2020 | 0.22 | 0.41 | -2.10 | 0.41 | -2.10 | 1.15 | 0.81 |
| 2021 | -0.07 | 0.95 | -2.06 | 0.95 | -2.06 | -0.29 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 67% of the gross P&L (16% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.48% against 2.47%).
- Against the market: long side 1.69% a year (Sharpe 1.01), short side 0.78% (Sharpe 0.43; positive = its names lagged the market); long share 68%. Raw: long 9.57%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.46% | 1.12 | 0.37 |
| mid | 33% | 0.80% | 0.62 | 0.33 |
| high | 8% | 0.21% | 0.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.088% | -3.6% | 1949 |
| AXK@2004-01-02 | AXDX | 0.075% | 3.1% | 1300 |
| XON@2013-08-08 |  | 0.065% | 2.6% | 1341 |
| ACHN@2006-10-26 |  | 0.058% | 2.3% | 1026 |
| GEB@2004-01-02 | INO | -0.050% | -2.0% | 1303 |
| FGEN@2014-11-14 | FGEN | 0.042% | 1.7% | 1548 |
| ECYT@2011-02-04 |  | 0.042% | 1.7% | 978 |
| EGHT@2004-01-02 | EGHT | 0.040% | 1.6% | 2305 |
| BCRX@2004-01-02 | BCRX | 0.039% | 1.6% | 987 |
| AERI@2013-10-25 | AERI | 0.038% | 1.5% | 1721 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00187 | 295.4% | -0.5518% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00223 | 151.2% | 0.3366% | 1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00152 | 146.0% | 0.2226% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00209 | 106.0% | 0.2218% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00221 | 96.0% | -0.2125% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00185 | 112.2% | -0.2076% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00165 | 120.1% | -0.1985% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00206 | 95.2% | -0.1961% | -0.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00215 | -89.9% | -0.1931% | -0.8% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1914% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **40,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
