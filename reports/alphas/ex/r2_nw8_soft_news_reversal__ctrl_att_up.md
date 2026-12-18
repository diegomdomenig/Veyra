# r2_nw8_soft_news_reversal__ctrl_att_up

Control for __att: -1 on every name with a positive industry-adjusted 3-session return, 0 otherwise (plain short of the risers, no news input).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.77 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0047 / -1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 21.0% |
| cost-model cost a year | 6.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.92% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.77 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.74 |
| residual Sharpe after momentum and reversal | 0.77 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.80 |
| rank IC x 100 | 0.01 | 0.17 |
| IC t-stat | 0.09 | 1.03 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.18 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.77** | -0.04 | 0.83 | 0.91 |
| unsmoothed (h0) | 0.95 | 0.55 | -0.01 | 0.58 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | 0.00 | -0.10 | 0.06 | 0.24 | -0.46 | -0.53 | -0.15 | -0.32 | 0.21 | 0.31 | 0.23 | 0.23 | -0.09 | 0.62 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 0.95 | -6.75% | 8.90% | 70.6% |
| 2 | -1.10 | 0.96 | -3.56% | 6.42% | 51.0% |
| 5 | -0.56 | 0.88 | -1.95% | 4.74% | 37.6% |
| 10 | -0.29 | 0.79 | -1.01% | 3.57% | 28.4% |
| 20 | -0.20 | 0.58 | -0.75% | 2.64% | 21.0% |
| 40 | -0.25 | 0.30 | -1.01% | 1.96% | 15.5% |
| 60 | -0.31 | 0.15 | -1.28% | 1.67% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | -0.06 | -0.15 | -0.00 | 0.04 | -0.11 | -0.14 | -0.07 | 0.08 | 0.20 | -0.01 | -0.09 | -0.05 | 0.06 | 0.03 | 0.01 | -0.04 | -0.12 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.96 | 2.64 | -1.59 | 4.40 | -2.92 | 2.13 | 0.95 |
| 2013 | 0.09 | 2.48 | -2.57 | 2.52 | -6.14 | 0.51 | -1.03 |
| 2014 | -0.33 | 0.26 | -2.84 | -0.37 | -6.31 | -0.52 | -1.49 |
| 2015 | 0.17 | 0.32 | -2.47 | 1.06 | -4.00 | -1.14 | -1.93 |
| 2016 | -0.68 | -0.59 | -3.60 | -0.38 | -5.66 | 0.81 | -0.31 |
| 2017 | 0.35 | 1.52 | -2.14 | 1.57 | -4.64 | 0.73 | -0.50 |
| 2018 | 0.18 | 1.13 | -2.34 | 1.34 | -4.32 | -0.16 | -1.27 |
| 2019 | -0.85 | -0.19 | -3.35 | -1.28 | -6.86 | 2.06 | 0.93 |
| 2020 | 0.44 | 2.00 | 1.10 | 2.08 | 0.48 | 0.98 | 0.62 |
| 2021 | -0.21 | 0.95 | -0.73 | 0.22 | -2.73 | 1.05 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.11% against 3.11%).
- Against the market: long side 1.66% a year (Sharpe 0.96), short side 1.49% (Sharpe 0.92; positive = its names lagged the market); long share 53%. Raw: long 9.49%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.56% | 0.46 | 0.34 |
| mid | 45% | 1.38% | 1.04 | 0.34 |
| high | 38% | 1.17% | 0.87 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.033% | -1.1% | 2328 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.0% | 2014 |
| PLNT@2015-08-06 | PLNT | 0.030% | 1.0% | 1342 |
| INSM@2004-01-02 | INSM | 0.029% | 0.9% | 2055 |
| UNFI@2004-01-02 | UNFI | -0.027% | -0.9% | 2517 |
| BZH@2004-01-02 | BZH | 0.027% | 0.9% | 2307 |
| SGMS@2004-01-02 | SGMS | -0.026% | -0.8% | 2517 |
| VRX@2004-01-02 | BHC | 0.025% | 0.8% | 2517 |
| GTHX@2017-05-17 | GTHX | -0.025% | -0.8% | 861 |
| MXWL@2004-01-02 | MXWL | -0.024% | -0.8% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00117 | 281.1% | -0.3289% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1892% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00127 | 140.1% | 0.1774% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1624% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1388% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1375% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1215% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1170% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00107 | 108.0% | -0.1159% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1088% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 34% of the gross P&L (10% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.40% against 2.40%).
- Against the market: long side 1.18% a year (Sharpe 0.91), short side 1.24% (Sharpe 0.96; positive = its names lagged the market); long share 49%. Raw: long 9.03%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.83% | 0.82 | 0.34 |
| mid | 40% | 0.97% | 0.88 | 0.34 |
| high | 25% | 0.60% | 0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.032% | -1.3% | 2328 |
| GME@2004-01-02 | GME | -0.030% | -1.3% | 2285 |
| INSM@2004-01-02 | INSM | 0.026% | 1.1% | 2055 |
| CAKE@2004-01-02 | CAKE | 0.025% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.024% | -1.0% | 2014 |
| VRX@2004-01-02 | BHC | 0.023% | 1.0% | 2517 |
| CD@2004-01-02 | CAR | -0.023% | -1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.023% | -1.0% | 901 |
| XONE@2013-02-07 |  | -0.022% | -0.9% | 1195 |
| USM@2004-01-02 | USM | 0.022% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2287% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1832% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1582% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1287% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1092% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00101 | 103.9% | -0.1049% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00074 | 140.1% | 0.1040% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00090 | 108.0% | -0.0972% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00045 | 199.7% | -0.0902% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00058 | 145.0% | 0.0840% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.05 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **67,027**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
