# r2_fs77_cfo_reclass_up__lev

The main score only for event firms with liabilities / assets above the session's universe median (other event names 0).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.28 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.31 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 54% / 4% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0104 / -2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.29 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.08 | 0.06 |
| residual Sharpe after momentum and reversal | 0.28 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.25 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 0.79 | 1.06 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.20 |
| Sharpe, gross, best-net half-life | 0.34 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.18 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.34 | **0.28** | -0.03 | 0.10 | 0.01 |
| unsmoothed (h0) | 0.08 | 0.00 | 0.00 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.01 | -0.05 | 0.07 | 0.05 | -0.01 | -0.09 | 0.01 | -0.00 | 0.01 | -0.01 | 0.05 | -0.05 | -0.03 | 0.03 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.08 | -0.36% | 0.47% | 3.7% |
| 2 | 0.05 | 0.20 | 0.19% | 0.38% | 3.0% |
| 5 | 0.13 | 0.28 | 0.52% | 0.35% | 2.8% |
| 10 | 0.20 | 0.34 | 0.78% | 0.33% | 2.6% |
| 20 | 0.17 | 0.31 | 0.68% | 0.32% | 2.5% |
| 40 | 0.15 | 0.28 | 0.57% | 0.30% | 2.4% |
| 60 | 0.07 | 0.20 | 0.26% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.20 | 0.17 | 0.15 | 0.14 | 0.16 | 0.18 | 0.20 | 0.19 | 0.18 | 0.19 | 0.21 | 0.22 | 0.25 | 0.23 | 0.28 | 0.32 | 0.29 | 0.29 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.78 | -0.76 | -0.96 | -0.71 | -0.96 | -0.76 | -0.96 |
| 2013 | -0.08 | 2.22 | 2.03 | 1.93 | 1.69 | 2.22 | 2.03 |
| 2014 | 0.47 | 1.65 | 1.43 | 1.82 | 1.55 | 1.65 | 1.43 |
| 2015 | 0.45 | 0.22 | 0.02 | 0.36 | 0.13 | 0.22 | 0.02 |
| 2016 | 0.30 | -0.26 | -0.46 | -0.98 | -1.21 | -0.26 | -0.46 |
| 2017 | 0.70 | 0.11 | -0.13 | -0.10 | -0.38 | 0.11 | -0.13 |
| 2018 | 3.36 | 0.54 | 0.40 | -0.41 | -0.59 | 0.54 | 0.40 |
| 2019 | -1.02 | -1.20 | -1.28 | -1.54 | -1.65 | -1.20 | -1.28 |
| 2020 | 0.50 | 0.20 | 0.10 | -0.45 | -0.57 | 0.20 | 0.10 |
| 2021 | -0.56 | 1.35 | 1.23 | 1.21 | 1.04 | 1.35 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.34

- Top 1% of name-days: 66% of the gross P&L (54% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.18% against 1.32%).
- Against the market: long side 1.42% a year (Sharpe 0.44), short side -0.11% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.53%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 1.37% | 0.54 | 0.28 |
| mid | 8% | 0.11% | 0.05 | 0.28 |
| high | -12% | -0.16% | -0.07 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.652% | -49.3% | 927 |
| LC@2014-12-11 | LC | 0.496% | 37.4% | 815 |
| PZZA@2004-01-02 | PZZA | -0.445% | -33.6% | 2144 |
| CWH@2016-10-07 | CWH | 0.410% | 31.0% | 697 |
| SI@2019-11-07 | SI | 0.388% | 29.3% | 232 |
| TSLA@2010-06-29 | TSLA | 0.331% | 25.0% | 2105 |
| VLY@2004-01-02 | VLY | 0.309% | 23.3% | 2144 |
| CURO@2017-12-07 | CURO | -0.301% | -22.7% | 169 |
| ENSG@2007-11-09 | ENSG | -0.251% | -19.0% | 2144 |
| CRK@2004-01-02 | CRK | -0.236% | -17.8% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.04405 | 38.8% | -1.7074% | -12.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.03253 | 47.8% | 1.5553% | 11.8% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.04276 | -33.2% | -1.4181% | -10.7% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.03496 | -39.7% | 1.3868% | 10.5% |  |
| 2020-03-24 | CWH@2016-10-07 | CWH | 0.04222 | 29.0% | 1.2260% | 9.3% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.04484 | -26.5% | -1.1893% | -9.0% |  |
| 2020-03-16 | CUBI@2013-05-16 | CUBI | -0.04664 | -22.6% | 1.0532% | 8.0% |  |
| 2020-03-24 | RUN@2015-08-05 | RUN | -0.04322 | 23.7% | -1.0254% | -7.8% |  |
| 2020-03-12 | RUN@2015-08-05 | RUN | -0.04534 | -22.4% | 1.0152% | 7.7% |  |
| 2019-10-03 | GPRO@2014-06-26 | GPRO | 0.05310 | -19.0% | -1.0091% | -7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -142% of the gross P&L (54% of the absolute contributions); top 10 names: -139%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.16% against 0.31%).
- Against the market: long side 0.65% a year (Sharpe 0.21), short side -0.34% (Sharpe -0.11; positive = its names lagged the market); long share 211%. Raw: long 6.80%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 275% | 0.87% | 0.35 | 0.27 |
| mid | -31% | -0.10% | -0.04 | 0.27 |
| high | -144% | -0.45% | -0.22 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LC@2014-12-11 | LC | 0.648% | 205.8% | 787 |
| RUN@2015-08-05 | RUN | -0.643% | -204.4% | 855 |
| PZZA@2004-01-02 | PZZA | -0.363% | -115.4% | 2072 |
| SI@2019-11-07 | SI | 0.360% | 114.4% | 231 |
| TSLA@2010-06-29 | TSLA | 0.344% | 109.3% | 2033 |
| X@2004-01-02 | X | -0.313% | -99.4% | 2072 |
| CURO@2017-12-07 | CURO | -0.284% | -90.4% | 154 |
| CRK@2004-01-02 | CRK | -0.204% | -64.9% | 839 |
| TWGP@2004-10-21 | TWGP | 0.204% | 64.7% | 462 |
| WTW@2004-01-02 | WW | -0.184% | -58.4% | 1966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.04107 | 38.8% | -1.5920% | -50.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.03284 | 47.8% | 1.5704% | 50.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.03570 | -39.7% | 1.4162% | 45.1% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.03962 | -33.2% | -1.3138% | -41.8% |  |
| 2020-03-24 | CWH@2016-10-07 | CWH | 0.03991 | 29.0% | 1.1589% | 36.9% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.04154 | -26.5% | -1.1018% | -35.1% |  |
| 2020-05-08 | CWH@2016-10-07 | CWH | 0.03601 | 29.5% | 1.0627% | 33.8% |  |
| 2019-10-03 | GPRO@2014-06-26 | GPRO | 0.05311 | -19.0% | -1.0095% | -32.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01662 | -59.5% | 0.9893% | 31.5% |  |
| 2020-03-24 | RUN@2015-08-05 | RUN | -0.04087 | 23.7% | -0.9696% | -30.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.08 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **31,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
