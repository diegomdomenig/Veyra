# r2_fq29_cash_backing_3y__resid_ni_x1y

Rank of the main score less its fit on the ranks of 12-quarter net income / assets and the one-year score: what three years add at equal profitability.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.59 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.75 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 11% / -21% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.99% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.54 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.46 |
| residual Sharpe after momentum and reversal | 0.59 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.62 |
| rank IC x 100 | 0.27 | 0.48 |
| IC t-stat | 1.52 | 2.07 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.60 |
| Sharpe, gross, best-net half-life | 0.63 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.32 |
| best-net half-life | 40 | 5 |
| style R² | 0.35 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.59** | 0.09 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.48 | 0.43 | 0.10 | -0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.26 | -0.31 | -0.12 | -0.09 | -0.14 | 0.23 | 0.04 | -0.12 | 0.24 | 0.19 | 0.18 | 0.44 | 0.37 | -0.09 | 0.35 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.48 | 0.19% | 0.41% | 3.3% |
| 2 | 0.20 | 0.54 | 0.37% | 0.36% | 2.8% |
| 5 | 0.27 | 0.60 | 0.49% | 0.34% | 2.7% |
| 10 | 0.27 | 0.59 | 0.48% | 0.33% | 2.6% |
| 20 | 0.28 | 0.59 | 0.50% | 0.32% | 2.5% |
| 40 | 0.32 | 0.63 | 0.58% | 0.31% | 2.5% |
| 60 | 0.31 | 0.62 | 0.56% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.25 | 0.26 | 0.27 | 0.27 | 0.28 | 0.29 | 0.27 | 0.28 | 0.27 | 0.26 | 0.29 | 0.28 | 0.25 | 0.25 | 0.23 | 0.21 | 0.22 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.52 | 1.56 | 1.28 | 1.76 | 1.43 | 1.56 | 1.28 |
| 2023 | 0.01 | -0.69 | -1.06 | -1.42 | -1.88 | -0.69 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: -90% of the gross P&L (11% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.29% against 1.14%).
- Against the market: long side 0.17% a year (Sharpe 0.13), short side 0.99% (Sharpe 0.59; positive = its names lagged the market); long share 15%. Raw: long 1.06%, short 0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.42% | 0.37 | 0.34 |
| mid | 93% | 1.06% | 0.98 | 0.33 |
| high | -30% | -0.34% | -0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.163% | -14.4% | 210 |
| TGTX@2013-05-30 | TGTX | 0.151% | 13.3% | 416 |
| SMCI@2007-03-29 | SMCI | -0.122% | -10.8% | 376 |
| MCAC@2020-08-31 | PLBY | 0.118% | 10.3% | 168 |
| EGRX@2014-02-12 | EGRX | -0.114% | -10.1% | 501 |
| UIS@2004-01-02 | UIS | 0.114% | 10.0% | 231 |
| VTYX@2021-10-21 | VTYX | -0.114% | -10.0% | 230 |
| RETA@2016-05-26 |  | -0.111% | -9.8% | 439 |
| CUTR@2004-03-31 | CUTR | 0.110% | 9.7% | 461 |
| NVAX@2004-01-02 | NVAX | -0.106% | -9.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00069 | 268.1% | 0.1854% | 8.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00129 | 135.8% | -0.1754% | -7.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00133 | 124.8% | -0.1660% | -7.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00057 | 259.7% | 0.1481% | 6.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00134 | 109.2% | -0.1458% | -6.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00154 | 82.8% | -0.1271% | -5.6% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00141 | -80.6% | -0.1139% | -5.0% | yes |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00161 | 67.7% | 0.1089% | 4.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00112 | 93.9% | 0.1047% | 4.6% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00137 | 69.4% | -0.0949% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -111% of the gross P&L (11% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.04% against 0.86%).
- Against the market: long side 0.08% a year (Sharpe 0.06), short side 0.80% (Sharpe 0.47; positive = its names lagged the market); long share 9%. Raw: long 0.98%, short -0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.22% | 0.19 | 0.33 |
| mid | 138% | 1.18% | 1.07 | 0.33 |
| high | -64% | -0.54% | -0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.160% | -18.7% | 210 |
| RETA@2016-05-26 |  | -0.137% | -16.0% | 439 |
| EGRX@2014-02-12 | EGRX | -0.132% | -15.4% | 501 |
| TGTX@2013-05-30 | TGTX | 0.132% | 15.4% | 416 |
| SMCI@2007-03-29 | SMCI | -0.128% | -15.0% | 376 |
| VTYX@2021-10-21 | VTYX | -0.114% | -13.3% | 230 |
| UIS@2004-01-02 | UIS | 0.109% | 12.7% | 231 |
| MCAC@2020-08-31 | PLBY | 0.108% | 12.6% | 168 |
| BBIO@2019-06-27 | BBIO | 0.105% | 12.3% | 501 |
| NVAX@2004-01-02 | NVAX | -0.099% | -11.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00068 | 268.1% | 0.1825% | 10.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00124 | 135.8% | -0.1690% | -9.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00081 | 198.9% | -0.1615% | -9.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00124 | 124.8% | -0.1542% | -9.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00053 | 259.7% | 0.1372% | 8.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00123 | 109.2% | -0.1346% | -7.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00135 | 93.9% | 0.1272% | 7.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00152 | 82.8% | -0.1259% | -7.4% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00143 | -80.6% | -0.1152% | -6.8% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00135 | 75.9% | 0.1023% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.34 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **2,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
