# r2_ps6_rev_ex_jump__1530_k3

__1530 over day t and t-1, t-2 (k = 3).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.12 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.20 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.89 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 23.7% |
| cost-model cost a year | 7.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.78% / 1.73% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.02 | 0.57 |
| residual Sharpe after momentum and reversal | 1.12 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.87 |
| rank IC x 100 | 0.40 | 0.48 |
| IC t-stat | 2.58 | 2.51 |
| P&L t-stat, gross, unsmoothed | 2.89 | 1.86 |
| Sharpe, gross, best-net half-life | 0.94 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.04 |
| best-net half-life | 10 | 20 |
| style R² | 0.66 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.15 | **1.12** | -0.01 | 0.87 | 0.82 |
| unsmoothed (h0) | 1.02 | 0.69 | 0.01 | 0.60 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.36 | 0.08 | -0.10 | 0.07 | 0.22 | -0.20 | -0.74 | -0.04 | -0.24 | 0.09 | 0.22 | 0.13 | 0.04 | -0.01 | 0.66 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 1.02 | -6.62% | 9.80% | 77.7% |
| 2 | -0.51 | 1.15 | -1.83% | 5.77% | 45.8% |
| 5 | -0.09 | 1.06 | -0.34% | 4.03% | 32.0% |
| 10 | 0.07 | 0.94 | 0.27% | 2.99% | 23.7% |
| 20 | 0.06 | 0.71 | 0.22% | 2.19% | 17.4% |
| 40 | -0.06 | 0.42 | -0.24% | 1.62% | 12.9% |
| 60 | -0.15 | 0.26 | -0.59% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.15 | 0.01 | -0.07 | -0.11 | 0.00 | 0.07 | -0.15 | -0.21 | -0.12 | 0.10 | 0.21 | 0.08 | -0.06 | -0.09 | -0.03 | 0.04 | -0.02 | -0.07 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.85 | -0.87 | 3.01 | -3.75 | 1.97 | 0.34 |
| 2013 | 0.36 | 3.49 | -0.69 | 2.84 | -4.27 | 2.48 | 0.42 |
| 2014 | 0.33 | 0.34 | -2.27 | 0.36 | -4.33 | -0.41 | -1.60 |
| 2015 | 0.60 | 0.99 | -1.44 | 0.71 | -3.72 | 0.09 | -1.01 |
| 2016 | 0.55 | 1.02 | -1.47 | 2.36 | -1.84 | 1.27 | -0.05 |
| 2017 | 0.78 | 2.10 | -1.06 | 2.03 | -3.53 | 2.05 | 0.42 |
| 2018 | 0.10 | 0.83 | -2.16 | 0.64 | -4.73 | 0.19 | -1.31 |
| 2019 | -0.33 | 0.03 | -2.47 | -0.70 | -5.15 | 1.80 | 0.40 |
| 2020 | 1.30 | 2.30 | 1.60 | 1.98 | 0.70 | 1.54 | 1.16 |
| 2021 | -0.10 | 0.15 | -1.21 | -0.34 | -2.88 | 0.62 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.15

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 4.20% against 4.19%).
- Against the market: long side 2.07% a year (Sharpe 1.06), short side 2.13% (Sharpe 1.20; positive = its names lagged the market); long share 49%. Raw: long 9.91%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.57% | 1.12 | 0.33 |
| mid | 34% | 1.43% | 0.99 | 0.34 |
| high | 28% | 1.18% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UAUA@2006-02-02 | UAL | 0.033% | 0.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.031% | 0.7% | 1972 |
| INSM@2004-01-02 | INSM | 0.030% | 0.7% | 2055 |
| BZH@2004-01-02 | BZH | 0.030% | 0.7% | 2307 |
| IPOA@2017-09-29 | SPCE | -0.030% | -0.7% | 545 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.6% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.026% | 0.6% | 2390 |
| CD@2004-01-02 | CAR | -0.026% | -0.6% | 2517 |
| ARCT@2017-11-16 | ARCT | -0.025% | -0.6% | 357 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00092 | 281.1% | -0.2588% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2350% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1733% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00164 | 99.8% | -0.1636% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1541% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1367% | 0.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00098 | 140.1% | 0.1367% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00142 | 96.0% | -0.1363% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00143 | 95.1% | -0.1362% | -0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1360% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.44% against 3.42%).
- Against the market: long side 1.36% a year (Sharpe 0.77), short side 2.06% (Sharpe 1.24; positive = its names lagged the market); long share 40%. Raw: long 9.22%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 2.36% | 1.78 | 0.34 |
| mid | 17% | 0.58% | 0.41 | 0.34 |
| high | 14% | 0.48% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.037% | -1.1% | 1742 |
| PBYI@2012-10-19 | PBYI | 0.031% | 0.9% | 1972 |
| GME@2004-01-02 | GME | -0.031% | -0.9% | 2285 |
| IMMU@2004-01-02 |  | -0.030% | -0.9% | 920 |
| IPOA@2017-09-29 | SPCE | -0.030% | -0.9% | 545 |
| UNT@2004-01-02 | UNT | -0.028% | -0.8% | 1929 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.8% | 2517 |
| BZH@2004-01-02 | BZH | 0.025% | 0.7% | 2307 |
| SNTA@2007-02-06 | MDGL | 0.025% | 0.7% | 1319 |
| MBI@2004-01-02 | MBI | -0.025% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2503% | 0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00078 | 281.1% | -0.2191% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2002% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1614% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1587% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1341% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00133 | 99.8% | -0.1329% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00110 | 119.6% | 0.1310% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1254% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1202% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.18 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **2,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
