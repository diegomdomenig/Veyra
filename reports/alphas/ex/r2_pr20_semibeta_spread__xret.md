# r2_pr20_semibeta_spread__xret

Main score ⟂ [β, 252- and 21-session returns] (cross-sectional OLS).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.11 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.25 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.21 |
| residual Sharpe after momentum and reversal | 0.11 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.27 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 1.36 | 1.43 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.62 |
| Sharpe, gross, best-net half-life | 0.26 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.00 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.26 | **0.11** | 0.05 | 0.07 | 0.04 |
| unsmoothed (h0) | 0.23 | -0.08 | 0.08 | 0.16 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | 0.11 | 0.15 | -0.12 | 0.12 | 0.14 | -0.15 | 0.37 | -0.08 | -0.17 | -0.12 | -0.12 | -0.08 | 0.30 | 0.24 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.23 | -0.89% | 1.11% | 8.8% |
| 2 | -0.20 | 0.22 | -0.40% | 0.58% | 4.6% |
| 5 | -0.14 | 0.22 | -0.27% | 0.45% | 3.5% |
| 10 | -0.10 | 0.23 | -0.20% | 0.38% | 3.0% |
| 20 | -0.08 | 0.24 | -0.14% | 0.34% | 2.7% |
| 40 | -0.04 | 0.26 | -0.07% | 0.31% | 2.5% |
| 60 | -0.04 | 0.26 | -0.08% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.16 | 0.14 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.10 | 0.11 | 0.11 | 0.10 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.25 | -0.12 | 0.61 | -0.23 | 0.25 | -0.12 |
| 2013 | 0.45 | 1.44 | 1.03 | 1.21 | 0.19 | 1.44 | 1.03 |
| 2014 | -0.26 | -0.09 | -0.47 | -0.46 | -1.38 | -0.09 | -0.47 |
| 2015 | -0.24 | -0.27 | -0.67 | 0.07 | -0.82 | -0.27 | -0.67 |
| 2016 | 0.11 | -0.97 | -1.22 | -0.83 | -1.42 | -0.97 | -1.22 |
| 2017 | 0.75 | 1.41 | 1.09 | 0.79 | -0.12 | 1.41 | 1.09 |
| 2018 | -0.45 | -1.10 | -1.50 | -1.20 | -2.18 | -1.10 | -1.50 |
| 2019 | 0.26 | 1.01 | 0.61 | 0.89 | -0.00 | 1.01 | 0.61 |
| 2020 | 0.35 | 1.19 | 0.89 | 1.27 | 0.85 | 1.19 | 0.89 |
| 2021 | 0.33 | 0.17 | -0.02 | -0.06 | -0.61 | 0.17 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.26

- Top 1% of name-days: -60% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.49% against 0.49%).
- Against the market: long side 0.09% a year (Sharpe 0.07), short side 0.39% (Sharpe 0.32; positive = its names lagged the market); long share 19%. Raw: long 7.96%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -89% | -0.43% | -0.41 | 0.36 |
| mid | 84% | 0.41% | 0.40 | 0.34 |
| high | 105% | 0.51% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.039% | -8.1% | 1491 |
| SSYS@2004-01-02 | SSYS | -0.038% | -7.8% | 2517 |
| TDSC@2004-01-02 | DDD | -0.038% | -7.8% | 2434 |
| SM@2004-01-02 | SM | 0.036% | 7.4% | 2307 |
| BOOT@2014-10-30 | BOOT | 0.035% | 7.2% | 1471 |
| SDRL@2010-04-15 | SDRL | 0.035% | 7.2% | 1151 |
| FIZ@2004-01-02 | FIZZ | -0.033% | -6.9% | 1471 |
| ARRY@2004-01-02 |  | -0.033% | -6.8% | 1023 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 6.8% | 2331 |
| NAV@2004-01-02 |  | -0.032% | -6.7% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00154 | 199.7% | -0.3075% | -6.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2537% | 5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2135% | 4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1932% | -4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00130 | 145.0% | -0.1883% | -3.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00264 | 68.6% | -0.1812% | -3.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00145 | 109.7% | -0.1587% | -3.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00228 | 61.9% | -0.1408% | -2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00145 | 95.2% | -0.1379% | -2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00137 | 98.0% | -0.1340% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -24% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.51% against 0.46%).
- Against the market: long side 0.17% a year (Sharpe 0.12), short side 0.30% (Sharpe 0.24; positive = its names lagged the market); long share 36%. Raw: long 8.04%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.31% | -0.29 | 0.36 |
| mid | 75% | 0.35% | 0.33 | 0.34 |
| high | 93% | 0.43% | 0.49 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.042% | -9.2% | 2434 |
| AMHC@2004-01-02 | TVTY | 0.040% | 8.7% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.039% | 8.4% | 2412 |
| SOLR@2008-07-24 |  | 0.039% | 8.4% | 501 |
| SSYS@2004-01-02 | SSYS | -0.038% | -8.2% | 2517 |
| CPE@2004-01-02 | CPE | 0.035% | 7.6% | 1426 |
| GME@2004-01-02 | GME | -0.035% | -7.6% | 2285 |
| AMC@2013-12-18 | AMC | -0.034% | -7.3% | 1491 |
| PI@2016-07-21 | PI | 0.033% | 7.1% | 1113 |
| CCw@2015-06-19 | CC | -0.032% | -7.0% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00118 | 199.7% | -0.2354% | -5.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00107 | 145.0% | -0.1547% | -3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1514% | -3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1461% | 3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00145 | 98.0% | -0.1421% | -3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00181 | 74.6% | 0.1354% | 2.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00196 | 61.9% | -0.1211% | -2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00096 | 124.5% | -0.1194% | -2.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00117 | 101.1% | 0.1180% | 2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00167 | 68.6% | -0.1143% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.24 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **6,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
