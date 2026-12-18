# r2_ps31_ats_signed_move__1530_perp_k1_bot

__1530_perp_k1 within the less liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.47 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 13% / -160% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.80 |
| Sharpe, net, traded one session later | -2.23 |
| Sharpe, net of the cost model ($100M) | -5.80 |
| annual return, net of 5 bps | -4.35% |
| daily turnover | 19.1% |
| cost-model cost a year | 9.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.89% / -0.78% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.32 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.27 | -0.34 |
| residual Sharpe after momentum and reversal | 0.33 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.43 |
| rank IC x 100 | -0.00 | -0.01 |
| IC t-stat | -0.02 | -0.11 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.46 |
| Sharpe, gross, best-net half-life | -0.87 | -0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.26 | -1.52 |
| best-net half-life | 40 | 60 |
| style R² | 0.29 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.34 | **0.33** | -0.04 | 0.11 | 0.07 |
| unsmoothed (h0) | -0.27 | -0.28 | -0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.29 | 0.20 | 0.03 | -0.07 | 0.37 | -0.25 | -0.20 | 0.16 | -0.24 | 0.06 | 0.00 | -0.24 | -0.08 | 0.17 | 0.29 | -2.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.96 | -0.27 | -17.48% | 16.70% | 132.5% |
| 2 | -4.80 | 0.34 | -9.53% | 9.95% | 79.0% |
| 5 | -3.41 | 0.14 | -6.69% | 6.71% | 53.3% |
| 10 | -2.72 | -0.12 | -5.31% | 4.82% | 38.3% |
| 20 | -2.33 | -0.41 | -4.45% | 3.41% | 27.1% |
| 40 | -2.26 | -0.87 | -4.35% | 2.41% | 19.1% |
| 60 | -2.27 | -1.13 | -4.46% | 1.99% | 15.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.03 | 0.05 | -0.09 | -0.09 | 0.16 | 0.01 | 0.00 | 0.03 | -0.07 | -0.09 | 0.15 | -0.15 | -0.16 | -0.06 | -0.04 | 0.02 | -0.10 | 0.14 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | -0.22 | -5.05 | -0.40 | -8.73 | -1.78 | -3.06 |
| 2023 | 0.02 | 0.98 | -4.54 | -0.14 | -9.22 | 0.22 | -1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.34

- Top 1% of name-days: -20% of the gross P&L (13% of the absolute contributions); top 10 names: -160%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.89% against 0.67%).
- Against the market: long side 0.30% a year (Sharpe 0.15), short side 0.37% (Sharpe 0.20; positive = its names lagged the market); long share 45%. Raw: long 1.23%, short -0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.04% | 0.02 | 0.66 |
| mid | 95% | 0.64% | 0.53 | 0.34 |
| high | -1% | -0.01% | -0.38 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVAC@2020-08-14 | CVAC | -0.251% | -37.6% | 501 |
| RXDX@2021-03-12 |  | 0.209% | 31.3% | 152 |
| SILK@2019-04-04 | SILK | -0.195% | -29.1% | 501 |
| HMST@2012-02-10 | HMST | -0.193% | -28.8% | 461 |
| VTYX@2021-10-21 | VTYX | -0.186% | -27.8% | 195 |
| SWTX@2019-09-13 | SWTX | -0.166% | -24.9% | 465 |
| ARCT@2017-11-16 | ARCT | -0.151% | -22.7% | 501 |
| FGEN@2014-11-14 | FGEN | 0.148% | 22.2% | 376 |
| KOD@2018-10-04 | KOD | -0.143% | -21.5% | 40 |
| ZNTL@2020-04-03 | ZNTL | -0.142% | -21.2% | 445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00252 | 165.7% | 0.4172% | 31.4% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00322 | -80.6% | -0.2599% | -19.6% | yes |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00297 | -70.5% | -0.2093% | -15.8% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00231 | -83.1% | 0.1920% | 14.5% | yes |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00070 | 259.7% | 0.1807% | 13.6% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00222 | -80.4% | -0.1786% | -13.4% | yes |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00063 | 268.1% | -0.1677% | -12.6% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00242 | -62.6% | -0.1516% | -11.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00159 | 93.9% | -0.1492% | -11.2% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00216 | 67.7% | 0.1464% | 11.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 92% of the gross P&L (10% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.19% against -0.53%).
- Against the market: long side 0.18% a year (Sharpe 0.09), short side -0.72% (Sharpe -0.37; positive = its names lagged the market); long share -35%. Raw: long 1.11%, short -1.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | -1.04% | -0.60 | 0.67 |
| mid | -96% | 0.51% | 0.45 | 0.33 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.207% | 39.0% | 501 |
| PRVB@2018-07-24 | PRVB | 0.187% | -35.2% | 31 |
| CVAC@2020-08-14 | CVAC | -0.185% | 34.8% | 501 |
| SWTX@2019-09-13 | SWTX | -0.165% | 31.0% | 465 |
| SILK@2019-04-04 | SILK | -0.161% | 30.3% | 501 |
| SNTA@2007-02-06 | MDGL | -0.158% | 29.7% | 244 |
| NBR@2004-01-02 | NBR | -0.155% | 29.2% | 501 |
| PRTA@2012-12-21 | PRTA | 0.152% | -28.7% | 464 |
| XMTR@2021-06-30 | XMTR | 0.148% | -27.8% | 341 |
| UPLD@2014-11-06 | UPLD | 0.147% | -27.6% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00212 | 198.9% | -0.4221% | 39.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00136 | 259.7% | 0.3541% | -33.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00120 | 268.1% | -0.3227% | 30.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00120 | 165.7% | 0.1990% | -18.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00219 | -80.4% | -0.1759% | 16.6% | yes |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00223 | -70.5% | -0.1569% | 14.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00162 | 93.9% | -0.1519% | 14.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00219 | 67.7% | 0.1483% | -14.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00180 | -80.6% | -0.1453% | 13.7% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00117 | 118.4% | -0.1382% | 13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.10 | nan |

## Trials

Trials in this window, every evaluation counted: **2,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
