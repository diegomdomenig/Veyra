# r2_pm2_resid_mom_pca__w126

T-stat of the PCA residual over 6-1 months (t-126..t-22).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 4.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 4.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.03 |
| residual Sharpe after momentum and reversal | -0.06 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.17 |
| rank IC x 100 | 0.59 | 0.65 |
| IC t-stat | 4.00 | 3.76 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.09 |
| Sharpe, gross, best-net half-life | 0.34 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **-0.06** | 0.77 | 0.01 | 0.89 |
| unsmoothed (h0) | 0.23 | -0.16 | 0.61 | -0.03 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.19 | -0.02 | -0.03 | 0.03 | 0.91 | -0.03 | 0.35 | 0.19 | -0.28 | -0.34 | -0.28 | -0.17 | 0.29 | 0.88 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.23 | -1.25% | 1.72% | 13.7% |
| 2 | -0.09 | 0.25 | -0.27% | 0.80% | 6.3% |
| 5 | -0.00 | 0.26 | -0.00% | 0.57% | 4.5% |
| 10 | 0.04 | 0.26 | 0.14% | 0.46% | 3.7% |
| 20 | 0.10 | 0.29 | 0.32% | 0.40% | 3.2% |
| 40 | 0.15 | 0.32 | 0.54% | 0.36% | 2.8% |
| 60 | 0.18 | 0.34 | 0.68% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.57 | 0.58 | 0.56 | 0.56 | 0.56 | 0.56 | 0.57 | 0.56 | 0.56 | 0.55 | 0.55 | 0.54 | 0.55 | 0.55 | 0.55 | 0.55 | 0.56 | 0.57 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.22 | 0.02 | -0.49 | -1.30 | 0.22 | 0.02 |
| 2013 | 0.56 | 0.68 | 0.43 | 0.73 | -0.23 | 0.68 | 0.43 |
| 2014 | 0.51 | 0.07 | -0.17 | 0.34 | -0.58 | 0.07 | -0.17 |
| 2015 | 1.26 | 1.08 | 0.92 | 1.08 | 0.47 | 1.08 | 0.92 |
| 2016 | 0.05 | -1.47 | -1.64 | -1.23 | -1.99 | -1.47 | -1.64 |
| 2017 | 0.80 | 1.24 | 1.06 | 1.20 | 0.43 | 1.24 | 1.06 |
| 2018 | 1.18 | 0.90 | 0.73 | 1.56 | 0.92 | 0.90 | 0.73 |
| 2019 | 0.10 | -0.23 | -0.38 | -0.48 | -1.09 | -0.23 | -0.38 |
| 2020 | 0.57 | 0.17 | 0.05 | -0.23 | -0.63 | 0.17 | 0.05 |
| 2021 | 0.74 | 1.08 | 0.93 | 0.42 | -0.18 | 1.08 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -79% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.25% against 1.27%).
- Against the market: long side 0.83% a year (Sharpe 0.39), short side 0.45% (Sharpe 0.26; positive = its names lagged the market); long share 65%. Raw: long 8.67%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.32 |
| mid | 69% | 0.87% | 0.54 | 0.34 |
| high | 28% | 0.36% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.053% | 4.1% | 695 |
| INHX@2004-06-04 |  | 0.045% | 3.5% | 40 |
| NVDA@2004-01-02 | NVDA | 0.043% | 3.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.042% | 3.3% | 989 |
| MGNX@2013-10-10 | MGNX | -0.040% | -3.1% | 1742 |
| TNDM@2013-11-14 | TNDM | 0.039% | 3.1% | 903 |
| ARIA@2004-01-02 |  | 0.039% | 3.0% | 1257 |
| AEGR@2010-10-22 | AEGR | 0.039% | 3.0% | 817 |
| AMC@2013-12-18 | AMC | -0.037% | -2.9% | 1491 |
| IMMU@2004-01-02 |  | 0.036% | 2.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00305 | 140.1% | 0.4270% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2680% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00137 | 171.6% | -0.2351% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00154 | 145.0% | 0.2233% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1911% | 1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00222 | -81.2% | -0.1803% | -1.4% | yes |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00085 | 188.8% | -0.1600% | -1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00221 | 70.5% | 0.1556% | 1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00212 | 69.2% | 0.1468% | 1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00134 | 109.7% | -0.1466% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -183% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.73% against 0.73%).
- Against the market: long side 0.59% a year (Sharpe 0.34), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 80%. Raw: long 8.42%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.10% | 0.10 | 0.33 |
| mid | 63% | 0.46% | 0.34 | 0.34 |
| high | 23% | 0.17% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.038% | 5.2% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 4.6% | 2285 |
| AEGR@2010-10-22 | AEGR | 0.033% | 4.5% | 817 |
| INHX@2004-06-04 |  | 0.030% | 4.2% | 40 |
| YELL@2004-01-02 | YRCW | -0.030% | -4.2% | 1386 |
| ENPH@2012-03-30 | ENPH | 0.030% | 4.1% | 989 |
| TCK@2006-06-29 | TECK | 0.030% | 4.1% | 2434 |
| AIMT@2015-08-06 |  | -0.029% | -4.0% | 945 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 4.0% | 2331 |
| PBYI@2012-10-19 | PBYI | -0.029% | -3.9% | 1939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00206 | 140.1% | 0.2893% | 4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00157 | 171.6% | -0.2697% | -3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00172 | 130.0% | -0.2242% | -3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2179% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00087 | 199.7% | 0.1728% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00118 | 146.0% | -0.1721% | -2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00169 | -81.2% | -0.1375% | -1.9% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1308% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00092 | 134.8% | 0.1241% | 1.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00122 | 95.1% | -0.1161% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.58 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **3,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
