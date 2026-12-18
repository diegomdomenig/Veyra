# r2_fc10_cash_vs_accrual_growth

SUR(y), y = (2 x cfo_q - net_income_q) / assets[1] (cash earnings minus accruals): the seasonal change standardised by its previous 8 values; held 60 sessions from the 10-Q (FC10 a).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.55** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.57 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.72 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 10% / 6% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.50 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.00 |
| Sharpe, net, traded one session later | 1.03 |
| Sharpe, net of the cost model ($100M) | 0.50 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.55 | 1.07 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 1.06 | 0.66 |
| residual Sharpe after momentum and reversal | 1.57 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.72 | 1.20 |
| rank IC x 100 | 0.52 | 0.43 |
| IC t-stat | 3.58 | 2.84 |
| P&L t-stat, gross, unsmoothed | 1.51 | 0.93 |
| Sharpe, gross, best-net half-life | 1.55 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.00 | 0.58 |
| best-net half-life | 10 | 10 |
| style R² | 0.13 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.55 | **1.57** | 0.08 | -0.02 | 0.10 |
| unsmoothed (h0) | 1.06 | 1.06 | 0.08 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.08 | 0.10 | 0.00 | -0.01 | -0.08 | 0.29 | 0.07 | -0.04 | 0.13 | -0.06 | -0.01 | -0.01 | 0.06 | 0.08 | 0.13 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 1.06 | 0.08% | 1.04% | 8.3% |
| 2 | 0.58 | 1.33 | 0.79% | 0.76% | 6.1% |
| 5 | 0.80 | 1.47 | 1.07% | 0.64% | 5.1% |
| 10 | 1.00 | 1.55 | 1.33% | 0.48% | 3.8% |
| 20 | 0.99 | 1.47 | 1.40% | 0.43% | 3.4% |
| 40 | 0.91 | 1.33 | 1.38% | 0.40% | 3.1% |
| 60 | 0.96 | 1.35 | 1.53% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.46 | 0.43 | 0.42 | 0.42 | 0.45 | 0.46 | 0.44 | 0.43 | 0.43 | 0.41 | 0.41 | 0.33 | 0.36 | 0.36 | 0.31 | 0.30 | 0.29 | 0.31 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | 1.33 | 0.77 | 0.37 | -0.65 | 1.33 | 0.77 |
| 2023 | 0.69 | 1.77 | 1.23 | 1.76 | 0.78 | 1.77 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.55

- Top 1% of name-days: 26% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.72 (return a year 2.18% against 2.06%).
- Against the market: long side 1.63% a year (Sharpe 1.60), short side 0.42% (Sharpe 0.44; positive = its names lagged the market); long share 80%. Raw: long 2.54%, short -0.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.55% | 0.69 | 0.34 |
| mid | 28% | 0.57% | 0.77 | 0.32 |
| high | 46% | 0.94% | 1.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.139% | -6.7% | 501 |
| TWLO@2016-06-23 | TWLO | 0.106% | 5.2% | 501 |
| TGTX@2013-05-30 | TGTX | 0.093% | 4.5% | 416 |
| IMGN@2004-01-02 | IMGN | -0.090% | -4.4% | 206 |
| TRUP@2014-07-18 | TRUP | 0.089% | 4.3% | 501 |
| SFIX@2017-11-17 | SFIX | -0.083% | -4.1% | 188 |
| VIR@2019-10-11 | VIR | 0.082% | 4.0% | 501 |
| RNG@2013-09-27 | RNG | -0.078% | -3.8% | 501 |
| CCXI@2012-02-08 |  | 0.077% | 3.7% | 210 |
| CUTR@2004-03-31 | CUTR | 0.075% | 3.7% | 440 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00097 | 268.1% | -0.2589% | -6.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00116 | 135.8% | -0.1569% | -3.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00106 | 109.2% | 0.1158% | 2.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00103 | 97.0% | 0.0999% | 2.4% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00137 | 69.4% | -0.0949% | -2.3% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00154 | -60.9% | 0.0937% | 2.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00102 | 87.5% | -0.0891% | -2.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00124 | -70.5% | 0.0877% | 2.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00092 | 93.9% | -0.0867% | -2.1% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00097 | 87.8% | -0.0850% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.06

- Top 1% of name-days: -25% of the gross P&L (10% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.31% against 1.37%).
- Against the market: long side 1.46% a year (Sharpe 1.27), short side -0.09% (Sharpe -0.09; positive = its names lagged the market); long share 107%. Raw: long 2.36%, short -0.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.34% | 0.45 | 0.33 |
| mid | 20% | 0.27% | 0.35 | 0.32 |
| high | 56% | 0.77% | 1.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.144% | -10.5% | 461 |
| TGTX@2013-05-30 | TGTX | 0.126% | 9.2% | 373 |
| CVNA@2017-04-28 | CVNA | 0.125% | 9.1% | 431 |
| CUTR@2004-03-31 | CUTR | 0.113% | 8.3% | 392 |
| MXL@2010-03-24 | MXL | -0.098% | -7.1% | 476 |
| RETA@2016-05-26 |  | 0.097% | 7.1% | 403 |
| MARA@2014-07-28 | MARA | -0.091% | -6.7% | 421 |
| ALB@2004-01-02 | ALB | -0.089% | -6.5% | 464 |
| CCXI@2012-02-08 |  | 0.089% | 6.5% | 193 |
| TREE@2008-08-21 | TREE | 0.088% | 6.4% | 445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00085 | 268.1% | -0.2277% | -8.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00105 | 198.9% | 0.2084% | 7.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00111 | 135.8% | -0.1511% | -5.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00134 | 109.2% | 0.1463% | 5.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00118 | 97.0% | 0.1147% | 4.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00110 | 87.5% | -0.0959% | -3.5% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00136 | 69.4% | -0.0946% | -3.5% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00123 | -70.5% | 0.0868% | 3.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00069 | 118.4% | -0.0816% | -3.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00095 | -83.1% | 0.0794% | 2.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.48 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **3,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
