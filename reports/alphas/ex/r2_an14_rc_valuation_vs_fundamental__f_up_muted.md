# r2_an14_rc_valuation_vs_fundamental__f_up_muted

As f_up on upgrades the tape has not confirmed by 15:30 of k (z1530[k] < 0.66).

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 236% / 22% / 38% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0052 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.31 |
| residual Sharpe after momentum and reversal | 0.60 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.60 |
| rank IC x 100 | -0.13 | 0.26 |
| IC t-stat | -0.81 | 1.97 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.05 |
| Sharpe, gross, best-net half-life | 0.68 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.60** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.40 | 0.34 | 0.03 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | -0.05 | 0.14 | -0.09 | 0.11 | 0.13 | -0.03 | -0.12 | 0.15 | -0.02 | 0.02 | 0.01 | 0.02 | -0.02 | 0.11 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.40 | -0.33% | 0.94% | 7.4% |
| 2 | -0.17 | 0.27 | -0.34% | 0.67% | 5.3% |
| 5 | -0.13 | 0.28 | -0.25% | 0.56% | 4.5% |
| 10 | -0.03 | 0.35 | -0.06% | 0.49% | 3.9% |
| 20 | 0.12 | 0.49 | 0.20% | 0.42% | 3.3% |
| 40 | 0.25 | 0.62 | 0.40% | 0.35% | 2.8% |
| 60 | 0.31 | 0.68 | 0.47% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.18 | -0.18 | -0.17 | -0.15 | -0.15 | -0.15 | -0.18 | -0.20 | -0.22 | -0.23 | -0.23 | -0.25 | -0.22 | -0.23 | -0.18 | -0.14 | -0.21 | -0.18 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.52 | 0.16 | 0.66 | -0.02 | 0.52 | 0.16 |
| 2013 | 0.26 | -0.32 | -0.85 | 0.76 | -0.08 | -0.32 | -0.85 |
| 2014 | 0.03 | 0.71 | 0.25 | 0.19 | -0.52 | 0.71 | 0.25 |
| 2015 | 0.13 | -0.80 | -1.22 | -0.11 | -0.68 | -0.80 | -1.22 |
| 2016 | 0.32 | -0.10 | -0.43 | 0.04 | -0.53 | -0.10 | -0.43 |
| 2017 | -1.38 | 0.88 | 0.49 | -1.10 | -1.52 | 0.88 | 0.49 |
| 2018 | -0.19 | 0.33 | 0.08 | 0.30 | -0.05 | 0.33 | 0.08 |
| 2019 | -0.40 | 2.61 | 2.23 | 0.79 | 0.20 | 2.61 | 2.23 |
| 2020 | -0.51 | 0.36 | 0.04 | 0.21 | -0.22 | 0.36 | 0.04 |
| 2021 | -0.60 | 2.59 | 2.20 | 2.04 | 1.42 | 2.59 | 2.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: 236% of the gross P&L (22% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.97% against 1.03%).
- Against the market: long side 0.76% a year (Sharpe 0.40), short side 0.28% (Sharpe 0.26; positive = its names lagged the market); long share 73%. Raw: long 7.92%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.06 | 0.14 |
| mid | 8% | 0.08% | 0.08 | 0.27 |
| high | 96% | 1.00% | 0.70 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.126% | 12.2% | 1350 |
| CMG@2006-01-26 | CMG | 0.106% | 10.2% | 2335 |
| GPRO@2014-06-26 | GPRO | -0.087% | -8.5% | 1083 |
| AMC@2013-12-18 | AMC | 0.083% | 8.0% | 1309 |
| ARNA@2004-01-02 | ARNA | 0.078% | 7.6% | 1386 |
| RIG@2004-01-02 | RIG | 0.075% | 7.2% | 1768 |
| ACHN@2006-10-26 |  | 0.073% | 7.1% | 1029 |
| CHK@2004-01-02 | CHK | -0.069% | -6.6% | 1261 |
| CF@2005-08-11 | CF | 0.068% | 6.6% | 2335 |
| KGC@2004-01-02 | KGC | -0.065% | -6.3% | 1009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01257 | 28.7% | 0.3608% | 3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00376 | 95.2% | 0.3579% | 3.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00250 | 121.7% | 0.3042% | 2.9% |  |
| 2015-03-17 | ESPR@2013-06-26 | ESPR | 0.01005 | 29.2% | 0.2934% | 2.8% |  |
| 2014-07-09 | GIMO@2013-06-12 | GIMO | 0.00893 | -32.4% | -0.2893% | -2.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00301 | 96.0% | 0.2892% | 2.8% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00709 | 36.7% | 0.2606% | 2.5% |  |
| 2018-08-02 | CF@2005-08-11 | CF | 0.02032 | 12.2% | 0.2472% | 2.4% |  |
| 2018-08-09 | CTL@2004-01-02 | CTL | 0.01883 | 13.1% | 0.2468% | 2.4% |  |
| 2012-11-09 | SCLN@2004-01-02 | SCLN | 0.01245 | -19.4% | -0.2410% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 476% of the gross P&L (34% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.79% against 0.82%).
- Against the market: long side 0.58% a year (Sharpe 0.23), short side 0.23% (Sharpe 0.16; positive = its names lagged the market); long share 72%. Raw: long 7.10%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.43% | 0.49 | 0.14 |
| mid | 39% | 0.32% | 0.23 | 0.24 |
| high | 8% | 0.06% | 0.04 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XENT@2014-07-24 | XENT | 0.136% | 16.5% | 1314 |
| AMD@2004-01-02 | AMD | 0.124% | 15.0% | 1223 |
| X@2004-01-02 | X | -0.122% | -14.8% | 2208 |
| APA@2004-01-02 | APA | -0.110% | -13.3% | 2187 |
| AMC@2013-12-18 | AMC | 0.097% | 11.8% | 1189 |
| CHK@2004-01-02 | CHK | -0.094% | -11.4% | 1223 |
| ESPR@2013-06-26 | ESPR | 0.091% | 11.0% | 1460 |
| EOG@2004-01-02 | EOG | 0.091% | 11.0% | 2208 |
| SPR@2006-11-21 | SPR | 0.087% | 10.5% | 2208 |
| CMA@2004-01-02 | CMA | -0.082% | -9.9% | 2208 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-17 | DRIV@2004-01-02 | DRIV | 0.01181 | 42.8% | 0.5054% | 6.1% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.01481 | 33.2% | 0.4912% | 6.0% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.01100 | 42.6% | 0.4691% | 5.7% |  |
| 2016-02-08 | WMB@2004-01-02 | WMB | 0.01219 | -34.8% | -0.4243% | -5.2% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.01029 | 41.1% | 0.4231% | 5.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00442 | 95.2% | 0.4212% | 5.1% |  |
| 2020-03-24 | AXL@2004-01-02 | AXL | 0.00898 | 46.6% | 0.4183% | 5.1% |  |
| 2016-01-14 | WMB@2004-01-02 | WMB | 0.01188 | 34.4% | 0.4087% | 5.0% |  |
| 2017-04-26 | X@2004-01-02 | X | 0.01505 | -26.8% | -0.4030% | -4.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00706 | -53.9% | -0.3802% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.17 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **90,043**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
