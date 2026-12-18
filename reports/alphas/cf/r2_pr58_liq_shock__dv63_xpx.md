# r2_pr58_liq_shock__dv63_xpx

ln(mean dv over 63 sessions / over the 252 before) after removing the price trend.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.95 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.04 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 1.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | -0.42 |
| residual Sharpe after momentum and reversal | 0.95 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.17 |
| rank IC x 100 | 0.24 | 0.09 |
| IC t-stat | 1.61 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.55 |
| Sharpe, gross, best-net half-life | 0.97 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.97 | **0.95** | 0.06 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.15 | 0.17 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.05 | -0.19 | 0.08 | -0.10 | -0.04 | 0.08 | 0.00 | -0.16 | 0.37 | 0.01 | -0.01 | 0.08 | 0.07 | 0.03 | 0.29 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.15 | -0.72% | 0.70% | 5.5% |
| 2 | -0.40 | 0.11 | -0.60% | 0.52% | 4.2% |
| 5 | -0.36 | 0.12 | -0.54% | 0.47% | 3.7% |
| 10 | -0.30 | 0.15 | -0.46% | 0.43% | 3.4% |
| 20 | -0.11 | 0.31 | -0.17% | 0.40% | 3.2% |
| 40 | 0.27 | 0.65 | 0.44% | 0.38% | 3.0% |
| 60 | 0.61 | 0.97 | 1.04% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.22 | 0.20 | 0.21 | 0.23 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.21 | 0.21 | 0.19 | 0.17 | 0.17 | 0.17 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.47 | 1.65 | 1.30 | 1.50 | 0.94 | 1.65 | 1.30 |
| 2023 | 0.00 | 0.16 | -0.22 | -1.68 | -2.42 | 0.16 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.97

- Top 1% of name-days: -46% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.72% against 1.67%).
- Against the market: long side 0.28% a year (Sharpe 0.22), short side 1.46% (Sharpe 0.97; positive = its names lagged the market); long share 16%. Raw: long 1.13%, short 0.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.02 | 0.36 |
| mid | 72% | 1.19% | 0.90 | 0.34 |
| high | 26% | 0.44% | 0.34 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.153% | -9.2% | 333 |
| COIN@2021-04-14 | COIN | 0.144% | 8.7% | 438 |
| SMCI@2007-03-29 | SMCI | 0.136% | 8.1% | 376 |
| NAKD@2015-12-18 | CENN | 0.134% | 8.0% | 20 |
| UPST@2020-12-16 | UPST | -0.123% | -7.4% | 501 |
| CVAC@2020-08-14 | CVAC | 0.105% | 6.3% | 501 |
| PRVB@2018-07-24 |  | 0.100% | 6.0% | 81 |
| AEHR@2004-01-02 | AEHR | -0.099% | -5.9% | 501 |
| RXDX@2021-03-12 |  | 0.097% | 5.8% | 187 |
| EVA@2015-04-29 | EVA | -0.096% | -5.7% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00088 | 259.7% | 0.2285% | 6.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00134 | 165.7% | 0.2224% | 6.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00068 | 268.1% | 0.1828% | 5.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00128 | 124.8% | -0.1599% | -4.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00211 | 66.5% | -0.1402% | -4.2% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00258 | 49.4% | -0.1274% | -3.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00116 | 109.2% | -0.1271% | -3.8% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00219 | 50.3% | -0.1101% | -3.3% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00167 | -62.6% | 0.1048% | 3.2% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00146 | 66.3% | -0.0968% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -261% of the gross P&L (11% of the absolute contributions); top 10 names: 154%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.47% against 0.23%).
- Against the market: long side -0.22% a year (Sharpe -0.24), short side 0.54% (Sharpe 0.50; positive = its names lagged the market); long share -69%. Raw: long 0.61%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.04% | 0.02 | 0.35 |
| mid | 149% | 0.34% | 0.29 | 0.34 |
| high | -66% | -0.15% | -0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPST@2020-12-16 | UPST | -0.151% | -66.3% | 501 |
| SNTA@2007-02-06 | MDGL | 0.133% | 58.4% | 501 |
| NAKD@2015-12-18 | CENN | 0.110% | 48.2% | 20 |
| FRC@2010-12-09 |  | -0.100% | -44.1% | 333 |
| APPY@2007-08-28 | RIOT | 0.099% | 43.6% | 421 |
| AMC@2013-12-18 | AMC | 0.095% | 41.7% | 417 |
| INDO@2019-12-19 | INDO | 0.090% | 39.6% | 169 |
| BBIO@2019-06-27 | BBIO | -0.087% | -38.1% | 501 |
| YMAB@2018-09-21 | YMAB | 0.081% | 35.8% | 210 |
| FHC@2007-07-09 | VERU | 0.080% | 35.1% | 187 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00087 | 268.1% | 0.2324% | 51.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00100 | 165.7% | 0.1651% | 36.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00124 | 109.2% | -0.1358% | -30.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00083 | 124.8% | -0.1040% | -23.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00142 | 66.5% | -0.0942% | -20.8% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00182 | 49.4% | -0.0900% | -19.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00075 | 118.4% | 0.0883% | 19.5% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00125 | -60.9% | -0.0758% | -16.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00079 | 93.9% | -0.0746% | -16.5% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00097 | 71.8% | 0.0696% | 15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.10 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **2,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
