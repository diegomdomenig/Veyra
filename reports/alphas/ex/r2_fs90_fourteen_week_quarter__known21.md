# r2_fs90_fourteen_week_quarter__known21

The long quarter itself (96-100 days, other quarters of 89-93 days), +1 for 21 sessions from its first filing (event study: drift after it is known).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.57 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.45 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 458% / 43% / 115% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0406 / -2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.62% / -1.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.36 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.05 | -0.02 |
| residual Sharpe after momentum and reversal | 0.57 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.38 |
| rank IC x 100 | -0.48 | -0.24 |
| IC t-stat | -2.04 | -1.52 |
| P&L t-stat, gross, unsmoothed | 0.16 | -0.07 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.44 | **0.57** | -0.05 | -0.11 | 0.02 |
| unsmoothed (h0) | 0.05 | 0.13 | -0.05 | -0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.05 | -0.07 | 0.04 | 0.00 | -0.09 | -0.07 | 0.12 | 0.00 | 0.01 | 0.05 | -0.04 | -0.02 | -0.07 | -0.09 | 0.05 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.05 | -1.75% | 1.83% | 14.5% |
| 2 | -0.24 | 0.04 | -1.34% | 1.36% | 10.8% |
| 5 | -0.12 | 0.13 | -0.61% | 1.06% | 8.4% |
| 10 | 0.19 | 0.39 | 0.97% | 0.81% | 6.5% |
| 20 | 0.14 | 0.33 | 0.62% | 0.61% | 4.8% |
| 40 | 0.23 | 0.44 | 0.79% | 0.45% | 3.5% |
| 60 | 0.19 | 0.40 | 0.58% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.52 | -0.36 | -0.44 | -0.56 | -0.50 | -0.48 | -0.59 | -0.50 | -0.46 | -0.33 | -0.44 | -0.37 | -0.30 | -0.13 | -0.20 | -0.17 | -0.10 | -0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.87 | 1.05 | 0.78 | 0.45 | 0.01 | 1.05 | 0.78 |
| 2013 | -0.01 | 0.31 | 0.05 | -0.65 | -1.08 | 0.31 | 0.05 |
| 2014 | 0.66 | 1.87 | 1.68 | 0.86 | 0.43 | 1.87 | 1.68 |
| 2015 | -0.74 | -0.57 | -0.81 | -0.59 | -1.00 | -0.57 | -0.81 |
| 2016 | 0.44 | 0.29 | 0.07 | 0.01 | -0.42 | 0.29 | 0.07 |
| 2017 | -0.50 | -0.20 | -0.40 | 0.54 | 0.20 | -0.20 | -0.40 |
| 2018 | -1.05 | 0.51 | 0.30 | -0.38 | -0.62 | 0.51 | 0.30 |
| 2019 | -1.18 | 0.34 | 0.19 | 0.85 | 0.56 | 0.34 | 0.19 |
| 2020 | -0.94 | 0.29 | 0.11 | -0.84 | -1.17 | 0.29 | 0.11 |
| 2021 | -0.90 | 0.40 | 0.18 | 0.92 | 0.55 | 0.40 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.44

- Top 1% of name-days: 458% of the gross P&L (43% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.53% against 1.49%).
- Against the market: long side 2.62% a year (Sharpe 0.69), short side -1.12% (Sharpe -0.59; positive = its names lagged the market); long share 175%. Raw: long 10.48%, short -8.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.18% | 0.08 | 0.31 |
| mid | 24% | 0.36% | 0.17 | 0.32 |
| high | 64% | 0.96% | 0.50 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTPH@2013-03-20 | TTPH | 0.421% | 28.2% | 331 |
| BOOT@2014-10-30 | BOOT | 0.350% | 23.5% | 1471 |
| DLTH@2015-11-20 | DLTH | -0.341% | -22.9% | 816 |
| LRCX@2004-01-02 | LRCX | 0.235% | 15.8% | 2517 |
| FOXF@2013-08-08 | FOXF | 0.202% | 13.6% | 1155 |
| STAA@2004-01-02 | STAA | 0.196% | 13.1% | 819 |
| CREE@2004-01-02 | WOLF | 0.171% | 11.5% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.164% | 11.0% | 2517 |
| QCOM@2004-01-02 | QCOM | 0.162% | 10.9% | 2517 |
| GMCR@2004-01-02 |  | 0.151% | 10.1% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-09 | SGH@2017-05-24 | SGH | 0.06751 | -25.0% | -1.6904% | -11.4% |  |
| 2014-12-18 | TTPH@2013-03-20 | TTPH | 0.06854 | 14.5% | 0.9933% | 6.7% |  |
| 2014-11-24 | TTPH@2013-03-20 | TTPH | 0.08823 | 10.9% | 0.9585% | 6.4% |  |
| 2014-08-12 | LIZ@2004-01-02 | KATE | 0.03721 | -25.4% | -0.9447% | -6.3% |  |
| 2019-12-11 | UNFI@2004-01-02 | UNFI | 0.03294 | -28.4% | -0.9346% | -6.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.01918 | 47.5% | 0.9116% | 6.1% |  |
| 2019-03-29 | SGH@2017-05-24 | SGH | 0.04635 | -19.6% | -0.9068% | -6.1% |  |
| 2014-02-06 | MNST@2004-01-02 | MWW | 0.03722 | 22.9% | 0.8530% | 5.7% |  |
| 2017-11-03 | BOOT@2014-10-30 | BOOT | 0.04547 | 17.9% | 0.8119% | 5.5% |  |
| 2013-03-05 | CREE@2004-01-02 | CREE | 0.05485 | 14.4% | 0.7898% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 1343% of the gross P&L (55% of the absolute contributions); top 10 names: 283%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.31% against 0.28%).
- Against the market: long side 1.82% a year (Sharpe 0.31), short side -1.54% (Sharpe -0.51; positive = its names lagged the market); long share 659%. Raw: long 6.96%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -179% | -0.50% | -0.14 | 0.25 |
| mid | -57% | -0.16% | -0.04 | 0.24 |
| high | 335% | 0.94% | 0.26 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVGO@2009-08-06 | AVGO | -0.583% | -207.9% | 1980 |
| LITE@2015-08-04 | LITE | 0.577% | 205.6% | 992 |
| CREE@2004-01-02 | WOLF | 0.493% | 175.9% | 1980 |
| FNSR@2004-01-02 | FNSR | -0.492% | -175.5% | 1515 |
| SGH@2017-05-24 | SGH | 0.461% | 164.2% | 636 |
| SYMC@2004-01-02 | NLOK | 0.411% | 146.7% | 1980 |
| LRCX@2004-01-02 | LRCX | -0.390% | -139.0% | 1980 |
| MFRM@2011-11-18 |  | -0.370% | -132.0% | 803 |
| PGTI@2006-06-28 | PGTI | 0.360% | 128.2% | 605 |
| SFIX@2017-11-17 | SFIX | 0.327% | 116.6% | 583 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-12 | AVGO@2009-08-06 | AVGO | 0.25139 | -13.7% | -3.4553% | -123.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.06161 | 47.5% | 2.9279% | 104.5% |  |
| 2020-04-06 | METH@2004-01-09 | MEI | 0.33655 | 8.4% | 2.8158% | 100.5% |  |
| 2020-02-04 | MTSI@2012-03-15 | MTSI | 0.36580 | 7.5% | 2.7425% | 97.9% |  |
| 2020-04-29 | SCS@2004-01-02 | SCS | 0.43842 | 5.9% | 2.5888% | 92.4% |  |
| 2018-01-30 | MXIM@2004-01-02 | MXIM | 0.34150 | -6.9% | -2.3498% | -83.9% |  |
| 2013-01-08 | CENTA@2007-02-06 | CENTA | 0.27141 | -8.6% | -2.3293% | -83.1% |  |
| 2018-11-01 | SGH@2017-05-24 | SGH | 0.29893 | 7.2% | 2.1451% | 76.6% |  |
| 2020-02-07 | MTSI@2012-03-15 | MTSI | 0.35885 | -5.8% | -2.0741% | -74.0% |  |
| 2020-06-24 | COHR@2004-01-02 | COHR | 0.33173 | -6.1% | -2.0106% | -71.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.64 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **62,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
