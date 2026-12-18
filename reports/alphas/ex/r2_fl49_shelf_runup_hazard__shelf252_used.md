# r2_fl49_shelf_runup_hazard__shelf252_used

FL49 used shelves: -1 for a firm whose latest non-automatic shelf (known in the last 252 sessions) has an offering prospectus known since (the complement of the open flag among shelf filers); others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.00 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 47% / -17% |
| rank IC (1 session ahead), mean | -0.0063 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.40 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0103 / -1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 4.00% |
| daily turnover | 4.3% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 3.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.58 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.57 |
| residual Sharpe after momentum and reversal | 1.00 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.66 |
| rank IC x 100 | -0.63 | 0.09 |
| IC t-stat | -2.40 | 0.54 |
| P&L t-stat, gross, unsmoothed | 2.56 | 1.74 |
| Sharpe, gross, best-net half-life | 0.85 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 | 0.50 |
| best-net half-life | 2 | 2 |
| style R² | 0.20 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **1.00** | -0.33 | -0.02 | 0.07 |
| unsmoothed (h0) | 0.83 | 0.97 | -0.33 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.25 | 0.05 | 0.02 | -0.23 | -0.28 | 0.01 | -0.09 | 0.05 | 0.10 | 0.18 | 0.29 | 0.21 | -0.11 | 0.20 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.67 | 0.83 | 3.82% | 0.67% | 5.4% |
| 2 | 0.71 | 0.85 | 4.00% | 0.54% | 4.3% |
| 5 | 0.69 | 0.83 | 3.89% | 0.50% | 4.0% |
| 10 | 0.66 | 0.79 | 3.66% | 0.47% | 3.8% |
| 20 | 0.62 | 0.75 | 3.33% | 0.45% | 3.6% |
| 40 | 0.56 | 0.69 | 2.84% | 0.43% | 3.5% |
| 60 | 0.53 | 0.67 | 2.59% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.63 | -0.63 | -0.64 | -0.62 | -0.61 | -0.61 | -0.60 | -0.62 | -0.61 | -0.62 | -0.61 | -0.61 | -0.61 | -0.60 | -0.59 | -0.58 | -0.59 | -0.59 | -0.61 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.49 | 1.67 | 1.51 | 1.59 | 1.40 | 1.67 | 1.51 |
| 2013 | 0.08 | 1.35 | 1.19 | 1.26 | 1.07 | 1.35 | 1.19 |
| 2014 | -1.25 | -0.58 | -0.74 | -0.39 | -0.56 | -0.58 | -0.74 |
| 2015 | -0.40 | 2.43 | 2.27 | 2.45 | 2.27 | 2.43 | 2.27 |
| 2016 | 0.15 | 1.32 | 1.16 | 1.11 | 0.93 | 1.32 | 1.16 |
| 2017 | -1.15 | 0.40 | 0.24 | 0.42 | 0.24 | 0.40 | 0.24 |
| 2018 | -0.03 | 1.36 | 1.22 | 1.44 | 1.28 | 1.36 | 1.22 |
| 2019 | -0.34 | 0.82 | 0.69 | 0.81 | 0.67 | 0.82 | 0.69 |
| 2020 | -0.00 | -0.49 | -0.60 | -0.55 | -0.68 | -0.49 | -0.60 |
| 2021 | -1.83 | 0.93 | 0.79 | 0.89 | 0.73 | 0.93 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 1% of the gross P&L (47% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 4.81% against 4.79%).
- Against the market: long side 0.94% a year (Sharpe 0.31), short side 3.84% (Sharpe 0.55; positive = its names lagged the market); long share 20%. Raw: long 8.81%, short -4.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 3.00% | 0.75 | 0.43 |
| mid | 45% | 2.17% | 0.63 | 0.32 |
| high | -8% | -0.39% | -0.17 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.410% | -8.6% | 985 |
| MGNX@2013-10-10 | MGNX | -0.368% | -7.7% | 1700 |
| RCPT@2013-05-09 |  | -0.366% | -7.6% | 295 |
| CARA@2014-01-31 | CARA | 0.330% | 6.9% | 1340 |
| OCZ@2010-04-23 | OCZ | 0.300% | 6.3% | 168 |
| ITMN@2004-01-02 |  | -0.288% | -6.0% | 691 |
| TNDM@2013-11-14 | TNDM | -0.250% | -5.2% | 861 |
| DPII@2004-01-02 | INFI | 0.238% | 5.0% | 920 |
| CDLX@2018-02-09 | CDLX | -0.236% | -4.9% | 546 |
| CBAY@2014-06-20 | CBAY | 0.233% | 4.9% | 359 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.01687 | 230.9% | -3.8949% | -8.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01621 | 145.0% | -2.3502% | -4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01292 | 170.8% | -2.2069% | -4.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.02137 | -69.2% | 1.4778% | 3.1% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.02678 | 53.0% | -1.4205% | -3.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01902 | -62.9% | 1.1969% | 2.5% |  |
| 2012-03-06 | ONTY@2007-12-11 | ONTY | -0.02560 | -39.7% | 1.0166% | 2.1% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.02332 | 42.9% | -1.0002% | -2.1% |  |
| 2012-03-09 | JVA@2005-05-03 | JVA | -0.02662 | 35.0% | -0.9327% | -1.9% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01679 | -53.5% | 0.8990% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 0% of the gross P&L (47% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 4.70% against 4.75%).
- Against the market: long side 0.94% a year (Sharpe 0.31), short side 3.79% (Sharpe 0.54; positive = its names lagged the market); long share 20%. Raw: long 8.81%, short -4.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 3.09% | 0.76 | 0.43 |
| mid | 44% | 2.08% | 0.60 | 0.32 |
| high | -9% | -0.42% | -0.18 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.419% | -8.8% | 985 |
| RCPT@2013-05-09 |  | -0.374% | -7.9% | 295 |
| MGNX@2013-10-10 | MGNX | -0.368% | -7.8% | 1700 |
| CARA@2014-01-31 | CARA | 0.318% | 6.7% | 1340 |
| OCZ@2010-04-23 | OCZ | 0.280% | 5.9% | 168 |
| ITMN@2004-01-02 |  | -0.273% | -5.7% | 691 |
| CBAY@2014-06-20 | CBAY | 0.252% | 5.3% | 359 |
| KNDI@2008-03-18 | KNDI | 0.247% | 5.2% | 985 |
| TNDM@2013-11-14 | TNDM | -0.240% | -5.1% | 861 |
| EOLS@2018-02-08 | EOLS | 0.235% | 4.9% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.01696 | 230.9% | -3.9161% | -8.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01668 | 145.0% | -2.4186% | -5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01289 | 170.8% | -2.2008% | -4.6% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.02699 | 53.0% | -1.4315% | -3.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.02069 | -69.2% | 1.4313% | 3.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01905 | -62.9% | 1.1985% | 2.5% |  |
| 2012-03-06 | ONTY@2007-12-11 | ONTY | -0.02677 | -39.7% | 1.0630% | 2.2% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.02412 | 42.9% | -1.0343% | -2.2% |  |
| 2012-03-09 | JVA@2005-05-03 | JVA | -0.02691 | 35.0% | -0.9426% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00955 | 95.2% | -0.9093% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.38 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **51,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
