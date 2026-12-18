# r2_nw8_soft_news_reversal__att_soft

As __att, only names whose 3 sessions hold a SOFTONLY day and no CORP or analyst item (others 0).

Family NW, catalogue idea NW8; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.28** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.25 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.31 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 16% / 72% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.87 |
| Sharpe, net, traded one session later | 0.87 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.55% / 3.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.00 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.29 | 0.53 |
| residual Sharpe after momentum and reversal | 1.25 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 0.99 |
| rank IC x 100 | -0.52 | -0.33 |
| IC t-stat | -1.05 | -0.94 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.81 |
| Sharpe, gross, best-net half-life | 1.28 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.28 | **1.25** | 0.04 | 0.08 | 0.03 |
| unsmoothed (h0) | -0.29 | -0.40 | 0.08 | 0.24 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.09 | -0.15 | 0.07 | -0.15 | -0.42 | 0.06 | -0.14 | 0.18 | 0.14 | -0.12 | -0.03 | 0.24 | 0.06 | 0.02 | 0.33 | 1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.80 | -0.29 | -12.32% | 11.11% | 88.2% |
| 2 | -1.95 | 0.15 | -4.70% | 4.81% | 38.1% |
| 5 | -0.77 | 0.61 | -1.62% | 2.65% | 21.0% |
| 10 | -0.06 | 0.90 | -0.13% | 1.65% | 13.1% |
| 20 | 0.42 | 1.09 | 0.82% | 1.07% | 8.5% |
| 40 | 0.72 | 1.20 | 1.50% | 0.75% | 5.9% |
| 60 | 0.87 | 1.28 | 1.89% | 0.64% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.83 | 0.10 | 0.14 | 0.13 | 0.34 | -0.01 | 0.41 | -0.27 | -0.14 | 0.17 | 0.11 | -0.10 | -0.31 | -0.43 | 0.15 | 0.80 | 0.47 | 0.13 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.46 | 1.95 | 1.57 | -1.04 | -4.39 | 1.95 | 1.57 |
| 2023 | 0.44 | 0.48 | 0.04 | 0.51 | -3.16 | 0.48 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.28

- Top 1% of name-days: 43% of the gross P&L (16% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.75% against 2.78%).
- Against the market: long side -0.55% a year (Sharpe -0.38), short side 3.34% (Sharpe 1.52; positive = its names lagged the market); long share -20%. Raw: long 0.36%, short 2.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.79% | 0.76 | 0.24 |
| mid | 87% | 2.42% | 1.27 | 0.31 |
| high | -16% | -0.44% | -0.23 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CFVI@2021-04-14 | RUM | 0.422% | 15.2% | 251 |
| LCID@2021-07-26 | LCID | 0.262% | 9.4% | 316 |
| BLNK@2018-02-14 | BLNK | 0.258% | 9.3% | 419 |
| AMC@2013-12-18 | AMC | 0.255% | 9.2% | 417 |
| PSAC@2020-09-02 | FFIE | 0.254% | 9.2% | 20 |
| VACQ@2020-11-24 | RKLB | 0.191% | 6.9% | 209 |
| ARQT@2020-01-31 | ARQT | 0.191% | 6.9% | 251 |
| SPAQ@2018-10-02 | FSR | 0.174% | 6.3% | 461 |
| COIN@2021-04-14 | COIN | -0.168% | -6.1% | 438 |
| BYND@2019-05-02 | BYND | 0.165% | 5.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-02 | CFVI@2021-04-14 | RUM | -0.02315 | -11.4% | 0.2628% | 4.8% |  |
| 2022-10-04 | FREY@2021-07-08 | FREY | -0.02350 | 10.1% | -0.2364% | -4.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00081 | 259.7% | -0.2093% | -3.8% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00427 | -44.3% | 0.1892% | 3.4% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00223 | 82.0% | 0.1829% | 3.3% |  |
| 2022-11-11 | CFVI@2021-04-14 | RUM | -0.02051 | 8.9% | -0.1816% | -3.3% |  |
| 2022-11-14 | CFVI@2021-04-14 | RUM | -0.01833 | -9.7% | 0.1775% | 3.2% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | -0.00422 | -42.0% | 0.1771% | 3.2% |  |
| 2023-07-06 | APLD@2022-04-13 | APLD | -0.01188 | -14.2% | 0.1682% | 3.0% |  |
| 2023-08-09 | NVEI@2021-10-06 | NVEI | -0.00418 | -39.4% | 0.1648% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: -308% of the gross P&L (37% of the absolute contributions); top 10 names: 110%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.86% against -0.96%).
- Against the market: long side -2.17% a year (Sharpe -0.97), short side 1.29% (Sharpe 0.32; positive = its names lagged the market); long share 247%. Raw: long -1.27%, short 0.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 176% | -1.68% | -0.95 | 0.21 |
| mid | 5% | -0.05% | -0.02 | 0.27 |
| high | -81% | 0.77% | 0.30 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.499% | 52.2% | 190 |
| UPST@2020-12-16 | UPST | -0.431% | 45.0% | 501 |
| COIN@2021-04-14 | COIN | -0.424% | 44.3% | 438 |
| AMCXV@2011-06-16 | AMCX | -0.375% | 39.1% | 501 |
| MRTX@2013-07-15 | MRTX | 0.352% | -36.8% | 501 |
| AMC@2013-12-18 | AMC | -0.343% | 35.9% | 417 |
| PTON@2019-09-26 | PTON | 0.336% | -35.1% | 480 |
| BIGC@2020-08-05 | BIGC | 0.328% | -34.3% | 501 |
| BLNK@2018-02-14 | BLNK | 0.322% | -33.7% | 419 |
| VSAT@2004-01-02 | VSAT | -0.321% | 33.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00950 | 66.5% | -0.6318% | 33.2% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.01321 | -42.7% | 0.5644% | -29.7% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | -0.01324 | 40.1% | -0.5306% | 27.9% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | -0.01207 | 39.8% | -0.4805% | 25.3% |  |
| 2023-02-17 | AMCXV@2011-06-16 | AMCX | -0.01481 | 32.3% | -0.4791% | 25.2% |  |
| 2022-08-10 | UPST@2020-12-16 | UPST | -0.02392 | 17.8% | -0.4245% | 22.3% |  |
| 2023-06-08 | EXPI@2018-05-21 | EXPI | -0.01822 | 20.7% | -0.3766% | 19.8% |  |
| 2023-03-01 | CLNE@2007-05-25 | CLNE | -0.02761 | -13.3% | 0.3673% | -19.3% |  |
| 2023-01-04 | SI@2019-11-07 | SI | -0.01314 | 27.1% | -0.3560% | 18.7% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.01096 | -30.7% | 0.3361% | -17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.92 | -0.97 | -0.93 |

## Trials

Trials in this window, every evaluation counted: **4,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
