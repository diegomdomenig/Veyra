# r2_sh1_svr_level_structural__w21_small

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; traded in the less liquid half only.

Family SH, catalogue idea SH1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.84** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.86 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 2.01 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.55 |
| Sharpe, net, traded one session later | 1.56 |
| Sharpe, net of the cost model ($100M) | 1.09 |
| annual return, net of 5 bps | 3.44% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / 1.95% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.84 | 1.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.70 | 0.26 |
| residual Sharpe after momentum and reversal | 1.86 | 1.39 |
| Sharpe, gross, returns clipped at ±30% | 2.01 | 1.58 |
| rank IC x 100 | 0.15 | 0.00 |
| IC t-stat | 1.16 | 0.02 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.37 |
| Sharpe, gross, best-net half-life | 1.84 | 1.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.55 | 1.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.84 | **1.86** | 0.15 | 0.04 | 0.12 |
| unsmoothed (h0) | 0.70 | 0.67 | 0.10 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.13 | 0.03 | 0.16 | -0.08 | -0.17 | 0.28 | -0.09 | -0.07 | 0.22 | -0.23 | 0.02 | 0.11 | 0.05 | 0.04 | 0.23 | 1.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.70 | -0.38% | 1.53% | 12.1% |
| 2 | 0.32 | 0.94 | 0.63% | 0.97% | 7.7% |
| 5 | 0.71 | 1.22 | 1.41% | 0.78% | 6.2% |
| 10 | 1.03 | 1.46 | 2.10% | 0.64% | 5.0% |
| 20 | 1.29 | 1.65 | 2.74% | 0.51% | 4.1% |
| 40 | 1.46 | 1.77 | 3.20% | 0.43% | 3.4% |
| 60 | 1.55 | 1.84 | 3.44% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.21 | 0.21 | 0.20 | 0.23 | 0.24 | 0.26 | 0.27 | 0.31 | 0.29 | 0.26 | 0.25 | 0.27 | 0.30 | 0.29 | 0.26 | 0.26 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.14 | 1.44 | 1.14 | 0.77 | -0.10 | 1.44 | 1.14 |
| 2023 | 0.16 | 2.25 | 1.97 | 0.63 | -0.28 | 2.25 | 1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.84

- Top 1% of name-days: 6% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 2.01 (return a year 4.27% against 4.09%).
- Against the market: long side 2.16% a year (Sharpe 1.36), short side 1.95% (Sharpe 1.04; positive = its names lagged the market); long share 53%. Raw: long 3.06%, short 1.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 2.66% | 1.64 | 0.63 |
| mid | 34% | 1.40% | 1.08 | 0.36 |
| high | 1% | 0.03% | 0.18 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.213% | -5.2% | 501 |
| PSAC@2020-09-02 | FFIE | 0.210% | 5.1% | 19 |
| ARQT@2020-01-31 | ARQT | 0.179% | 4.4% | 250 |
| SMTC@2004-01-02 | SMTC | -0.140% | -3.4% | 501 |
| KOD@2018-10-04 | KOD | 0.133% | 3.3% | 40 |
| STNG@2010-03-31 | STNG | 0.133% | 3.2% | 501 |
| PTAC@2020-01-13 | PRCH | 0.122% | 3.0% | 83 |
| CUTR@2004-03-31 | CUTR | 0.112% | 2.7% | 461 |
| WFRD@2021-06-02 | WFRD | 0.110% | 2.7% | 396 |
| BLI@2004-01-02 | BIG | 0.110% | 2.7% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00156 | 268.1% | -0.4194% | -5.2% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00240 | 66.3% | 0.1591% | 2.0% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00359 | -44.3% | 0.1591% | 2.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00158 | 97.0% | 0.1536% | 1.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00188 | -80.4% | 0.1510% | 1.9% | yes |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00217 | 67.7% | 0.1471% | 1.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00205 | -70.5% | -0.1442% | -1.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00087 | 165.7% | -0.1437% | -1.8% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00258 | -54.8% | -0.1415% | -1.7% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | -0.00260 | 52.6% | -0.1369% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -70% of the gross P&L (10% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.84% against 1.40%).
- Against the market: long side 1.11% a year (Sharpe 0.69), short side 0.27% (Sharpe 0.13; positive = its names lagged the market); long share 81%. Raw: long 2.05%, short -0.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.21% | 0.79 | 0.66 |
| mid | 13% | 0.19% | 0.15 | 0.34 |
| high | -0% | -0.00% | -0.06 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.168% | 12.0% | 469 |
| PSAC@2020-09-02 | FFIE | 0.163% | 11.6% | 19 |
| EBIX@2004-01-02 | EBIX | 0.158% | 11.3% | 482 |
| YMAB@2018-09-21 | YMAB | -0.157% | -11.2% | 210 |
| CUTR@2004-03-31 | CUTR | 0.156% | 11.1% | 461 |
| ARQT@2020-01-31 | ARQT | 0.153% | 10.9% | 250 |
| SNTA@2007-02-06 | MDGL | -0.145% | -10.3% | 249 |
| OMI@2004-01-02 | OMI | 0.130% | 9.3% | 501 |
| SPAR@2004-01-02 | SHYF | -0.125% | -9.0% | 501 |
| VTYX@2021-10-21 | VTYX | -0.122% | -8.7% | 229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00094 | 259.7% | -0.2448% | -8.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00085 | 268.1% | -0.2278% | -8.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00178 | 118.4% | -0.2107% | -7.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00090 | 198.9% | -0.1800% | -6.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00189 | 87.5% | 0.1657% | 6.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00183 | -80.6% | -0.1475% | -5.3% | yes |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00178 | 79.2% | -0.1413% | -5.1% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.00307 | -44.7% | -0.1371% | -4.9% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00206 | 66.3% | 0.1363% | 4.9% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00189 | -70.5% | 0.1334% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.25 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **1,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
