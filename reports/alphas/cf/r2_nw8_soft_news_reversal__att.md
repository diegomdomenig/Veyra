# r2_nw8_soft_news_reversal__att

Channel version of dx_attention_no_materiality over 3 sessions: after a positive industry-adjusted 3-session return, minus (rank of abnormal article count + 1) x (0.5 - rank of the highest channel materiality: 2 CORP, 1 analyst, 0 soft or none); 0 for other names.

Family NW, catalogue idea NW8; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.24 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.01 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 713% / 11% / -107% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0095 / -2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.93 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 9.8% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.44% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 1.15 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | 1.15 |
| residual Sharpe after momentum and reversal | -0.24 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 1.14 |
| rank IC x 100 | -0.17 | 0.48 |
| IC t-stat | -0.67 | 1.14 |
| P&L t-stat, gross, unsmoothed | -0.04 | 1.80 |
| Sharpe, gross, best-net half-life | 0.02 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.06 | **-0.24** | -0.04 | 0.74 | 0.85 |
| unsmoothed (h0) | -0.03 | -0.31 | 0.00 | 0.52 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.47 | 0.47 | 0.02 | 0.07 | -0.00 | 0.54 | -0.73 | -0.27 | -0.01 | -0.50 | 0.03 | -0.04 | -0.22 | -0.05 | 0.02 | 0.78 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.83 | -0.03 | -9.92% | 9.60% | 76.2% |
| 2 | -1.93 | 0.06 | -6.36% | 6.31% | 50.1% |
| 5 | -1.30 | -0.00 | -4.65% | 4.39% | 34.8% |
| 10 | -0.93 | -0.01 | -3.42% | 3.14% | 24.9% |
| 20 | -0.62 | 0.02 | -2.37% | 2.19% | 17.4% |
| 40 | -0.46 | -0.01 | -1.79% | 1.52% | 12.0% |
| 60 | -0.37 | 0.02 | -1.42% | 1.24% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.39 | -0.39 | -0.08 | -0.09 | -0.18 | -0.21 | -0.28 | -0.15 | -0.18 | -0.09 | -0.18 | -0.28 | 0.01 | 0.04 | 0.00 | -0.43 | -0.18 | 0.12 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.34 | -0.25 | -1.95 | -0.54 | -3.87 | -0.23 | -0.56 |
| 2023 | -0.01 | 0.51 | -1.99 | 0.71 | -3.91 | 0.36 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.06

- Top 1% of name-days: 713% of the gross P&L (11% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.04% against 0.20%).
- Against the market: long side 0.34% a year (Sharpe 0.19), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 114%. Raw: long 1.18%, short -0.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -336% | -0.67% | -0.47 | 0.38 |
| mid | 726% | 1.45% | 1.04 | 0.34 |
| high | -290% | -0.58% | -0.39 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.137% | -68.8% | 481 |
| PRVB@2018-07-24 |  | 0.104% | 52.1% | 81 |
| APPY@2007-08-28 | RIOT | -0.093% | -46.6% | 421 |
| SKYW@2004-01-02 | SKYW | -0.085% | -42.7% | 501 |
| PRO@2007-06-28 | PRO | 0.085% | 42.4% | 501 |
| TGTX@2013-05-30 | TGTX | -0.084% | -42.0% | 416 |
| CVNA@2017-04-28 | CVNA | -0.082% | -41.2% | 481 |
| RUBI@2014-04-02 | MGNI | 0.080% | 40.2% | 501 |
| HMST@2012-02-10 | HMST | -0.078% | -39.4% | 461 |
| ARGN@2004-01-02 | THRM | 0.078% | 39.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00081 | 259.7% | 0.2110% | 53.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00095 | 165.7% | 0.1573% | 39.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00067 | 198.9% | -0.1341% | -33.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00132 | 93.9% | -0.1241% | -31.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00123 | 79.2% | 0.0972% | 24.5% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00163 | 57.7% | -0.0943% | -23.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00106 | 87.5% | -0.0928% | -23.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00071 | 124.8% | 0.0889% | 22.4% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00114 | 69.4% | 0.0792% | 20.0% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00089 | 87.8% | 0.0780% | 19.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 860% of the gross P&L (9% of the absolute contributions); top 10 names: -128%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.20% against -0.07%).
- Against the market: long side -0.28% a year (Sharpe -0.20), short side 0.30% (Sharpe 0.20; positive = its names lagged the market); long share -2123%. Raw: long 0.58%, short -0.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 296% | -0.20% | -0.17 | 0.39 |
| mid | -656% | 0.45% | 0.38 | 0.34 |
| high | 460% | -0.32% | -0.29 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.135% | 197.6% | 501 |
| RETA@2016-05-26 |  | 0.096% | -140.1% | 439 |
| COMM@2013-10-25 | COMM | -0.090% | 130.9% | 353 |
| EBIX@2004-01-02 | EBIX | -0.085% | 123.5% | 482 |
| PRTA@2012-12-21 | PRTA | 0.083% | -121.8% | 501 |
| PRO@2007-06-28 | PRO | 0.074% | -108.0% | 501 |
| MARA@2014-07-28 | MARA | -0.073% | 107.1% | 481 |
| ARGN@2004-01-02 | THRM | 0.073% | -106.5% | 501 |
| PRVB@2018-07-24 |  | 0.073% | -106.2% | 81 |
| ACVA@2021-03-24 | ACVA | 0.072% | -104.6% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00108 | 268.1% | -0.2889% | 212.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00057 | 259.7% | 0.1478% | -108.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00128 | 93.9% | -0.1204% | 88.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00050 | 165.7% | 0.0830% | -61.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00041 | 198.9% | 0.0825% | -60.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00071 | 109.2% | -0.0771% | 56.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00088 | 79.2% | 0.0694% | -51.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00088 | 75.9% | 0.0664% | -48.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00112 | 56.0% | 0.0626% | -46.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00067 | 92.9% | 0.0621% | -45.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **4,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
