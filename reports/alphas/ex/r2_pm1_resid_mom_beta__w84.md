# r2_pm1_resid_mom_beta__w84

T-stat of the residual over 4-1 months (t-84..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 14% / 24% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.08 |
| residual Sharpe after momentum and reversal | 0.25 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.22 |
| rank IC x 100 | 0.49 | 0.64 |
| IC t-stat | 3.02 | 3.06 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.25 |
| Sharpe, gross, best-net half-life | 0.42 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.25** | 0.95 | -0.01 | 0.92 |
| unsmoothed (h0) | 0.19 | -0.10 | 0.62 | -0.06 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.17 | 0.01 | -0.03 | -0.00 | 0.90 | -0.00 | 0.35 | 0.23 | -0.36 | -0.36 | -0.29 | -0.28 | 0.26 | 0.88 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.19 | -1.80% | 2.22% | 17.6% |
| 2 | -0.16 | 0.20 | -0.56% | 1.01% | 8.0% |
| 5 | -0.05 | 0.22 | -0.17% | 0.72% | 5.7% |
| 10 | 0.04 | 0.26 | 0.14% | 0.58% | 4.6% |
| 20 | 0.13 | 0.32 | 0.52% | 0.49% | 3.9% |
| 40 | 0.22 | 0.37 | 0.94% | 0.42% | 3.4% |
| 60 | 0.28 | 0.42 | 1.25% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.46 | 0.48 | 0.50 | 0.50 | 0.49 | 0.48 | 0.51 | 0.51 | 0.52 | 0.51 | 0.48 | 0.47 | 0.48 | 0.50 | 0.52 | 0.52 | 0.53 | 0.54 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.05 | -0.14 | -1.08 | -2.04 | 0.05 | -0.14 |
| 2013 | 0.47 | 0.59 | 0.37 | 0.58 | -0.52 | 0.59 | 0.37 |
| 2014 | 0.39 | -0.34 | -0.57 | 0.29 | -0.54 | -0.34 | -0.57 |
| 2015 | 1.03 | 1.17 | 1.05 | 0.68 | 0.07 | 1.17 | 1.05 |
| 2016 | 0.13 | -1.20 | -1.37 | -0.41 | -1.29 | -1.20 | -1.37 |
| 2017 | 0.57 | 0.89 | 0.71 | 0.64 | -0.22 | 0.89 | 0.71 |
| 2018 | 0.81 | 1.20 | 1.03 | 0.85 | -0.03 | 1.20 | 1.03 |
| 2019 | -0.04 | -0.28 | -0.42 | -0.67 | -1.44 | -0.28 | -0.42 |
| 2020 | 0.75 | 0.53 | 0.44 | 0.18 | -0.27 | 0.53 | 0.44 |
| 2021 | 0.97 | 1.27 | 1.13 | 0.70 | 0.05 | 1.27 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -56% of the gross P&L (14% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.77% against 1.89%).
- Against the market: long side 1.15% a year (Sharpe 0.45), short side 0.76% (Sharpe 0.36; positive = its names lagged the market); long share 60%. Raw: long 9.00%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.29% | 0.21 | 0.32 |
| mid | 58% | 1.10% | 0.58 | 0.35 |
| high | 27% | 0.50% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | 3.3% | 2285 |
| INHX@2004-06-04 |  | 0.048% | 2.5% | 40 |
| AVII@2004-01-02 | SRPT | 0.046% | 2.4% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.045% | 2.4% | 989 |
| IMMU@2004-01-02 |  | 0.043% | 2.3% | 926 |
| AXSM@2015-11-19 | AXSM | 0.042% | 2.2% | 695 |
| TNDM@2013-11-14 | TNDM | 0.041% | 2.2% | 903 |
| NVDA@2004-01-02 | NVDA | 0.041% | 2.2% | 2517 |
| PCYC@2004-01-02 |  | 0.040% | 2.1% | 857 |
| AEGR@2010-10-22 | AEGR | 0.039% | 2.1% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00328 | 140.1% | 0.4593% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00211 | 199.7% | 0.4223% | 2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00226 | -81.2% | -0.1835% | -1.0% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00131 | 130.0% | -0.1700% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1619% | 0.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00172 | -91.8% | -0.1583% | -0.8% | yes |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00240 | 61.9% | 0.1489% | 0.8% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00289 | 51.3% | 0.1480% | 0.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00303 | 47.2% | 0.1428% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1422% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -171% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.61% against 0.67%).
- Against the market: long side 0.46% a year (Sharpe 0.25), short side 0.22% (Sharpe 0.12; positive = its names lagged the market); long share 68%. Raw: long 8.32%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.11% | -0.10 | 0.33 |
| mid | 81% | 0.54% | 0.37 | 0.34 |
| high | 35% | 0.24% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GTN@2004-01-02 | GTN | -0.029% | -4.4% | 2014 |
| UNT@2004-01-02 | UNT | 0.029% | 4.3% | 1929 |
| HIIQ@2013-02-08 |  | -0.028% | -4.2% | 754 |
| GME@2004-01-02 | GME | 0.028% | 4.1% | 2285 |
| LL@2007-11-09 | LL | 0.027% | 4.1% | 2075 |
| CCXI@2012-02-08 | CCXI | 0.027% | 4.0% | 483 |
| INHX@2004-06-04 |  | 0.027% | 4.0% | 40 |
| ESI@2004-01-02 | ESI | 0.026% | 3.9% | 691 |
| RDC@2004-01-02 |  | -0.026% | -3.8% | 1843 |
| SEDG@2015-03-26 | SEDG | 0.025% | 3.8% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00184 | 140.1% | 0.2572% | 3.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00126 | 199.7% | 0.2520% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00070 | 295.4% | -0.2074% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1749% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00096 | 146.0% | -0.1403% | -2.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00131 | 106.0% | -0.1386% | -2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1328% | 2.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00121 | 109.7% | -0.1325% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00086 | 151.2% | 0.1305% | 2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00102 | 119.6% | -0.1219% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.57 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **8,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
