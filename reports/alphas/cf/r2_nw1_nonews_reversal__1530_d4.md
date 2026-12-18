# r2_nw1_nonews_reversal__1530_d4

[1530] minus (z1530[t] + sum of z over t-3 .. t-1), t-3 .. t-1 NONEWS and no article known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 207% / 14% / -18% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 9.3% |
| cost-model cost a year | 3.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.89% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.95 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.10 | 0.92 |
| residual Sharpe after momentum and reversal | 0.65 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.85 |
| rank IC x 100 | 0.11 | 0.50 |
| IC t-stat | 0.40 | 1.43 |
| P&L t-stat, gross, unsmoothed | 0.14 | 1.52 |
| Sharpe, gross, best-net half-life | 0.37 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.65** | -0.42 | 0.37 | 0.56 |
| unsmoothed (h0) | 0.10 | -0.10 | 0.14 | 0.73 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.46 | 0.08 | 0.05 | -0.01 | 0.41 | -0.57 | -0.37 | 0.11 | -0.49 | -0.04 | -0.09 | -0.20 | -0.11 | 0.09 | 0.60 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 0.10 | -10.80% | 10.96% | 87.0% |
| 2 | -1.27 | 0.15 | -4.99% | 5.34% | 42.4% |
| 5 | -0.92 | 0.03 | -3.54% | 3.39% | 26.9% |
| 10 | -0.58 | 0.12 | -2.20% | 2.39% | 19.0% |
| 20 | -0.27 | 0.27 | -0.99% | 1.74% | 13.8% |
| 40 | -0.07 | 0.35 | -0.27% | 1.33% | 10.5% |
| 60 | -0.01 | 0.37 | -0.02% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.19 | -0.21 | -0.14 | -0.03 | -0.02 | -0.12 | -0.17 | -0.23 | -0.11 | -0.20 | -0.12 | -0.09 | 0.06 | 0.04 | 0.04 | -0.27 | -0.21 | 0.09 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.05 | 0.34 | 0.01 | -0.24 | -2.57 | 0.34 | 0.01 |
| 2023 | 0.16 | 0.45 | -0.03 | 0.65 | -3.01 | 0.45 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: 207% of the gross P&L (14% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.14% against 1.40%).
- Against the market: long side 0.49% a year (Sharpe 0.25), short side 0.89% (Sharpe 0.42; positive = its names lagged the market); long share 35%. Raw: long 1.41%, short -0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.11% | -0.07 | 0.39 |
| mid | 114% | 1.59% | 0.95 | 0.37 |
| high | -6% | -0.08% | -0.07 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.414% | 29.7% | 182 |
| FRC@2010-12-09 |  | -0.261% | -18.7% | 333 |
| PRVB@2018-07-24 |  | 0.253% | 18.1% | 79 |
| PTAC@2020-01-13 | PRCH | -0.165% | -11.8% | 83 |
| LOB@2015-07-23 | LOB | -0.147% | -10.5% | 500 |
| SNTA@2007-02-06 | MDGL | 0.139% | 9.9% | 501 |
| NNOX@2020-08-21 | NNOX | -0.129% | -9.2% | 125 |
| VMEO@2021-05-25 | VMEO | -0.126% | -9.1% | 85 |
| SKYW@2004-01-02 | SKYW | -0.117% | -8.3% | 501 |
| PTGX@2016-08-11 | PTGX | -0.115% | -8.2% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00446 | 165.7% | 0.7394% | 26.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00167 | 259.7% | 0.4341% | 15.6% |  |
| 2023-05-08 | NSSC@2004-02-24 | NSSC | 0.00835 | 23.6% | 0.1974% | 7.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00072 | 268.1% | 0.1922% | 6.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00134 | 135.8% | 0.1815% | 6.5% |  |
| 2023-11-14 | IMMY@2013-02-08 | HROW | 0.00415 | -36.0% | -0.1495% | -5.4% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00238 | -61.8% | -0.1469% | -5.3% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | -0.00247 | 51.9% | -0.1282% | -4.6% |  |
| 2022-07-07 | CTIC@2004-01-02 | CTIC | -0.00686 | 18.3% | -0.1258% | -4.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00150 | -74.6% | -0.1120% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -52% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.42%).
- Against the market: long side 0.85% a year (Sharpe 0.37), short side -0.44% (Sharpe -0.18; positive = its names lagged the market); long share 205%. Raw: long 1.78%, short -1.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.10% | 0.06 | 0.42 |
| mid | 166% | 0.69% | 0.34 | 0.38 |
| high | -90% | -0.37% | -0.30 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 0.179% | 43.0% | 45 |
| SCSS@2004-01-02 | SNBR | -0.173% | -41.7% | 322 |
| RXDX@2021-03-12 |  | 0.165% | 39.6% | 117 |
| CRK@2004-01-02 | CRK | -0.131% | -31.5% | 278 |
| AEHR@2004-01-02 | AEHR | -0.124% | -29.7% | 269 |
| GH@2018-10-04 | GH | -0.122% | -29.3% | 201 |
| NVCR@2015-10-02 | NVCR | 0.119% | 28.6% | 272 |
| TPTX@2019-04-17 | TPTX | 0.111% | 26.7% | 88 |
| DMYI@2021-01-04 | IONQ | -0.106% | -25.5% | 184 |
| ITEK@2015-02-18 | RCKT | 0.106% | 25.4% | 299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00135 | 259.7% | 0.3506% | 42.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00204 | 165.7% | 0.3375% | 40.8% |  |
| 2022-02-25 | CARG@2017-10-12 | CARG | 0.00406 | 44.0% | 0.1785% | 21.6% |  |
| 2022-05-10 | ITCI@2014-01-31 | ITCI | 0.00581 | 23.8% | 0.1383% | 16.7% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00307 | -43.0% | 0.1320% | 15.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00150 | -80.6% | -0.1213% | -14.6% | yes |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00169 | 69.4% | 0.1174% | 14.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00099 | 118.4% | 0.1172% | 14.2% |  |
| 2022-02-23 | GSAH@2018-07-30 | VRT | 0.00308 | -36.7% | -0.1130% | -13.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00042 | 268.1% | -0.1129% | -13.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.17 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **1,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
