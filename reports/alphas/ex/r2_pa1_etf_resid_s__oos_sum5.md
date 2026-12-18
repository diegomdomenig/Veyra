# r2_pa1_etf_resid_s__oos_sum5

Minus the 5-session sum of out-of-sample hedged residuals over their 63-session sd x sqrt 5.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.60 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.08 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 12.2% |
| cost-model cost a year | 4.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 1.06% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.94 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.76 | 0.68 |
| residual Sharpe after momentum and reversal | 0.60 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.96 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.30 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.60 |
| Sharpe, gross, best-net half-life | 0.99 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.03 | **0.60** | 0.08 | 0.49 | 0.55 |
| unsmoothed (h0) | 0.76 | 0.02 | 0.08 | 0.65 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.31 | 0.09 | -0.09 | 0.04 | 0.26 | 0.01 | -0.55 | 0.07 | -0.19 | -0.01 | 0.15 | 0.06 | 0.11 | 0.09 | 0.39 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.76 | -5.56% | 7.37% | 58.5% |
| 2 | -0.79 | 0.89 | -2.06% | 4.15% | 32.9% |
| 5 | -0.31 | 0.98 | -0.79% | 3.02% | 24.0% |
| 10 | -0.02 | 1.03 | -0.05% | 2.37% | 18.8% |
| 20 | 0.13 | 1.02 | 0.32% | 1.93% | 15.3% |
| 40 | 0.21 | 1.00 | 0.50% | 1.65% | 13.1% |
| 60 | 0.25 | 0.99 | 0.59% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.09 | 0.12 | 0.09 | 0.07 | 0.07 | 0.10 | 0.12 | 0.16 | 0.15 | 0.15 | 0.12 | 0.11 | 0.06 | 0.07 | 0.16 | 0.05 | -0.04 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.84 | -1.15 | 1.52 | -4.96 | 1.96 | 0.86 |
| 2013 | 0.14 | 0.27 | -2.00 | 1.92 | -5.17 | -0.13 | -1.39 |
| 2014 | -0.23 | 1.04 | -0.38 | -0.02 | -4.60 | 0.17 | -0.64 |
| 2015 | 0.12 | 0.90 | -0.80 | 1.11 | -3.97 | 0.07 | -0.81 |
| 2016 | -0.41 | 1.10 | -0.38 | -0.64 | -5.18 | 1.13 | 0.20 |
| 2017 | 0.30 | 1.48 | -0.55 | 1.49 | -5.29 | 1.72 | 0.59 |
| 2018 | 0.17 | 0.99 | -0.84 | 1.31 | -3.78 | -0.23 | -1.28 |
| 2019 | -0.64 | 0.65 | -0.88 | -1.16 | -5.27 | 1.66 | 0.62 |
| 2020 | 0.44 | 1.37 | 0.91 | 1.74 | 0.59 | 0.97 | 0.59 |
| 2021 | 0.38 | 2.13 | 1.28 | 0.94 | -1.63 | 2.68 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.03

- Top 1% of name-days: 51% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.63% against 2.57%).
- Against the market: long side 1.32% a year (Sharpe 1.00), short side 1.26% (Sharpe 0.96; positive = its names lagged the market); long share 51%. Raw: long 9.18%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.32% | 0.32 | 0.33 |
| mid | 42% | 1.09% | 1.01 | 0.33 |
| high | 45% | 1.16% | 0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.038% | 1.5% | 2205 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.1% | 1576 |
| WDR@2004-01-02 | WDR | 0.026% | 1.0% | 2279 |
| BTE@2006-03-27 | BTE | -0.026% | -1.0% | 944 |
| DSW@2005-06-29 | DBI | 0.026% | 1.0% | 2075 |
| INGN@2014-02-14 | INGN | -0.025% | -1.0% | 1576 |
| MXWL@2004-01-02 | MXWL | -0.025% | -1.0% | 901 |
| HP@2004-01-02 | HP | 0.024% | 1.0% | 2517 |
| WLT@2004-01-02 | WLT | -0.023% | -0.9% | 666 |
| UNXLD@2010-12-10 | UNXL | -0.023% | -0.9% | 383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00060 | 295.4% | -0.1781% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1773% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1705% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00135 | 112.4% | -0.1520% | -0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00145 | 95.9% | 0.1388% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00123 | 112.2% | -0.1381% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00072 | 172.2% | 0.1239% | 0.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00195 | 62.5% | 0.1217% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1195% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1190% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.05% against 2.06%).
- Against the market: long side 1.12% a year (Sharpe 0.79), short side 0.95% (Sharpe 0.68; positive = its names lagged the market); long share 54%. Raw: long 8.99%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.42% | 0.38 | 0.33 |
| mid | 44% | 0.91% | 0.81 | 0.33 |
| high | 35% | 0.73% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.035% | -1.7% | 2205 |
| CWEI@2004-01-02 |  | -0.031% | -1.5% | 1338 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.3% | 901 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.3% | 2390 |
| MGNX@2013-10-10 | MGNX | 0.025% | 1.2% | 1463 |
| XONE@2013-02-07 |  | -0.024% | -1.2% | 1105 |
| TEX@2004-01-02 | TEX | 0.024% | 1.2% | 2517 |
| W@2014-10-02 | W | -0.024% | -1.2% | 1534 |
| CHRS@2014-11-06 | CHRS | 0.023% | 1.1% | 1451 |
| GTHX@2017-05-17 | GTHX | -0.023% | -1.1% | 821 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1572% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1400% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1395% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1212% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1161% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1109% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1093% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1092% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00116 | 92.7% | -0.1073% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00073 | 146.0% | 0.1072% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.03 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **7,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
