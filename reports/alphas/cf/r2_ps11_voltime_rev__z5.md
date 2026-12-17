# r2_ps11_voltime_rev__z5

Benchmark: -Z_5, the 5-session residual move to t-1 over sigma(t-1)*sqrt 5.

Family PS, catalogue idea PS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.14 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 201% / 14% / -20% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 1.96% |
| beta to the equal-weighted market | 0.12 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 1.10 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 1.10 |
| residual Sharpe after momentum and reversal | 1.14 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 1.06 |
| rank IC x 100 | -0.34 | 0.22 |
| IC t-stat | -0.96 | 0.44 |
| P&L t-stat, gross, unsmoothed | 0.31 | 1.73 |
| Sharpe, gross, best-net half-life | 0.44 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **1.14** | -0.84 | 0.41 | 0.74 |
| unsmoothed (h0) | 0.22 | 0.71 | 0.00 | 0.91 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.52 | 0.49 | 0.04 | 0.01 | -0.00 | 0.44 | -0.75 | -0.28 | 0.09 | -0.52 | 0.07 | -0.02 | -0.19 | -0.07 | 0.03 | 0.78 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | 0.22 | -6.87% | 7.45% | 59.1% |
| 2 | -0.98 | 0.10 | -4.00% | 4.14% | 32.9% |
| 5 | -0.69 | 0.05 | -3.00% | 2.96% | 23.5% |
| 10 | -0.41 | 0.13 | -1.89% | 2.24% | 17.7% |
| 20 | -0.13 | 0.26 | -0.63% | 1.69% | 13.4% |
| 40 | 0.05 | 0.33 | 0.25% | 1.31% | 10.4% |
| 60 | 0.19 | 0.44 | 1.04% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.23 | -0.44 | -0.31 | -0.24 | -0.23 | -0.40 | -0.41 | -0.31 | -0.18 | -0.19 | 0.09 | 0.07 | -0.13 | -0.32 | -0.24 | -0.12 | -0.03 | 0.15 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.61 | 0.20 | -0.02 | -0.12 | -1.89 | 0.20 | -0.02 |
| 2023 | -0.07 | 0.79 | 0.49 | 0.72 | -1.79 | 0.79 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 201% of the gross P&L (14% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.36% against 2.43%).
- Against the market: long side 0.45% a year (Sharpe 0.14), short side 1.96% (Sharpe 0.73; positive = its names lagged the market); long share 19%. Raw: long 1.28%, short 1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.04% | 0.02 | 0.34 |
| mid | 63% | 1.52% | 0.74 | 0.34 |
| high | 36% | 0.87% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.254% | 10.4% | 187 |
| PSAC@2020-09-02 | FFIE | -0.253% | -10.4% | 20 |
| PRVB@2018-07-24 |  | 0.248% | 10.2% | 81 |
| CVNA@2017-04-28 | CVNA | -0.171% | -7.0% | 481 |
| HCCHW@2018-07-18 | RDBX | 0.161% | 6.6% | 41 |
| FRC@2010-12-09 |  | -0.157% | -6.4% | 333 |
| HYFM@2020-12-10 | HYFM | -0.147% | -6.0% | 125 |
| RETA@2016-05-26 |  | -0.145% | -6.0% | 439 |
| SMCI@2007-03-29 | SMCI | -0.134% | -5.5% | 376 |
| EVA@2015-04-29 | EVA | -0.133% | -5.5% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00180 | 259.7% | 0.4687% | 9.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00240 | 165.7% | 0.3970% | 8.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00112 | 198.9% | -0.2237% | -4.6% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | 0.00693 | 32.0% | 0.2216% | 4.6% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | 0.00830 | -23.7% | -0.1968% | -4.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00279 | -67.2% | -0.1873% | -3.9% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00525 | -35.0% | 0.1839% | 3.8% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | 0.00875 | -18.5% | -0.1621% | -3.4% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00180 | 82.0% | 0.1472% | 3.0% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00244 | -56.7% | -0.1386% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 213% of the gross P&L (10% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.55% against 0.83%).
- Against the market: long side 0.97% a year (Sharpe 0.47), short side -0.15% (Sharpe -0.08; positive = its names lagged the market); long share 118%. Raw: long 1.83%, short -1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | -0.47% | -0.34 | 0.34 |
| mid | 95% | 0.79% | 0.52 | 0.34 |
| high | 61% | 0.51% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.136% | 16.4% | 437 |
| MARA@2014-07-28 | MARA | -0.125% | -15.1% | 481 |
| IMGN@2004-01-02 | IMGN | -0.117% | -14.1% | 210 |
| BBIO@2019-06-27 | BBIO | 0.115% | 13.9% | 501 |
| RSVA@2021-01-05 | ENVX | 0.096% | 11.5% | 500 |
| SI@2019-11-07 | SI | -0.089% | -10.7% | 314 |
| FRC@2010-12-09 |  | -0.089% | -10.7% | 333 |
| RUBI@2014-04-02 | MGNI | 0.087% | 10.5% | 501 |
| PTIE@2004-01-02 | SAVA | -0.087% | -10.5% | 500 |
| IPOE@2020-11-30 | SOFI | 0.082% | 9.8% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00131 | 135.8% | -0.1779% | -10.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00086 | 198.9% | 0.1703% | 10.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00095 | 165.7% | 0.1570% | 9.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00055 | 259.7% | 0.1423% | 8.6% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00140 | 95.5% | 0.1337% | 8.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00085 | 118.4% | 0.1002% | 6.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00101 | 93.9% | -0.0950% | -5.8% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00110 | 82.0% | 0.0906% | 5.5% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | -0.00200 | -40.5% | 0.0809% | 4.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00096 | 82.5% | -0.0795% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.75 | -0.27 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
