# r2_ps6_rev_ex_jump__1530

PS6 main on the 15:30 panel: day t (close t-1 -> 15:30, 09:30-15:30 volume against its own norm) and t-1 .. t-4.

Family PS, catalogue idea PS6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.73 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.50 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 12% / -19% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 1.91% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 1.09 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 1.09 |
| residual Sharpe after momentum and reversal | 0.73 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 1.05 |
| rank IC x 100 | 0.17 | 0.66 |
| IC t-stat | 0.49 | 1.42 |
| P&L t-stat, gross, unsmoothed | 0.68 | 1.92 |
| Sharpe, gross, best-net half-life | 0.47 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.19 |
| best-net half-life | 60 | 2 |
| style R² | 0.71 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.49 | **0.73** | -0.31 | 0.55 | 0.52 |
| unsmoothed (h0) | 0.46 | 0.60 | 0.07 | 0.68 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 0.50 | 0.11 | 0.07 | -0.00 | 0.44 | -0.67 | -0.31 | 0.11 | -0.53 | -0.02 | -0.13 | -0.26 | -0.15 | 0.08 | 0.71 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 0.46 | -6.28% | 7.58% | 60.2% |
| 2 | -0.85 | 0.38 | -3.07% | 4.21% | 33.4% |
| 5 | -0.53 | 0.33 | -2.01% | 3.00% | 23.8% |
| 10 | -0.22 | 0.43 | -0.87% | 2.26% | 18.0% |
| 20 | 0.01 | 0.49 | 0.02% | 1.70% | 13.5% |
| 40 | 0.07 | 0.43 | 0.30% | 1.30% | 10.3% |
| 60 | 0.15 | 0.47 | 0.64% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | -0.14 | -0.14 | -0.22 | -0.18 | -0.07 | -0.10 | -0.24 | -0.30 | -0.22 | -0.10 | -0.13 | 0.13 | 0.08 | -0.08 | -0.25 | -0.12 | -0.03 | 0.06 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.20 | -0.21 | 0.46 | -1.47 | 0.02 | -0.24 |
| 2023 | 0.21 | 0.99 | 0.35 | 0.49 | -2.68 | 1.23 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.49

- Top 1% of name-days: 141% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.99% against 1.97%).
- Against the market: long side 0.93% a year (Sharpe 0.40), short side 1.01% (Sharpe 0.53; positive = its names lagged the market); long share 48%. Raw: long 1.79%, short 0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.05% | -0.03 | 0.34 |
| mid | 67% | 1.32% | 0.89 | 0.34 |
| high | 36% | 0.70% | 0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.353% | -17.9% | 210 |
| RXDX@2021-03-12 |  | 0.195% | 9.9% | 187 |
| PRVB@2018-07-24 |  | 0.169% | 8.6% | 81 |
| COIN@2021-04-14 | COIN | -0.148% | -7.5% | 438 |
| PSAC@2020-09-02 | FFIE | -0.128% | -6.5% | 20 |
| EVA@2015-04-29 | EVA | -0.123% | -6.2% | 378 |
| AEHR@2004-01-02 | AEHR | 0.116% | 5.9% | 501 |
| RETA@2016-05-26 |  | -0.112% | -5.7% | 439 |
| HCCHW@2018-07-18 | RDBX | 0.110% | 5.6% | 41 |
| HYFM@2020-12-10 | HYFM | -0.100% | -5.1% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00467 | 135.8% | -0.6339% | -16.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00206 | 165.7% | 0.3414% | 8.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00126 | 259.7% | 0.3276% | 8.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00087 | 198.9% | -0.1735% | -4.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00219 | -67.2% | -0.1470% | -3.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00050 | 268.1% | 0.1336% | 3.4% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | 0.00388 | 32.0% | 0.1240% | 3.2% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00229 | 53.7% | 0.1233% | 3.1% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00150 | 82.0% | 0.1232% | 3.1% |  |
| 2022-07-08 | SRG@2015-07-06 | SRG | 0.00152 | 80.3% | 0.1217% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.19% against 1.55%).
- Against the market: long side 1.51% a year (Sharpe 0.80), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 2.36%, short -0.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.27% | 0.20 | 0.34 |
| mid | 48% | 0.75% | 0.54 | 0.34 |
| high | 34% | 0.53% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.140% | -9.0% | 481 |
| RETA@2016-05-26 |  | -0.113% | -7.3% | 435 |
| DMYI@2021-01-04 | IONQ | -0.110% | -7.1% | 418 |
| AMC@2013-12-18 | AMC | -0.110% | -7.1% | 417 |
| MARA@2014-07-28 | MARA | -0.109% | -7.0% | 481 |
| AVXL@2015-10-28 | AVXL | -0.103% | -6.7% | 501 |
| SNTA@2007-02-06 | MDGL | 0.103% | 6.6% | 501 |
| RUBI@2014-04-02 | MGNI | 0.099% | 6.4% | 501 |
| IMGN@2004-01-02 | IMGN | -0.098% | -6.3% | 210 |
| FRC@2010-12-09 |  | 0.096% | 6.2% | 333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00099 | 198.9% | -0.1970% | -6.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00062 | 268.1% | 0.1656% | 5.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00122 | 135.8% | -0.1653% | -5.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00098 | 165.7% | 0.1627% | 5.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00062 | 259.7% | 0.1614% | 5.2% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00132 | 95.5% | 0.1258% | 4.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00120 | 82.5% | 0.0990% | 3.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00109 | 87.5% | -0.0952% | -3.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00093 | 93.9% | -0.0878% | -2.8% |  |
| 2022-07-08 | SRG@2015-07-06 | SRG | -0.00108 | 80.3% | -0.0868% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | 0.33 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
