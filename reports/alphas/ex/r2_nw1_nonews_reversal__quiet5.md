# r2_nw1_nonews_reversal__quiet5

Main, and no non-LIST article in the 5 sessions before t-1 either (a longer silence, NWC3).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.03 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 17% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.00 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 17.3% |
| cost-model cost a year | 7.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.70% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.73 | 0.38 |
| residual Sharpe after momentum and reversal | 0.63 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.82 |
| rank IC x 100 | 0.04 | 0.10 |
| IC t-stat | 0.46 | 0.77 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.24 |
| Sharpe, gross, best-net half-life | 0.58 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.63 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **0.63** | 0.00 | 0.75 | 0.75 |
| unsmoothed (h0) | 0.73 | 0.33 | 0.03 | 0.46 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.31 | -0.01 | -0.08 | 0.04 | 0.20 | -0.55 | -0.46 | -0.22 | -0.27 | 0.27 | 0.35 | 0.25 | 0.26 | -0.13 | 0.63 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.48 | 0.73 | -16.67% | 18.63% | 147.9% |
| 2 | -2.00 | 0.99 | -6.45% | 9.40% | 74.6% |
| 5 | -1.00 | 0.98 | -3.11% | 5.90% | 46.8% |
| 10 | -0.50 | 0.95 | -1.51% | 4.13% | 32.8% |
| 20 | -0.25 | 0.80 | -0.76% | 2.94% | 23.4% |
| 40 | -0.19 | 0.58 | -0.60% | 2.18% | 17.3% |
| 60 | -0.22 | 0.43 | -0.71% | 1.88% | 14.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | 0.15 | -0.21 | -0.10 | 0.05 | -0.05 | 0.09 | -0.16 | -0.01 | 0.03 | 0.05 | 0.10 | -0.08 | -0.11 | 0.02 | 0.02 | -0.03 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 3.75 | -1.46 | 3.47 | -6.10 | 2.43 | 1.39 |
| 2013 | 0.12 | 2.96 | -3.26 | 2.19 | -9.17 | 0.40 | -0.86 |
| 2014 | -0.43 | -0.18 | -4.04 | -1.64 | -10.12 | -0.05 | -0.91 |
| 2015 | 0.26 | 1.05 | -2.60 | 1.10 | -6.04 | -0.84 | -1.47 |
| 2016 | -0.07 | -0.22 | -4.13 | 0.48 | -6.85 | 1.24 | 0.24 |
| 2017 | 0.05 | 0.78 | -3.90 | 0.68 | -8.13 | 0.69 | -0.34 |
| 2018 | 0.24 | 1.20 | -3.20 | 1.86 | -6.50 | -0.19 | -1.12 |
| 2019 | -0.47 | -0.84 | -5.01 | -1.81 | -9.95 | 1.76 | 0.77 |
| 2020 | 0.20 | 1.78 | 0.37 | 1.21 | -1.95 | 0.46 | 0.05 |
| 2021 | -0.07 | 1.02 | -1.36 | 0.62 | -4.24 | 1.27 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 72% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.27% against 3.20%).
- Against the market: long side 1.57% a year (Sharpe 0.88), short side 1.64% (Sharpe 0.89; positive = its names lagged the market); long share 49%. Raw: long 9.45%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.78% | 0.50 | 0.41 |
| mid | 49% | 1.58% | 1.05 | 0.35 |
| high | 26% | 0.84% | 0.85 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | -0.047% | -1.5% | 522 |
| FIZ@2004-01-02 | FIZZ | -0.044% | -1.4% | 1471 |
| BTE@2006-03-27 | BTE | -0.040% | -1.2% | 978 |
| PBYI@2012-10-19 | PBYI | 0.039% | 1.2% | 1949 |
| CWEI@2004-01-02 |  | -0.039% | -1.2% | 1340 |
| RACK@2005-06-10 | SGI | 0.038% | 1.2% | 943 |
| BZH@2004-01-02 | BZH | 0.037% | 1.2% | 2307 |
| HOLI@2008-08-01 | HOLI | 0.037% | 1.2% | 2390 |
| XONE@2013-02-07 |  | -0.037% | -1.1% | 1186 |
| CHRS@2014-11-06 | CHRS | 0.036% | 1.1% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00313 | 95.1% | -0.2976% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00265 | 110.5% | 0.2929% | 0.9% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00536 | 53.2% | -0.2851% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00174 | 145.0% | 0.2522% | 0.8% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.00585 | -41.3% | -0.2419% | -0.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00414 | -54.0% | -0.2234% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2223% | 0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00324 | 65.5% | -0.2122% | -0.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00332 | -58.4% | -0.1937% | -0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00201 | 84.4% | 0.1699% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 55% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.25% against 2.21%).
- Against the market: long side 1.18% a year (Sharpe 0.67), short side 1.04% (Sharpe 0.54; positive = its names lagged the market); long share 53%. Raw: long 9.06%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.91% | 0.54 | 0.42 |
| mid | 36% | 0.80% | 0.51 | 0.35 |
| high | 23% | 0.50% | 0.50 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ECPG@2004-01-02 | ECPG | 0.062% | 2.8% | 1999 |
| GPRE@2006-03-15 | GPRE | -0.049% | -2.2% | 1374 |
| MED@2004-01-02 | MED | -0.046% | -2.1% | 1846 |
| PRTA@2012-12-21 | PRTA | 0.044% | 2.0% | 1195 |
| WATT@2014-03-28 | WATT | 0.043% | 2.0% | 395 |
| GES@2004-01-02 | GES | -0.042% | -1.9% | 1648 |
| EGHT@2004-01-02 | EGHT | 0.042% | 1.9% | 1414 |
| ERF@2004-01-02 | ERF | -0.041% | -1.9% | 1510 |
| GCO@2004-01-02 | GCO | 0.041% | 1.9% | 1727 |
| ZAGG@2009-11-10 | ZAGG | 0.039% | 1.8% | 659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00254 | 168.1% | 0.4267% | 1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00300 | 110.5% | 0.3317% | 1.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00578 | -54.0% | -0.3120% | -1.4% |  |
| 2016-11-10 | ECPG@2004-01-02 | ECPG | 0.00819 | 34.6% | 0.2835% | 1.3% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00794 | -35.2% | 0.2792% | 1.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00349 | 76.2% | 0.2656% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00182 | 130.0% | -0.2370% | -1.1% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.00609 | 38.8% | -0.2364% | -1.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00319 | -72.0% | -0.2300% | -1.0% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00384 | 58.3% | -0.2237% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.11 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **15,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
