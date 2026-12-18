# r2_ps6_rev_ex_jump__1530_k3

__1530 over day t and t-1, t-2 (k = 3).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.03 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.19 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 23.7% |
| cost-model cost a year | 7.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.78% / 1.70% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.82 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.01 | 0.56 |
| residual Sharpe after momentum and reversal | 1.03 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.86 |
| rank IC x 100 | 0.39 | 0.46 |
| IC t-stat | 2.51 | 2.45 |
| P&L t-stat, gross, unsmoothed | 2.85 | 1.82 |
| Sharpe, gross, best-net half-life | 0.94 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.03 |
| best-net half-life | 10 | 20 |
| style R² | 0.66 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.15 | **1.03** | -0.01 | 0.87 | 0.81 |
| unsmoothed (h0) | 1.01 | 0.65 | 0.01 | 0.60 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.36 | 0.08 | -0.10 | 0.08 | 0.25 | -0.19 | -0.74 | -0.02 | -0.26 | 0.10 | 0.23 | 0.14 | 0.14 | 0.01 | 0.66 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 1.01 | -6.68% | 9.79% | 77.7% |
| 2 | -0.52 | 1.15 | -1.87% | 5.77% | 45.8% |
| 5 | -0.09 | 1.06 | -0.34% | 4.03% | 32.0% |
| 10 | 0.07 | 0.94 | 0.25% | 2.98% | 23.7% |
| 20 | 0.05 | 0.70 | 0.17% | 2.19% | 17.4% |
| 40 | -0.07 | 0.41 | -0.28% | 1.62% | 12.9% |
| 60 | -0.16 | 0.25 | -0.62% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.14 | 0.00 | -0.07 | -0.11 | 0.00 | 0.07 | -0.13 | -0.21 | -0.11 | 0.10 | 0.21 | 0.09 | -0.04 | -0.09 | -0.03 | 0.04 | -0.02 | -0.07 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.77 | -0.93 | 2.82 | -3.95 | 2.12 | 0.48 |
| 2013 | 0.35 | 3.50 | -0.67 | 2.84 | -4.20 | 2.42 | 0.34 |
| 2014 | 0.29 | 0.31 | -2.29 | 0.24 | -4.44 | -0.37 | -1.56 |
| 2015 | 0.63 | 0.94 | -1.46 | 0.69 | -3.72 | -0.02 | -1.09 |
| 2016 | 0.51 | 0.88 | -1.59 | 2.24 | -1.91 | 1.21 | -0.09 |
| 2017 | 0.76 | 2.09 | -1.07 | 2.01 | -3.56 | 2.06 | 0.42 |
| 2018 | 0.09 | 0.84 | -2.16 | 0.62 | -4.75 | 0.29 | -1.23 |
| 2019 | -0.31 | 0.09 | -2.40 | -0.64 | -5.06 | 1.86 | 0.46 |
| 2020 | 1.32 | 2.33 | 1.62 | 2.04 | 0.74 | 1.55 | 1.18 |
| 2021 | -0.14 | 0.14 | -1.24 | -0.39 | -2.96 | 0.53 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.15

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 4.16% against 4.15%).
- Against the market: long side 2.09% a year (Sharpe 1.07), short side 2.06% (Sharpe 1.18; positive = its names lagged the market); long share 50%. Raw: long 9.96%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.49% | 1.09 | 0.33 |
| mid | 35% | 1.44% | 0.97 | 0.34 |
| high | 29% | 1.22% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UAUA@2006-02-02 | UAL | 0.034% | 0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 0.7% | 2055 |
| BZH@2004-01-02 | BZH | 0.030% | 0.7% | 2307 |
| IPOA@2017-09-29 | SPCE | -0.030% | -0.7% | 545 |
| PBYI@2012-10-19 | PBYI | 0.028% | 0.7% | 1951 |
| CAKE@2004-01-02 | CAKE | 0.028% | 0.7% | 2517 |
| CD@2004-01-02 | CAR | -0.027% | -0.7% | 2517 |
| GCO@2004-01-02 | GCO | 0.027% | 0.6% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.6% | 2390 |
| UNFI@2004-01-02 | UNFI | -0.026% | -0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00093 | 281.1% | -0.2602% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2414% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1766% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00168 | 99.8% | -0.1675% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00129 | 121.7% | -0.1574% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00110 | 140.1% | 0.1535% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00146 | 95.1% | -0.1391% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1382% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00144 | 96.0% | -0.1378% | -0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1371% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 3.40% against 3.36%).
- Against the market: long side 1.36% a year (Sharpe 0.76), short side 2.00% (Sharpe 1.22; positive = its names lagged the market); long share 40%. Raw: long 9.24%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.27% | 1.76 | 0.33 |
| mid | 17% | 0.58% | 0.41 | 0.34 |
| high | 15% | 0.51% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.038% | -1.1% | 1742 |
| GME@2004-01-02 | GME | -0.032% | -0.9% | 2285 |
| IMMU@2004-01-02 |  | -0.031% | -0.9% | 920 |
| IPOA@2017-09-29 | SPCE | -0.030% | -0.9% | 545 |
| PBYI@2012-10-19 | PBYI | 0.029% | 0.9% | 1951 |
| UNT@2004-01-02 | UNT | -0.028% | -0.8% | 1929 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.8% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.026% | 0.8% | 1319 |
| BZH@2004-01-02 | BZH | 0.026% | 0.8% | 2307 |
| TSRO@2012-06-28 |  | 0.025% | 0.7% | 1399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2546% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2228% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2009% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1632% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00123 | 130.0% | -0.1596% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00136 | 99.8% | -0.1359% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1358% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00110 | 119.6% | 0.1317% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1277% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1245% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.19 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **8,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
