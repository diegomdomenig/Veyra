# r2_ps31_ats_signed_move__1530_perp_k1_follow

__1530_perp_k1, large-trade side only: z max(g, 0).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.03 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4990% / 15% / 994% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -2.33 |
| annual return, net of 5 bps | -2.22% |
| daily turnover | 15.9% |
| cost-model cost a year | 6.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.03% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.19 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | 0.19 |
| residual Sharpe after momentum and reversal | 0.03 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.14 |
| rank IC x 100 | -0.12 | -0.17 |
| IC t-stat | -1.24 | -1.20 |
| P&L t-stat, gross, unsmoothed | -0.13 | 0.65 |
| Sharpe, gross, best-net half-life | 0.01 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.03** | 0.43 | -0.26 | 0.66 |
| unsmoothed (h0) | -0.04 | 0.19 | -0.02 | -0.16 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.27 | 0.06 | 0.10 | -0.10 | -0.08 | 0.66 | 0.36 | 0.29 | 0.30 | -0.32 | -0.36 | -0.25 | -0.24 | 0.21 | 0.67 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.98 | -0.04 | -17.67% | 17.33% | 137.5% |
| 2 | -4.44 | -0.49 | -11.27% | 9.78% | 77.6% |
| 5 | -3.16 | -0.56 | -8.12% | 6.43% | 51.1% |
| 10 | -2.43 | -0.52 | -6.14% | 4.57% | 36.3% |
| 20 | -1.73 | -0.35 | -4.37% | 3.24% | 25.8% |
| 40 | -1.12 | -0.12 | -2.92% | 2.36% | 18.7% |
| 60 | -0.82 | 0.01 | -2.22% | 2.00% | 15.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | 0.01 | -0.00 | -0.04 | 0.10 | 0.05 | -0.01 | 0.01 | 0.04 | 0.14 | -0.01 | -0.10 | 0.04 | -0.04 | 0.10 | 0.06 | -0.02 | 0.00 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | -1.05 | -2.33 | 0.68 | -14.19 | -1.05 | -2.33 |
| 2013 | 0.31 | 0.40 | -1.02 | 0.46 | -15.19 | 0.40 | -1.02 |
| 2014 | -0.13 | -0.21 | -1.67 | 0.02 | -11.93 | -0.21 | -1.67 |
| 2015 | -0.63 | 1.21 | 0.33 | -0.79 | -10.81 | 1.21 | 0.33 |
| 2016 | -0.98 | -1.17 | -2.39 | -2.03 | -11.13 | -1.17 | -2.39 |
| 2017 | -0.40 | 0.72 | -0.31 | -0.28 | -12.68 | 0.72 | -0.31 |
| 2018 | 0.32 | 1.11 | 0.20 | 1.44 | -10.29 | 1.11 | 0.20 |
| 2019 | 0.15 | -1.01 | -1.88 | 0.82 | -10.31 | -1.01 | -1.88 |
| 2020 | -0.14 | 0.05 | -0.38 | -0.08 | -3.65 | 0.05 | -0.38 |
| 2021 | -0.10 | -0.27 | -1.04 | 0.13 | -6.58 | -0.27 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -4990% of the gross P&L (15% of the absolute contributions); top 10 names: 994%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against 0.03%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 529%. Raw: long 7.91%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1564% | -0.46% | -0.36 | 0.34 |
| mid | 974% | 0.28% | 0.21 | 0.34 |
| high | 690% | 0.20% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.086% | 293.3% | 877 |
| RXDX@2014-03-14 |  | 0.070% | 241.1% | 46 |
| GME@2004-01-02 | GME | 0.062% | 212.6% | 2250 |
| MRTX@2013-07-15 | MRTX | 0.056% | 191.5% | 1021 |
| SHOP@2015-05-21 | SHOP | 0.053% | 182.9% | 1372 |
| ACAD@2004-05-27 | ACAD | -0.041% | -140.9% | 2210 |
| PACB@2010-10-27 | PACB | 0.039% | 135.2% | 776 |
| SGMO@2004-01-02 | SGMO | -0.037% | -125.5% | 1733 |
| BLNK@2018-02-14 | BLNK | 0.035% | 120.2% | 301 |
| PRNB@2018-09-14 |  | -0.034% | -116.3% | 133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00973 | 72.7% | 0.7071% | 242.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3523% | -121.0% |  |
| 2014-01-09 | SGMO@2004-01-02 | SGMO | -0.00775 | 38.3% | -0.2971% | -102.0% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00918 | 29.6% | 0.2719% | 93.4% |  |
| 2021-03-01 | MARA@2014-07-28 | MARA | -0.00802 | 27.7% | -0.2220% | -76.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00197 | 108.3% | 0.2131% | 73.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00151 | 134.8% | 0.2030% | 69.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00307 | 64.4% | -0.1979% | -68.0% |  |
| 2020-04-24 | CVM@2004-01-02 | CVM | 0.01087 | 17.8% | 0.1931% | 66.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00182 | 103.9% | -0.1886% | -64.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -646% of the gross P&L (13% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.25% against -0.09%).
- Against the market: long side -0.10% a year (Sharpe -0.06), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 111%. Raw: long 7.78%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 452% | -0.42% | -0.42 | 0.33 |
| mid | -290% | 0.27% | 0.25 | 0.34 |
| high | -62% | 0.06% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.047% | 50.6% | 1937 |
| ITCI@2014-01-31 | ITCI | 0.046% | -49.1% | 1560 |
| BAS@2005-12-09 | BAS | 0.033% | -35.0% | 1348 |
| UIS@2004-01-02 | UIS | 0.031% | -33.0% | 2517 |
| WOR@2004-01-02 | WOR | -0.030% | 32.5% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.030% | -32.0% | 2517 |
| TTMI@2004-01-02 | TTMI | -0.030% | 31.6% | 2517 |
| INSP@2004-01-02 | BCOR | -0.028% | 30.0% | 2517 |
| HTI@2004-11-01 | HALO | -0.028% | 29.8% | 2502 |
| AMHC@2004-01-02 | TVTY | -0.028% | 29.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00100 | 295.4% | -0.2960% | 31.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00123 | 151.2% | 0.1862% | -19.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00090 | 193.5% | 0.1742% | -18.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00123 | 130.0% | 0.1602% | -17.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00154 | 95.2% | 0.1466% | -15.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00161 | 82.0% | 0.1319% | -14.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00110 | 119.6% | -0.1312% | 14.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00132 | 89.7% | 0.1181% | -12.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00104 | 112.4% | 0.1175% | -12.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00141 | 80.4% | -0.1130% | 12.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.02 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **30,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
