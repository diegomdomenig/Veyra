# r2_pa1_etf_resid_s__oos_sum5

Minus the 5-session sum of out-of-sample hedged residuals over their 63-session sd x sqrt 5.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.54 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.02 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 12.3% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.93% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.89 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.73 | 0.65 |
| residual Sharpe after momentum and reversal | 0.54 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.91 |
| rank IC x 100 | 0.04 | 0.06 |
| IC t-stat | 0.35 | 0.42 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.54 |
| Sharpe, gross, best-net half-life | 0.91 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.97 | **0.54** | 0.08 | 0.49 | 0.56 |
| unsmoothed (h0) | 0.73 | 0.01 | 0.08 | 0.64 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.31 | 0.09 | -0.10 | 0.04 | 0.24 | 0.00 | -0.55 | 0.05 | -0.16 | -0.00 | 0.14 | 0.05 | 0.03 | 0.08 | 0.39 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 0.73 | -5.64% | 7.37% | 58.5% |
| 2 | -0.83 | 0.83 | -2.20% | 4.15% | 32.9% |
| 5 | -0.36 | 0.92 | -0.92% | 3.02% | 24.0% |
| 10 | -0.07 | 0.97 | -0.18% | 2.37% | 18.8% |
| 20 | 0.08 | 0.96 | 0.20% | 1.93% | 15.3% |
| 40 | 0.14 | 0.93 | 0.35% | 1.66% | 13.2% |
| 60 | 0.18 | 0.91 | 0.43% | 1.55% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.09 | 0.12 | 0.08 | 0.07 | 0.07 | 0.11 | 0.12 | 0.16 | 0.15 | 0.15 | 0.13 | 0.12 | 0.07 | 0.08 | 0.16 | 0.04 | -0.05 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.72 | -1.27 | 1.39 | -4.98 | 1.93 | 0.82 |
| 2013 | 0.17 | 0.26 | -1.96 | 1.88 | -5.35 | -0.29 | -1.58 |
| 2014 | -0.19 | 1.05 | -0.38 | 0.05 | -4.58 | 0.12 | -0.65 |
| 2015 | 0.11 | 0.65 | -1.04 | 1.02 | -4.07 | -0.18 | -1.06 |
| 2016 | -0.33 | 1.09 | -0.39 | -0.55 | -5.08 | 1.25 | 0.32 |
| 2017 | 0.30 | 1.28 | -0.75 | 1.27 | -5.47 | 1.37 | 0.25 |
| 2018 | 0.14 | 1.16 | -0.68 | 1.28 | -3.82 | -0.09 | -1.16 |
| 2019 | -0.63 | 0.50 | -1.05 | -1.27 | -5.44 | 1.49 | 0.45 |
| 2020 | 0.40 | 1.25 | 0.79 | 1.67 | 0.52 | 0.82 | 0.45 |
| 2021 | 0.40 | 2.17 | 1.32 | 0.99 | -1.56 | 2.79 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.97

- Top 1% of name-days: 48% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.53% against 2.44%).
- Against the market: long side 1.26% a year (Sharpe 0.94), short side 1.19% (Sharpe 0.90; positive = its names lagged the market); long share 52%. Raw: long 9.10%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.33% | 0.31 | 0.33 |
| mid | 42% | 1.03% | 0.97 | 0.33 |
| high | 44% | 1.08% | 0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.037% | 1.5% | 2205 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.2% | 1576 |
| BTE@2006-03-27 | BTE | -0.027% | -1.1% | 944 |
| WDR@2004-01-02 | WDR | 0.026% | 1.1% | 2279 |
| DSW@2005-06-29 | DBI | 0.026% | 1.1% | 2075 |
| INGN@2014-02-14 | INGN | -0.026% | -1.1% | 1576 |
| HP@2004-01-02 | HP | 0.025% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.025% | -1.0% | 901 |
| WLT@2004-01-02 | WLT | -0.024% | -1.0% | 666 |
| UNXLD@2010-12-10 | UNXL | -0.023% | -1.0% | 360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1836% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1778% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1703% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00132 | 112.4% | -0.1489% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00122 | 112.2% | -0.1373% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1265% | 0.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00194 | 62.5% | 0.1214% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00069 | 168.1% | -0.1165% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00144 | 81.1% | -0.1164% | -0.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00201 | 57.4% | 0.1155% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.00% against 1.98%).
- Against the market: long side 1.07% a year (Sharpe 0.75), short side 0.91% (Sharpe 0.66; positive = its names lagged the market); long share 54%. Raw: long 8.92%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.38% | 0.35 | 0.33 |
| mid | 44% | 0.87% | 0.78 | 0.33 |
| high | 37% | 0.73% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.035% | -1.8% | 2205 |
| CWEI@2004-01-02 |  | -0.031% | -1.6% | 1338 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.3% | 901 |
| NAHC@2005-04-21 | HOLI | 0.026% | 1.3% | 2390 |
| MGNX@2013-10-10 | MGNX | 0.025% | 1.3% | 1463 |
| TEX@2004-01-02 | TEX | 0.023% | 1.2% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.023% | 1.2% | 1451 |
| GTHX@2017-05-17 | GTHX | -0.023% | -1.2% | 821 |
| SLCA@2012-02-01 | SLCA | 0.023% | 1.2% | 1660 |
| XONE@2013-02-07 |  | -0.022% | -1.1% | 1045 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00098 | 188.8% | -0.1842% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1563% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1392% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1378% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1196% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1178% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1104% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1103% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00057 | 193.5% | 0.1098% | 0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00117 | 92.7% | -0.1084% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **1,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
