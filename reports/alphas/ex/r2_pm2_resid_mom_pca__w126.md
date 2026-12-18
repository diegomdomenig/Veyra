# r2_pm2_resid_mom_pca__w126

T-stat of the PCA residual over 6-1 months (t-126..t-22).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.02 |
| residual Sharpe after momentum and reversal | -0.01 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.18 |
| rank IC x 100 | 0.57 | 0.63 |
| IC t-stat | 3.94 | 3.66 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.07 |
| Sharpe, gross, best-net half-life | 0.36 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **-0.01** | 0.77 | 0.01 | 0.89 |
| unsmoothed (h0) | 0.24 | -0.14 | 0.61 | -0.03 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.21 | -0.01 | -0.03 | 0.01 | 0.90 | -0.04 | 0.34 | 0.19 | -0.34 | -0.35 | -0.27 | -0.29 | 0.27 | 0.87 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.24 | -1.24% | 1.72% | 13.7% |
| 2 | -0.08 | 0.25 | -0.26% | 0.80% | 6.3% |
| 5 | 0.00 | 0.26 | 0.01% | 0.57% | 4.5% |
| 10 | 0.06 | 0.28 | 0.18% | 0.47% | 3.7% |
| 20 | 0.11 | 0.30 | 0.37% | 0.40% | 3.2% |
| 40 | 0.17 | 0.34 | 0.59% | 0.36% | 2.8% |
| 60 | 0.20 | 0.36 | 0.74% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.56 | 0.54 | 0.54 | 0.54 | 0.55 | 0.55 | 0.55 | 0.55 | 0.54 | 0.53 | 0.53 | 0.54 | 0.54 | 0.54 | 0.54 | 0.55 | 0.56 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.21 | 0.01 | -0.48 | -1.29 | 0.21 | 0.01 |
| 2013 | 0.59 | 0.62 | 0.38 | 0.63 | -0.32 | 0.62 | 0.38 |
| 2014 | 0.45 | 0.02 | -0.23 | 0.29 | -0.64 | 0.02 | -0.23 |
| 2015 | 1.28 | 1.10 | 0.95 | 1.13 | 0.53 | 1.10 | 0.95 |
| 2016 | 0.05 | -1.38 | -1.55 | -1.18 | -1.93 | -1.38 | -1.55 |
| 2017 | 0.75 | 1.30 | 1.12 | 1.17 | 0.40 | 1.30 | 1.12 |
| 2018 | 1.18 | 0.93 | 0.77 | 1.60 | 0.95 | 0.93 | 0.77 |
| 2019 | 0.09 | -0.24 | -0.39 | -0.46 | -1.07 | -0.24 | -0.39 |
| 2020 | 0.56 | 0.14 | 0.03 | -0.25 | -0.65 | 0.14 | 0.03 |
| 2021 | 0.70 | 1.23 | 1.07 | 0.49 | -0.11 | 1.23 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -66% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.28% against 1.33%).
- Against the market: long side 0.87% a year (Sharpe 0.41), short side 0.48% (Sharpe 0.27; positive = its names lagged the market); long share 65%. Raw: long 8.73%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.13% | 0.11 | 0.32 |
| mid | 67% | 0.90% | 0.55 | 0.34 |
| high | 23% | 0.31% | 0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.053% | 4.0% | 695 |
| INHX@2004-06-04 |  | 0.043% | 3.3% | 40 |
| PCYC@2004-01-02 |  | 0.043% | 3.2% | 857 |
| ENPH@2012-03-30 | ENPH | 0.043% | 3.2% | 989 |
| NVDA@2004-01-02 | NVDA | 0.042% | 3.2% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.041% | -3.0% | 1742 |
| TNDM@2013-11-14 | TNDM | 0.040% | 3.0% | 903 |
| ARIA@2004-01-02 |  | 0.038% | 2.9% | 1257 |
| AMC@2013-12-18 | AMC | -0.038% | -2.8% | 1491 |
| AEGR@2010-10-22 | AEGR | 0.038% | 2.8% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00296 | 140.1% | 0.4143% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2762% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00139 | 171.6% | -0.2382% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00155 | 145.0% | 0.2248% | 1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00220 | -81.2% | -0.1788% | -1.3% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1671% | 1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00157 | 103.9% | 0.1626% | 1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00224 | 70.5% | 0.1579% | 1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00135 | 109.7% | -0.1482% | -1.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00212 | 69.2% | 0.1467% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -180% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.72% against 0.74%).
- Against the market: long side 0.60% a year (Sharpe 0.35), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 79%. Raw: long 8.45%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.13% | 0.12 | 0.33 |
| mid | 64% | 0.47% | 0.35 | 0.34 |
| high | 19% | 0.14% | 0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.037% | 5.1% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 4.4% | 2285 |
| AEGR@2010-10-22 | AEGR | 0.032% | 4.3% | 817 |
| YELL@2004-01-02 | YRCW | -0.030% | -4.1% | 1386 |
| PBYI@2012-10-19 | PBYI | -0.030% | -4.1% | 1939 |
| ENPH@2012-03-30 | ENPH | 0.030% | 4.1% | 989 |
| INHX@2004-06-04 |  | 0.029% | 4.0% | 40 |
| AIMT@2015-08-06 |  | -0.029% | -4.0% | 945 |
| TCK@2006-06-29 | TECK | 0.029% | 3.9% | 2434 |
| TNDM@2013-11-14 | TNDM | 0.029% | 3.9% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00202 | 140.1% | 0.2824% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00160 | 171.6% | -0.2748% | -3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00173 | 130.0% | -0.2250% | -3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00076 | 295.4% | -0.2236% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00115 | 146.0% | -0.1674% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00080 | 199.7% | 0.1596% | 2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1336% | -1.8% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1308% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1249% | 1.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00123 | 95.1% | -0.1170% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.58 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **10,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
