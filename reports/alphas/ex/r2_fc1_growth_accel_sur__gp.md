# r2_fc1_growth_accel_sur__gp

Gross-profit acceleration: g = SD4(gross profit) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 b).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / -0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.15 |
| residual Sharpe after momentum and reversal | 0.34 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.36 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 2.55 | 2.48 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.45 |
| Sharpe, gross, best-net half-life | 0.49 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.34** | 0.27 | -0.01 | 0.37 |
| unsmoothed (h0) | -0.10 | -0.25 | 0.14 | -0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.09 | 0.02 | 0.02 | -0.02 | -0.03 | 0.55 | -0.01 | 0.06 | 0.17 | -0.19 | -0.16 | -0.13 | -0.05 | 0.18 | 0.37 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.10 | -1.46% | 1.04% | 8.3% |
| 2 | -0.48 | 0.12 | -0.82% | 0.77% | 6.1% |
| 5 | -0.39 | 0.12 | -0.70% | 0.67% | 5.3% |
| 10 | -0.36 | 0.06 | -0.67% | 0.53% | 4.2% |
| 20 | -0.20 | 0.17 | -0.39% | 0.48% | 3.8% |
| 40 | 0.03 | 0.37 | 0.05% | 0.44% | 3.5% |
| 60 | 0.16 | 0.49 | 0.31% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.21 | 0.21 | 0.23 | 0.22 | 0.21 | 0.23 | 0.24 | 0.23 | 0.24 | 0.22 | 0.21 | 0.22 | 0.20 | 0.20 | 0.22 | 0.23 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.72 | 0.35 | 1.26 | 0.58 | 0.72 | 0.35 |
| 2013 | 0.34 | -0.42 | -0.94 | -0.96 | -1.95 | -0.42 | -0.94 |
| 2014 | 0.19 | 0.88 | 0.42 | 0.09 | -1.00 | 0.88 | 0.42 |
| 2015 | 0.49 | 0.39 | 0.05 | 0.14 | -0.77 | 0.39 | 0.05 |
| 2016 | -0.04 | -0.82 | -1.25 | -1.94 | -2.83 | -0.82 | -1.25 |
| 2017 | 0.23 | 3.01 | 2.59 | 0.97 | -0.11 | 3.01 | 2.59 |
| 2018 | 0.48 | 0.05 | -0.36 | 0.59 | -0.33 | 0.05 | -0.36 |
| 2019 | 0.09 | -0.47 | -0.82 | -0.72 | -1.55 | -0.47 | -0.82 |
| 2020 | -0.22 | -0.32 | -0.53 | -0.59 | -1.10 | -0.32 | -0.53 |
| 2021 | 0.31 | 2.43 | 2.14 | 0.14 | -0.58 | 2.43 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -89% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.02% against 0.97%).
- Against the market: long side 1.59% a year (Sharpe 0.90), short side -0.64% (Sharpe -0.41; positive = its names lagged the market); long share 167%. Raw: long 9.47%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.20% | 0.20 | 0.30 |
| mid | 18% | 0.17% | 0.17 | 0.31 |
| high | 62% | 0.60% | 0.55 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.155% | -16.0% | 2285 |
| KMRT@2004-01-02 | SHLD | 0.084% | 8.7% | 1415 |
| MRVL@2004-01-02 | MRVL | 0.074% | 7.6% | 2030 |
| ENDP@2004-01-02 | ENDP | -0.068% | -7.0% | 829 |
| ACOR@2006-02-10 | ACOR | 0.066% | 6.8% | 1209 |
| MU@2004-01-02 | MU | 0.063% | 6.5% | 2262 |
| SOLR@2008-07-24 |  | 0.053% | 5.4% | 311 |
| AMHC@2004-01-02 | TVTY | -0.050% | -5.2% | 1440 |
| AEGR@2010-10-22 | AEGR | 0.049% | 5.1% | 156 |
| PCR@2004-01-02 | TPC | -0.049% | -5.1% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-25 | PSSI@2004-01-02 | PSSI | -0.01109 | 32.3% | -0.3579% | -3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00231 | 134.8% | -0.3119% | -3.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00385 | -73.9% | -0.2846% | -2.9% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | 0.00991 | 24.0% | 0.2382% | 2.5% |  |
| 2012-09-06 | MW@2004-01-02 | MW | -0.01193 | 18.7% | -0.2230% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00236 | 92.7% | -0.2189% | -2.3% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00351 | 62.1% | 0.2180% | 2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00195 | 103.9% | -0.2025% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00134 | 151.2% | 0.2022% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00117 | 172.2% | 0.2011% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 503% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.09% against -0.16%).
- Against the market: long side 1.16% a year (Sharpe 0.69), short side -1.34% (Sharpe -0.86; positive = its names lagged the market); long share -647%. Raw: long 9.04%, short -9.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | -0.18% | -0.21 | 0.29 |
| mid | 10% | -0.02% | -0.02 | 0.32 |
| high | -18% | 0.03% | 0.03 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.124% | -76.0% | 1057 |
| GME@2004-01-02 | GME | -0.084% | 51.2% | 2086 |
| BBBY@2004-01-02 | BBBY | -0.078% | 47.8% | 2255 |
| FSLR@2006-11-17 | FSLR | 0.076% | -46.2% | 2270 |
| CHS@2004-01-02 | CHS | -0.063% | 38.4% | 1499 |
| GCI@2004-01-02 | TGNA | 0.057% | -34.8% | 2281 |
| W@2014-10-02 | W | -0.054% | 32.8% | 1115 |
| CSC@2004-01-02 |  | 0.049% | -30.2% | 1054 |
| MSTR@2004-01-02 | MSTR | 0.048% | -29.4% | 1877 |
| MNK@2013-07-01 | MNK | -0.048% | 29.2% | 869 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-25 | PSSI@2004-01-02 | PSSI | -0.01076 | 32.3% | -0.3472% | 21.3% |  |
| 2012-07-25 | NFLX@2004-01-02 | NFLX | -0.01038 | -25.0% | 0.2598% | -15.9% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | -0.01534 | 16.6% | -0.2551% | 15.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00205 | 114.4% | 0.2348% | -14.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00145 | 151.2% | 0.2187% | -13.4% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | 0.00909 | 24.0% | 0.2186% | -13.4% |  |
| 2012-10-26 | DV@2004-01-02 | DV | -0.00859 | 24.9% | -0.2142% | 13.1% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | 0.00639 | -32.8% | -0.2094% | 12.8% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00989 | 20.9% | 0.2072% | -12.7% |  |
| 2012-02-15 | KMRT@2004-01-02 | SHLD | 0.02569 | 8.0% | 0.2068% | -12.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.29 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **10,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
