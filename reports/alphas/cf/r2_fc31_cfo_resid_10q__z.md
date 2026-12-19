# r2_fc31_cfo_resid_10q__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 3.02 |
| IC t-stat (Newey-West, 10 lags) | 4.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | -0.14 |
| residual Sharpe after momentum and reversal | 0.85 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.37 |
| rank IC x 100 | 0.47 | 0.33 |
| IC t-stat | 4.36 | 2.89 |
| P&L t-stat, gross, unsmoothed | 0.53 | -0.18 |
| Sharpe, gross, best-net half-life | 0.85 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.85** | 0.18 | 0.01 | 0.29 |
| unsmoothed (h0) | 0.40 | 0.35 | 0.14 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.12 | 0.18 | 0.04 | -0.02 | -0.13 | 0.51 | 0.03 | 0.01 | 0.16 | -0.07 | -0.04 | 0.03 | -0.01 | 0.23 | 0.33 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.40 | -2.67% | 3.78% | 30.0% |
| 2 | -1.12 | -0.26 | -3.26% | 2.26% | 18.0% |
| 5 | -0.80 | -0.06 | -1.76% | 1.38% | 10.9% |
| 10 | -0.23 | 0.39 | -0.41% | 0.86% | 6.8% |
| 20 | 0.08 | 0.58 | 0.14% | 0.60% | 4.8% |
| 40 | 0.14 | 0.55 | 0.25% | 0.48% | 3.8% |
| 60 | 0.44 | 0.85 | 0.73% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.32 | 0.31 | 0.31 | 0.26 | 0.28 | 0.31 | 0.28 | 0.20 | 0.27 | 0.20 | 0.25 | 0.24 | 0.26 | 0.23 | 0.14 | 0.16 | 0.21 | 0.23 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.36 | 0.43 | 0.04 | 0.33 | -0.86 | 0.43 | 0.04 |
| 2023 | 0.58 | 1.33 | 0.90 | 0.48 | -0.73 | 1.33 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: -23% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.41% against 1.42%).
- Against the market: long side 1.06% a year (Sharpe 0.88), short side 0.36% (Sharpe 0.34; positive = its names lagged the market); long share 75%. Raw: long 1.96%, short -0.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.63% | 0.68 | 0.35 |
| mid | 29% | 0.42% | 0.50 | 0.32 |
| high | 26% | 0.37% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.177% | -12.4% | 481 |
| RNA@2020-06-12 | RNA | 0.160% | 11.3% | 210 |
| AVYA@2018-01-17 | AVYA | 0.156% | 11.0% | 104 |
| SNTA@2007-02-06 | MDGL | -0.136% | -9.6% | 501 |
| ITEK@2015-02-18 | RCKT | -0.115% | -8.1% | 501 |
| CBAY@2014-06-20 | CBAY | 0.114% | 8.1% | 157 |
| RNG@2013-09-27 | RNG | -0.110% | -7.7% | 501 |
| ESTA@2018-07-19 | ESTA | 0.103% | 7.2% | 209 |
| CHRS@2014-11-06 | CHRS | 0.102% | 7.2% | 375 |
| VIR@2019-10-11 | VIR | 0.098% | 6.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00104 | 268.1% | -0.2779% | -9.8% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | 0.00495 | 39.7% | 0.1964% | 7.0% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00265 | -60.9% | 0.1613% | 5.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00143 | 109.2% | 0.1564% | 5.5% |  |
| 2023-06-12 | KDNY@2020-10-06 | KDNY | -0.00217 | 58.3% | -0.1265% | -4.5% |  |
| 2023-11-28 | CABA@2019-10-25 | CABA | 0.00467 | -26.8% | -0.1252% | -4.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00147 | -74.6% | 0.1095% | 3.9% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00245 | 44.6% | 0.1093% | 3.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00125 | 79.2% | -0.0992% | -3.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00115 | -83.1% | 0.0955% | 3.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -157% of the gross P&L (27% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.56% against 1.35%).
- Against the market: long side 0.91% a year (Sharpe 0.26), short side 0.41% (Sharpe 0.12; positive = its names lagged the market); long share 69%. Raw: long 3.15%, short -1.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.19% | 0.52 | 0.30 |
| mid | 20% | 0.27% | 0.12 | 0.29 |
| high | -8% | -0.10% | -0.05 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGH@2017-05-24 | SGH | -0.883% | -65.2% | 151 |
| GME@2004-01-02 | GME | -0.592% | -43.8% | 158 |
| MU@2004-01-02 | MU | -0.471% | -34.8% | 152 |
| ARCT@2017-11-16 | ARCT | 0.467% | 34.5% | 160 |
| PVH@2004-01-02 | PVH | -0.437% | -32.3% | 159 |
| DOCU@2018-04-27 | DOCU | 0.378% | 28.0% | 156 |
| LOVE@2018-06-27 | LOVE | 0.376% | 27.8% | 155 |
| GCO@2004-01-02 | GCO | 0.359% | 26.5% | 160 |
| DDS@2004-01-02 | DDS | -0.352% | -26.0% | 156 |
| CPAA@2016-09-15 | SMPL | 0.339% | 25.1% | 151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-01-31 | AEHR@2004-01-02 | AEHR | 0.08577 | 12.0% | 1.0326% | 38.4% |  |
| 2022-07-07 | ACCD@2020-07-02 | ACCD | 0.04592 | 22.1% | 1.0127% | 37.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00565 | 135.8% | -0.7669% | -28.5% |  |
| 2022-01-18 | WDFC@2004-01-02 | WDFC | -0.07146 | -9.1% | 0.6469% | 24.1% |  |
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.02619 | 24.6% | 0.6440% | 23.9% |  |
| 2023-10-12 | ACCD@2020-07-02 | ACCD | -0.04182 | -13.4% | 0.5619% | 20.9% |  |
| 2023-01-06 | AVGO@2009-08-06 | AVGO | 0.08687 | 6.0% | 0.5229% | 19.4% |  |
| 2023-03-31 | ARCT@2017-11-16 | ARCT | 0.03113 | 16.1% | 0.5022% | 18.7% |  |
| 2022-10-07 | BBBY@2004-01-02 | BBBY | -0.06303 | -7.7% | 0.4832% | 18.0% |  |
| 2023-01-06 | SGH@2017-05-24 | SGH | -0.06024 | 7.9% | -0.4742% | -17.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.27 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **5,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
