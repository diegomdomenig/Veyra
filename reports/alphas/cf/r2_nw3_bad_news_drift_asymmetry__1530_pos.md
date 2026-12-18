# r2_nw3_bad_news_drift_asymmetry__1530_pos

[1530] positive leg only (-z, z1530[t] >= 1), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.14 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.21 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 17% / 265% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0103 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 0.66% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.09 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.02 | -0.37 |
| residual Sharpe after momentum and reversal | 0.14 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | -0.10 |
| rank IC x 100 | -0.06 | -0.81 |
| IC t-stat | -0.15 | -2.42 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.59 |
| Sharpe, gross, best-net half-life | 0.11 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.16 | **0.14** | -0.03 | 0.13 | 0.10 |
| unsmoothed (h0) | 0.02 | -0.07 | 0.04 | 0.23 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.27 | 0.03 | 0.23 | -0.24 | -0.02 | -0.15 | -0.27 | 0.15 | -0.17 | -0.17 | -0.06 | 0.01 | 0.01 | 0.18 | 0.29 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.02 | -3.13% | 2.92% | 23.2% |
| 2 | -0.92 | -0.04 | -2.27% | 1.93% | 15.3% |
| 5 | -0.90 | -0.13 | -1.96% | 1.42% | 11.3% |
| 10 | -0.68 | -0.03 | -1.33% | 1.02% | 8.1% |
| 20 | -0.36 | 0.16 | -0.66% | 0.71% | 5.6% |
| 40 | -0.33 | 0.11 | -0.58% | 0.52% | 4.2% |
| 60 | -0.37 | 0.04 | -0.65% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.03 | 0.27 | 0.22 | 0.16 | 0.14 | 0.29 | 0.36 | 0.17 | -0.14 | 0.09 | 0.00 | -0.31 | -0.44 | -0.35 | -0.17 | -0.15 | -0.08 | -0.25 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.92 | -0.72 | -1.19 | -0.51 | -1.65 | -0.59 | -0.99 |
| 2023 | 0.80 | 1.38 | 0.76 | 0.62 | -0.65 | 1.08 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.16

- Top 1% of name-days: -3% of the gross P&L (17% of the absolute contributions); top 10 names: 265%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.37% against 0.30%).
- Against the market: long side -0.21% a year (Sharpe -0.21), short side 0.51% (Sharpe 0.30; positive = its names lagged the market); long share -68%. Raw: long 0.70%, short -0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.38% | 0.35 | 0.25 |
| mid | -63% | -0.19% | -0.18 | 0.31 |
| high | 34% | 0.10% | 0.08 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.270% | 90.8% | 501 |
| JWS@2020-07-06 | CANO | 0.228% | 76.6% | 103 |
| CUTR@2004-03-31 | CUTR | 0.228% | 76.5% | 461 |
| COIN@2021-04-14 | COIN | -0.226% | -76.1% | 438 |
| TPTX@2019-04-17 |  | -0.177% | -59.4% | 168 |
| KSS@2004-01-02 | KSS | 0.161% | 54.1% | 501 |
| DWAC@2021-09-30 | DWAC | -0.159% | -53.3% | 312 |
| TDSC@2004-01-02 | DDD | 0.158% | 53.1% | 458 |
| PLUG@2004-01-02 | PLUG | 0.155% | 52.0% | 482 |
| BBBY@2004-01-02 | BBBY | 0.152% | 51.0% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00247 | 118.4% | -0.2919% | -49.3% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00399 | 66.5% | -0.2654% | -44.8% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.00593 | -42.5% | 0.2522% | 42.6% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00459 | 50.3% | -0.2311% | -39.0% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00456 | 49.3% | -0.2248% | -38.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00158 | 124.8% | -0.1969% | -33.3% |  |
| 2022-08-09 | NVAX@2004-01-02 | NVAX | -0.00659 | -29.6% | 0.1953% | 33.0% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00266 | 65.7% | -0.1750% | -29.6% |  |
| 2022-07-14 | NVAX@2004-01-02 | NVAX | -0.00601 | -26.2% | 0.1576% | 26.6% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00191 | 82.0% | 0.1565% | 26.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1524% of the gross P&L (32% of the absolute contributions); top 10 names: 1915%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.07% against 0.05%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 75%. Raw: long 0.92%, short -0.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 210% | 0.10% | 0.06 | 0.25 |
| mid | -1152% | -0.54% | -0.33 | 0.30 |
| high | 1042% | 0.49% | 0.28 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | -0.340% | -719.1% | 438 |
| MRTX@2013-07-15 | MRTX | 0.311% | 657.5% | 501 |
| TRHC@2016-09-29 | TRHC | 0.283% | 598.2% | 83 |
| TALO@2018-05-10 | TALO | -0.267% | -564.9% | 501 |
| FCNCA@2004-01-02 | FCNCA | -0.253% | -535.7% | 501 |
| ARQT@2020-01-31 | ARQT | 0.252% | 533.7% | 251 |
| CHRS@2014-11-06 | CHRS | 0.243% | 514.7% | 375 |
| APPN@2017-05-25 | APPN | 0.230% | 487.0% | 501 |
| JWS@2020-07-06 | CANO | 0.224% | 473.5% | 103 |
| JBLU@2004-01-02 | JBLU | 0.222% | 470.0% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00953 | 50.3% | -0.4795% | -510.2% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00715 | 53.7% | -0.3844% | -409.0% |  |
| 2022-05-04 | TMDX@2019-05-02 | TMDX | -0.00928 | 40.3% | -0.3741% | -398.0% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00790 | -45.6% | 0.3603% | 383.3% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | -0.00853 | -40.5% | 0.3458% | 367.9% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00816 | 39.1% | -0.3193% | -339.7% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.00728 | -42.5% | 0.3097% | 329.6% |  |
| 2022-07-14 | NVAX@2004-01-02 | NVAX | -0.01167 | -26.2% | 0.3057% | 325.2% |  |
| 2023-12-06 | ARVN@2018-09-27 | ARVN | -0.00972 | 30.8% | -0.2992% | -318.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00632 | 44.9% | -0.2840% | -302.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.57 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **2,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
