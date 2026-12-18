# r2_fc1_growth_accel_sur__seas

Revenue against a two-year seasonal norm: ln(rev / rev[1]) minus the mean of the same fiscal quarter's sequential change 1 and 2 years earlier, standardised by its previous 7 values; held 60 sessions from the release (FC1 f, capped).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 14% / 31% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.22 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.22 |
| residual Sharpe after momentum and reversal | 0.15 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.25 |
| rank IC x 100 | 0.27 | 0.32 |
| IC t-stat | 3.40 | 3.49 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.65 |
| Sharpe, gross, best-net half-life | 0.38 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.15** | 0.28 | 0.01 | 0.43 |
| unsmoothed (h0) | 0.36 | 0.26 | 0.16 | -0.02 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | 0.09 | 0.01 | -0.00 | -0.03 | 0.61 | -0.04 | 0.18 | 0.15 | -0.18 | -0.19 | -0.15 | -0.06 | 0.28 | 0.44 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.36 | -0.71% | 0.98% | 7.8% |
| 2 | -0.50 | 0.13 | -0.75% | 0.69% | 5.5% |
| 5 | -0.47 | 0.04 | -0.76% | 0.58% | 4.6% |
| 10 | -0.34 | 0.10 | -0.57% | 0.49% | 3.9% |
| 20 | -0.19 | 0.21 | -0.33% | 0.45% | 3.6% |
| 40 | -0.04 | 0.31 | -0.07% | 0.41% | 3.2% |
| 60 | 0.05 | 0.38 | 0.10% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.24 | 0.24 | 0.22 | 0.20 | 0.23 | 0.22 | 0.21 | 0.20 | 0.19 | 0.20 | 0.19 | 0.20 | 0.20 | 0.19 | 0.20 | 0.19 | 0.21 | 0.22 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.71 | 0.25 | -0.65 | -1.59 | 0.71 | 0.25 |
| 2013 | 0.34 | 1.21 | 0.60 | 1.06 | -0.22 | 1.21 | 0.60 |
| 2014 | -0.01 | 1.22 | 0.71 | -0.60 | -1.89 | 1.22 | 0.71 |
| 2015 | 0.46 | 0.56 | 0.23 | 1.19 | 0.33 | 0.56 | 0.23 |
| 2016 | 0.32 | -0.57 | -0.94 | -0.28 | -1.41 | -0.57 | -0.94 |
| 2017 | 0.19 | 1.82 | 1.41 | 1.60 | 0.51 | 1.82 | 1.41 |
| 2018 | 0.40 | -1.77 | -2.19 | 0.54 | -0.53 | -1.77 | -2.19 |
| 2019 | 0.22 | -0.60 | -0.92 | 0.13 | -0.77 | -0.60 | -0.92 |
| 2020 | 0.24 | -0.53 | -0.73 | -0.41 | -0.92 | -0.53 | -0.73 |
| 2021 | 0.80 | 2.97 | 2.68 | 1.94 | 1.10 | 2.97 | 2.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -86% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.74% against 0.74%).
- Against the market: long side 0.88% a year (Sharpe 0.60), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share 120%. Raw: long 8.75%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.10% | 0.11 | 0.28 |
| mid | 24% | 0.18% | 0.19 | 0.31 |
| high | 63% | 0.46% | 0.44 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.100% | -13.5% | 2285 |
| NIHD@2004-01-02 | NIHD | 0.065% | 8.8% | 420 |
| NVAX@2004-01-02 | NVAX | 0.054% | 7.2% | 912 |
| BLUE@2013-06-19 | BLUE | 0.046% | 6.3% | 1612 |
| AMD@2004-01-02 | AMD | 0.042% | 5.6% | 1385 |
| RUBI@2014-04-02 | MGNI | 0.041% | 5.5% | 691 |
| MU@2004-01-02 | MU | 0.041% | 5.5% | 2211 |
| W@2014-10-02 | W | -0.040% | -5.4% | 1223 |
| PTC@2004-01-02 | PAR | 0.039% | 5.3% | 442 |
| ENPH@2012-03-30 | ENPH | 0.039% | 5.2% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2010% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00193 | 103.9% | -0.2007% | -2.7% |  |
| 2012-09-20 | SWKS@2004-01-02 | SWKS | -0.01040 | -18.5% | 0.1923% | 2.6% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.00742 | 25.1% | 0.1865% | 2.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00265 | -69.4% | -0.1838% | -2.5% |  |
| 2012-10-04 | INFA@2004-01-02 | INFA | -0.00788 | -22.6% | 0.1781% | 2.4% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | -0.00748 | -23.2% | 0.1733% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1694% | 2.3% |  |
| 2012-05-23 | DELL@2004-01-02 | DELL | -0.00920 | -17.2% | 0.1580% | 2.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00230 | 61.9% | 0.1426% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -115% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.54% against 0.52%).
- Against the market: long side 0.79% a year (Sharpe 0.64), short side -0.27% (Sharpe -0.23; positive = its names lagged the market); long share 151%. Raw: long 8.66%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.35% | 0.50 | 0.27 |
| mid | 17% | 0.09% | 0.12 | 0.31 |
| high | 16% | 0.08% | 0.10 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JCP@2004-01-02 | JCP | -0.064% | -12.4% | 1287 |
| BBBY@2004-01-02 | BBBY | -0.046% | -8.9% | 2319 |
| WDC@2004-01-02 | WDC | -0.039% | -7.5% | 2354 |
| STRP@2013-08-01 |  | 0.038% | 7.4% | 441 |
| ATRO@2004-01-02 | ATRO | -0.035% | -6.8% | 1724 |
| RUBI@2014-04-02 | MGNI | 0.033% | 6.4% | 616 |
| MRO@2004-01-02 | MRO | 0.033% | 6.3% | 2293 |
| W@2014-10-02 | W | -0.032% | -6.1% | 1122 |
| TEX@2004-01-02 | TEX | 0.031% | 6.0% | 2289 |
| TDSC@2004-01-02 | DDD | 0.031% | 5.9% | 1807 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00150 | 151.2% | 0.2264% | 4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00168 | 130.4% | 0.2194% | 4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2088% | -4.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00155 | 112.4% | 0.1740% | 3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00148 | 114.4% | 0.1690% | 3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1594% | -3.1% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00819 | 18.8% | -0.1539% | -3.0% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.00703 | -19.7% | -0.1386% | -2.7% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | -0.00536 | -23.2% | 0.1243% | 2.4% |  |
| 2012-09-20 | SWKS@2004-01-02 | SWKS | -0.00668 | -18.5% | 0.1236% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.25 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **10,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
