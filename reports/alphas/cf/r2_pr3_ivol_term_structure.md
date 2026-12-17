# r2_pr3_ivol_term_structure

Minus ln(iv_21 / iv_252 before it): residual volatility against its own norm.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.14 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.28 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 12% / -163% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.77 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.07 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.57 | -0.98 |
| residual Sharpe after momentum and reversal | -0.14 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.18 |
| rank IC x 100 | 0.06 | -0.02 |
| IC t-stat | 0.35 | -0.09 |
| P&L t-stat, gross, unsmoothed | -0.77 | -1.38 |
| Sharpe, gross, best-net half-life | -0.17 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.36 |
| best-net half-life | 40 | 60 |
| style R² | 0.48 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.12 | **-0.14** | 0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.57 | -0.57 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.11 | 0.41 | 0.06 | 0.15 | 0.33 | 0.06 | -0.02 | 0.13 | -0.38 | -0.19 | -0.38 | -0.30 | -0.43 | 0.21 | 0.48 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | -0.57 | -3.56% | 2.32% | 18.4% |
| 2 | -1.52 | -0.57 | -2.64% | 1.40% | 11.1% |
| 5 | -1.17 | -0.40 | -2.06% | 1.11% | 8.8% |
| 10 | -0.83 | -0.19 | -1.51% | 0.91% | 7.2% |
| 20 | -0.60 | -0.12 | -1.21% | 0.72% | 5.7% |
| 40 | -0.54 | -0.17 | -1.19% | 0.56% | 4.5% |
| 60 | -0.61 | -0.29 | -1.43% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | 0.05 | 0.04 | -0.00 | 0.00 | 0.00 | -0.00 | 0.08 | 0.11 | 0.12 | 0.15 | 0.14 | 0.19 | 0.13 | 0.12 | 0.09 | 0.08 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.28 | -0.75 | -1.17 | -1.82 | -3.18 | -0.59 | -0.91 |
| 2023 | 0.41 | 0.79 | 0.20 | 1.01 | -0.68 | 0.46 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.12

- Top 1% of name-days: -100% of the gross P&L (12% of the absolute contributions); top 10 names: -163%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.56% against -0.24%).
- Against the market: long side 0.17% a year (Sharpe 0.13), short side -0.36% (Sharpe -0.29; positive = its names lagged the market); long share -84%. Raw: long 0.96%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 199% | -0.48% | -0.40 | 0.34 |
| mid | -317% | 0.76% | 0.75 | 0.33 |
| high | 218% | -0.52% | -0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.236% | -98.0% | 439 |
| GCP@2016-02-04 | AMV | -0.176% | 73.1% | 248 |
| BBIO@2019-06-27 | BBIO | 0.170% | -70.7% | 501 |
| RYTM@2017-10-05 | RYTM | 0.137% | -56.9% | 416 |
| OPHT@2013-09-25 |  | 0.126% | -52.5% | 375 |
| CVNA@2017-04-28 | CVNA | 0.122% | -50.8% | 481 |
| NVCR@2015-10-02 | NVCR | -0.121% | 50.2% | 501 |
| SIGA@2004-01-02 | SIGA | -0.104% | 43.1% | 274 |
| CUTR@2004-03-31 | CUTR | 0.101% | -42.0% | 461 |
| SNTA@2007-02-06 | MDGL | -0.099% | 41.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00187 | 135.8% | -0.2533% | 52.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00220 | 109.2% | 0.2396% | -50.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00277 | 82.8% | 0.2290% | -47.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00090 | 198.9% | 0.1788% | -37.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00060 | 268.1% | -0.1612% | 33.6% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00144 | 95.5% | 0.1372% | -28.6% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00251 | 54.0% | 0.1355% | -28.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00051 | 259.7% | 0.1329% | -27.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00108 | 118.4% | -0.1280% | 26.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00158 | -80.6% | 0.1271% | -26.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 87% of the gross P&L (10% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -0.81% against -0.98%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side -1.00% (Sharpe -0.90; positive = its names lagged the market); long share -3%. Raw: long 0.86%, short -1.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | -0.79% | -0.76 | 0.33 |
| mid | -69% | 0.68% | 0.76 | 0.33 |
| high | 88% | -0.87% | -0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.176% | 17.9% | 501 |
| CVNA@2017-04-28 | CVNA | 0.115% | -11.7% | 481 |
| MSTR@2004-01-02 | MSTR | -0.114% | 11.6% | 501 |
| BE@2018-07-25 | BE | -0.112% | 11.3% | 501 |
| NVCR@2015-10-02 | NVCR | -0.111% | 11.3% | 501 |
| ACAD@2004-05-27 | ACAD | 0.108% | -11.0% | 501 |
| AXSM@2015-11-19 | AXSM | 0.104% | -10.6% | 501 |
| BBBY@2004-01-02 | BBBY | -0.097% | 9.9% | 190 |
| VRX@2004-01-02 | BHC | 0.085% | -8.6% | 478 |
| BBIO@2019-06-27 | BBIO | 0.084% | -8.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00110 | 268.1% | -0.2953% | 15.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00083 | 198.9% | -0.1658% | 8.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00112 | 135.8% | -0.1514% | 7.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00123 | 109.2% | 0.1338% | -6.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00157 | 82.8% | 0.1297% | -6.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00097 | 124.8% | -0.1214% | 6.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00114 | 87.5% | -0.0994% | 5.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00111 | -80.4% | 0.0896% | -4.6% | yes |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00108 | 82.5% | -0.0890% | 4.5% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.00139 | -59.6% | 0.0830% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.32 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **64**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
