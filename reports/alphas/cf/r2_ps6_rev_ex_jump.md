# r2_ps6_rev_ex_jump

Minus the sum of z over ordinary days of the last 5 (over sqrt 5) plus 0.5 x the sum of z over jump days (|z| > 3 on dollar volume > 2x norm): catalogue main.

Family PS, catalogue idea PS6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 11% / -39% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.91 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 1.99% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 1.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 1.28 |
| residual Sharpe after momentum and reversal | 1.15 | 1.44 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 1.23 |
| rank IC x 100 | -0.17 | 0.35 |
| IC t-stat | -0.50 | 0.73 |
| P&L t-stat, gross, unsmoothed | 0.69 | 2.02 |
| Sharpe, gross, best-net half-life | 0.49 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.07 |
| best-net half-life | 60 | 40 |
| style R² | 0.70 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **1.15** | 0.02 | 0.74 | 0.89 |
| unsmoothed (h0) | 0.51 | 1.15 | 0.02 | 0.74 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.49 | 0.08 | 0.07 | -0.00 | 0.44 | -0.69 | -0.27 | 0.09 | -0.52 | -0.00 | -0.12 | -0.24 | -0.14 | 0.06 | 0.70 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.51 | -6.08% | 7.44% | 59.1% |
| 2 | -0.98 | 0.29 | -3.39% | 4.15% | 32.9% |
| 5 | -0.61 | 0.27 | -2.23% | 2.97% | 23.6% |
| 10 | -0.27 | 0.39 | -1.02% | 2.24% | 17.8% |
| 20 | -0.01 | 0.48 | -0.03% | 1.69% | 13.4% |
| 40 | 0.08 | 0.45 | 0.35% | 1.30% | 10.3% |
| 60 | 0.16 | 0.49 | 0.70% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.14 | -0.26 | -0.15 | -0.06 | -0.11 | -0.31 | -0.33 | -0.20 | -0.11 | -0.10 | 0.11 | 0.11 | -0.08 | -0.26 | -0.16 | -0.05 | 0.03 | 0.28 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.31 | 0.31 | -1.76 | 0.31 | -1.76 | 0.09 | -0.18 |
| 2023 | -0.02 | 0.82 | -2.22 | 0.82 | -2.22 | 1.17 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 88% of the gross P&L (11% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.24% against 1.61%).
- Against the market: long side 1.48% a year (Sharpe 0.84), short side 0.13% (Sharpe 0.08; positive = its names lagged the market); long share 92%. Raw: long 2.34%, short -0.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.08% | 0.06 | 0.34 |
| mid | 53% | 0.86% | 0.64 | 0.34 |
| high | 42% | 0.67% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.132% | -8.2% | 210 |
| BBIO@2019-06-27 | BBIO | 0.119% | 7.4% | 501 |
| MARA@2014-07-28 | MARA | -0.110% | -6.8% | 481 |
| BTAI@2018-03-08 | BTAI | -0.104% | -6.4% | 419 |
| AMC@2013-12-18 | AMC | -0.103% | -6.4% | 417 |
| EBIX@2004-01-02 | EBIX | -0.101% | -6.2% | 482 |
| DMYI@2021-01-04 | IONQ | -0.100% | -6.2% | 418 |
| CVNA@2017-04-28 | CVNA | -0.098% | -6.1% | 481 |
| FRC@2010-12-09 |  | 0.087% | 5.4% | 333 |
| TWST@2018-10-31 | TWST | -0.085% | -5.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00131 | 198.9% | -0.2604% | -8.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00134 | 135.8% | -0.1820% | -5.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00060 | 259.7% | 0.1549% | 4.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00093 | 165.7% | 0.1548% | 4.8% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00147 | 95.5% | 0.1404% | 4.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00109 | 93.9% | -0.1022% | -3.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00081 | 118.4% | 0.0964% | 3.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00112 | 82.5% | 0.0925% | 2.9% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | -0.00201 | -40.5% | 0.0816% | 2.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00091 | 87.5% | -0.0800% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | 0.00 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
