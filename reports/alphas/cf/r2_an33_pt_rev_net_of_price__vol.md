# r2_an33_pt_rev_net_of_price__vol

As main with e divided by sigma[k] * sqrt(sessions since the broker's previous target).

Family AN, catalogue idea AN33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.34 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.58 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -134% / 15% / -108% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.31% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.26 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.17 | -0.01 |
| residual Sharpe after momentum and reversal | 0.34 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.43 |
| rank IC x 100 | 0.06 | 0.04 |
| IC t-stat | 0.45 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.01 |
| Sharpe, gross, best-net half-life | 0.28 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.32 | **0.34** | -0.05 | 0.07 | 0.05 |
| unsmoothed (h0) | 0.17 | 0.17 | -0.04 | 0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | 0.10 | 0.02 | -0.04 | 0.04 | -0.20 | -0.20 | 0.00 | -0.19 | -0.07 | -0.04 | -0.22 | -0.01 | 0.16 | 0.18 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.17 | -1.51% | 1.59% | 12.6% |
| 2 | -0.43 | 0.30 | -0.80% | 1.11% | 8.8% |
| 5 | -0.31 | 0.32 | -0.56% | 0.91% | 7.2% |
| 10 | -0.27 | 0.29 | -0.49% | 0.76% | 6.0% |
| 20 | -0.24 | 0.25 | -0.42% | 0.62% | 5.0% |
| 40 | -0.23 | 0.20 | -0.41% | 0.52% | 4.2% |
| 60 | -0.13 | 0.28 | -0.23% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.11 | 0.07 | 0.05 | 0.06 | 0.08 | 0.12 | 0.12 | 0.14 | 0.12 | 0.11 | 0.14 | 0.12 | 0.09 | 0.05 | 0.03 | 0.05 | 0.06 | -0.00 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.10 | 0.77 | 0.13 | 0.96 | -0.00 | -0.13 | -0.54 |
| 2023 | 0.02 | -0.12 | -0.75 | -0.65 | -1.64 | 0.75 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.32

- Top 1% of name-days: -134% of the gross P&L (15% of the absolute contributions); top 10 names: -108%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.02% against 0.59%).
- Against the market: long side 1.19% a year (Sharpe 0.71), short side -0.64% (Sharpe -0.47; positive = its names lagged the market); long share 215%. Raw: long 2.12%, short -1.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -88% | -0.52% | -0.56 | 0.24 |
| mid | 28% | 0.17% | 0.15 | 0.36 |
| high | 160% | 0.95% | 0.92 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.209% | -35.2% | 81 |
| IMGN@2004-01-02 | IMGN | -0.165% | -27.9% | 200 |
| KOD@2018-10-04 | KOD | 0.161% | 27.1% | 40 |
| FATE@2013-10-01 | FATE | -0.158% | -26.7% | 376 |
| APAT@2004-01-02 | CLFD | -0.154% | -25.9% | 301 |
| MARA@2014-07-28 | MARA | 0.138% | 23.3% | 481 |
| SMCI@2007-03-29 | SMCI | -0.133% | -22.4% | 322 |
| CROX@2006-02-08 | CROX | 0.131% | 22.0% | 501 |
| TWLO@2016-06-23 | TWLO | -0.127% | -21.4% | 501 |
| CUTR@2004-03-31 | CUTR | -0.126% | -21.3% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00176 | 259.7% | -0.4583% | -38.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00194 | 135.8% | -0.2632% | -22.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00292 | -80.4% | 0.2352% | 20.0% | yes |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00259 | 66.3% | 0.1717% | 14.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00100 | 165.7% | -0.1651% | -14.0% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00213 | -61.5% | -0.1308% | -11.1% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00171 | -63.8% | -0.1094% | -9.3% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | -0.00267 | -40.2% | 0.1075% | 9.1% |  |
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.00429 | 24.6% | 0.1056% | 9.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00111 | 92.9% | 0.1029% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -154% of the gross P&L (12% of the absolute contributions); top 10 names: -208%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.77% against 0.32%).
- Against the market: long side 1.61% a year (Sharpe 0.94), short side -1.31% (Sharpe -0.91; positive = its names lagged the market); long share 539%. Raw: long 2.53%, short -2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -88% | -0.28% | -0.30 | 0.24 |
| mid | 28% | 0.09% | 0.08 | 0.35 |
| high | 160% | 0.52% | 0.48 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.202% | -62.5% | 65 |
| FATE@2013-10-01 | FATE | -0.181% | -55.9% | 309 |
| KOD@2018-10-04 | KOD | 0.160% | 49.6% | 29 |
| EPAM@2012-02-08 | EPAM | -0.150% | -46.6% | 462 |
| APAT@2004-01-02 | CLFD | -0.147% | -45.5% | 249 |
| RETA@2016-05-26 |  | -0.139% | -43.2% | 306 |
| IMGN@2004-01-02 | IMGN | -0.138% | -42.8% | 200 |
| NSTG@2013-06-26 | NSTG | 0.135% | 42.0% | 225 |
| TWLO@2016-06-23 | TWLO | -0.132% | -40.9% | 467 |
| RSVA@2021-01-05 | ENVX | 0.123% | 38.3% | 359 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00179 | 259.7% | -0.4641% | -72.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00141 | 198.9% | -0.2814% | -43.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00324 | -80.4% | 0.2604% | 40.6% | yes |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00170 | 135.8% | -0.2304% | -35.9% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00281 | -60.9% | -0.1711% | -26.7% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00242 | 66.3% | 0.1608% | 25.1% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00227 | -61.5% | -0.1394% | -21.7% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00135 | 92.9% | 0.1259% | 19.6% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00163 | 68.5% | 0.1116% | 17.4% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00167 | -63.8% | -0.1066% | -16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.06 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **7,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
