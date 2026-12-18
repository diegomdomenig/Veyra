# r2_fc1_growth_accel_sur__gp

Gross-profit acceleration: g = SD4(gross profit) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 b).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 14% / 6% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.14 |
| residual Sharpe after momentum and reversal | 0.34 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.38 |
| rank IC x 100 | 0.24 | 0.26 |
| IC t-stat | 2.60 | 2.54 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.41 |
| Sharpe, gross, best-net half-life | 0.49 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.34** | 0.27 | -0.01 | 0.37 |
| unsmoothed (h0) | -0.09 | -0.24 | 0.14 | -0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.09 | 0.02 | 0.01 | -0.02 | -0.02 | 0.55 | -0.01 | 0.05 | 0.17 | -0.19 | -0.16 | -0.13 | -0.05 | 0.18 | 0.37 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.09 | -1.45% | 1.04% | 8.3% |
| 2 | -0.47 | 0.13 | -0.81% | 0.77% | 6.1% |
| 5 | -0.38 | 0.12 | -0.69% | 0.67% | 5.3% |
| 10 | -0.34 | 0.08 | -0.63% | 0.53% | 4.2% |
| 20 | -0.17 | 0.21 | -0.32% | 0.47% | 3.8% |
| 40 | 0.06 | 0.40 | 0.11% | 0.44% | 3.5% |
| 60 | 0.15 | 0.49 | 0.31% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.22 | 0.21 | 0.24 | 0.23 | 0.22 | 0.24 | 0.25 | 0.23 | 0.24 | 0.21 | 0.21 | 0.22 | 0.20 | 0.21 | 0.23 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.85 | 0.47 | 1.30 | 0.60 | 0.85 | 0.47 |
| 2013 | 0.36 | -0.41 | -0.93 | -0.93 | -1.92 | -0.41 | -0.93 |
| 2014 | 0.23 | 1.04 | 0.59 | 0.17 | -0.92 | 1.04 | 0.59 |
| 2015 | 0.47 | 0.20 | -0.14 | 0.11 | -0.81 | 0.20 | -0.14 |
| 2016 | -0.02 | -0.67 | -1.09 | -1.88 | -2.77 | -0.67 | -1.09 |
| 2017 | 0.23 | 2.96 | 2.55 | 0.97 | -0.12 | 2.96 | 2.55 |
| 2018 | 0.48 | 0.09 | -0.31 | 0.53 | -0.39 | 0.09 | -0.31 |
| 2019 | 0.12 | -0.35 | -0.69 | -0.60 | -1.43 | -0.35 | -0.69 |
| 2020 | -0.23 | -0.38 | -0.59 | -0.68 | -1.18 | -0.38 | -0.59 |
| 2021 | 0.31 | 2.30 | 2.01 | 0.16 | -0.56 | 2.30 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -90% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.04% against 0.97%).
- Against the market: long side 1.61% a year (Sharpe 0.90), short side -0.65% (Sharpe -0.42; positive = its names lagged the market); long share 168%. Raw: long 9.48%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.29% | 0.29 | 0.30 |
| mid | 10% | 0.10% | 0.10 | 0.31 |
| high | 59% | 0.58% | 0.53 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.158% | -16.2% | 2285 |
| KMRT@2004-01-02 | SHLD | 0.084% | 8.7% | 1415 |
| ENDP@2004-01-02 | ENDP | -0.069% | -7.1% | 829 |
| MRVL@2004-01-02 | MRVL | 0.067% | 6.9% | 1968 |
| ACOR@2006-02-10 | ACOR | 0.066% | 6.8% | 1209 |
| MU@2004-01-02 | MU | 0.064% | 6.6% | 2262 |
| SOLR@2008-07-24 |  | 0.054% | 5.6% | 311 |
| AMHC@2004-01-02 | TVTY | -0.052% | -5.3% | 1440 |
| AEGR@2010-10-22 | AEGR | 0.049% | 5.1% | 156 |
| PCR@2004-01-02 | TPC | -0.049% | -5.1% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-25 | PSSI@2004-01-02 | PSSI | -0.01116 | 32.3% | -0.3602% | -3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00234 | 134.8% | -0.3153% | -3.3% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00390 | -73.9% | -0.2880% | -3.0% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | 0.00968 | 24.0% | 0.2326% | 2.4% |  |
| 2012-09-06 | MW@2004-01-02 | MW | -0.01197 | 18.7% | -0.2237% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00238 | 92.7% | -0.2211% | -2.3% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00350 | 62.1% | 0.2176% | 2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00198 | 103.9% | -0.2055% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00135 | 151.2% | 0.2036% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00116 | 172.2% | 0.1994% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 503% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.08% against -0.15%).
- Against the market: long side 1.16% a year (Sharpe 0.69), short side -1.33% (Sharpe -0.85; positive = its names lagged the market); long share -678%. Raw: long 9.04%, short -9.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | -0.14% | -0.17 | 0.29 |
| mid | 5% | -0.01% | -0.01 | 0.32 |
| high | 2% | -0.00% | -0.00 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.119% | -77.2% | 1057 |
| GME@2004-01-02 | GME | -0.083% | 54.0% | 2086 |
| FSLR@2006-11-17 | FSLR | 0.079% | -51.1% | 2270 |
| BBBY@2004-01-02 | BBBY | -0.078% | 50.4% | 2255 |
| CHS@2004-01-02 | CHS | -0.063% | 40.8% | 1499 |
| GCI@2004-01-02 | TGNA | 0.057% | -37.0% | 2281 |
| W@2014-10-02 | W | -0.054% | 34.8% | 1115 |
| CSC@2004-01-02 |  | 0.050% | -32.2% | 1054 |
| MSTR@2004-01-02 | MSTR | 0.048% | -30.8% | 1877 |
| MNK@2013-07-01 | MNK | -0.048% | 30.8% | 869 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-25 | PSSI@2004-01-02 | PSSI | -0.01078 | 32.3% | -0.3477% | 22.5% |  |
| 2012-07-25 | NFLX@2004-01-02 | NFLX | -0.01039 | -25.0% | 0.2599% | -16.8% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | -0.01553 | 16.6% | -0.2583% | 16.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00205 | 114.4% | 0.2346% | -15.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00145 | 151.2% | 0.2186% | -14.2% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | 0.00903 | 24.0% | 0.2170% | -14.1% |  |
| 2012-01-27 | FSLR@2006-11-17 | FSLR | 0.01834 | 11.2% | 0.2061% | -13.3% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00528 | 38.7% | 0.2045% | -13.2% |  |
| 2012-02-15 | KMRT@2004-01-02 | SHLD | 0.02485 | 8.0% | 0.2000% | -12.9% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00952 | 20.9% | 0.1994% | -12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.31 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **56,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
