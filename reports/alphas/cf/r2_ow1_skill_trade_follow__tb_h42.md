# r2_ow1_skill_trade_follow__tb_h42

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 42 sessions.

Family OW, catalogue idea OW1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.72** |
| Sharpe, gross, unsmoothed | -0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.72 / -0.78 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.68 / -0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 18% / 28% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -1.27 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -1.27 |
| Sharpe, net of the cost model ($100M) | -2.07 |
| annual return, net of 5 bps | -2.10% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.31% / 1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.72 | -0.83 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.78 | -0.84 |
| residual Sharpe after momentum and reversal | -0.72 | -0.92 |
| Sharpe, gross, returns clipped at ±30% | -0.68 | -0.79 |
| rank IC x 100 | -0.27 | -0.33 |
| IC t-stat | -2.01 | -2.62 |
| P&L t-stat, gross, unsmoothed | -1.19 | -1.25 |
| Sharpe, gross, best-net half-life | -0.77 | -0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 | -1.23 |
| best-net half-life | 20 | 60 |
| style R² | 0.06 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.72 | **-0.72** | -0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.78 | -0.78 | -0.03 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.10 | -0.04 | 0.12 | -0.03 | 0.03 | -0.09 | -0.15 | 0.06 | -0.02 | 0.02 | 0.07 | 0.03 | 0.07 | 0.00 | 0.06 | -1.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.08 | -0.78 | -3.88% | 2.19% | 17.4% |
| 2 | -1.64 | -0.78 | -3.00% | 1.33% | 10.5% |
| 5 | -1.43 | -0.72 | -2.47% | 0.98% | 7.8% |
| 10 | -1.37 | -0.75 | -2.23% | 0.76% | 6.1% |
| 20 | -1.31 | -0.77 | -2.10% | 0.61% | 4.9% |
| 40 | -1.33 | -0.86 | -2.18% | 0.52% | 4.1% |
| 60 | -1.33 | -0.90 | -2.24% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.23 | -0.16 | -0.20 | -0.19 | -0.18 | -0.14 | -0.11 | -0.10 | -0.07 | -0.04 | -0.05 | -0.10 | -0.08 | 0.01 | -0.01 | -0.03 | -0.03 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.17 | -0.39 | -1.08 | -0.78 | -2.04 | -0.60 | -1.13 |
| 2023 | -0.37 | -1.08 | -1.82 | -0.79 | -2.13 | -0.96 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.72

- Top 1% of name-days: -20% of the gross P&L (18% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.68 (return a year -1.12% against -1.24%).
- Against the market: long side -2.39% a year (Sharpe -0.95), short side 1.17% (Sharpe 0.48; positive = its names lagged the market); long share 196%. Raw: long -1.55%, short 0.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | -2.21% | -1.93 | 0.35 |
| mid | 11% | -0.14% | -0.11 | 0.37 |
| high | -90% | 1.12% | 1.05 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.286% | -23.1% | 481 |
| ACCD@2020-07-02 | ACCD | -0.211% | 17.1% | 501 |
| FRC@2010-12-09 |  | -0.207% | 16.7% | 333 |
| RSVA@2021-01-05 | ENVX | -0.207% | 16.7% | 500 |
| HAQ.U@2005-07-29 | ALT | -0.200% | 16.2% | 230 |
| CUTR@2004-03-31 | CUTR | 0.194% | -15.7% | 461 |
| TXG@2019-09-12 | TXG | -0.178% | 14.4% | 501 |
| ROKU@2017-09-28 | ROKU | 0.170% | -13.8% | 501 |
| COIN@2021-04-14 | COIN | 0.165% | -13.4% | 438 |
| ONEM@2020-01-31 |  | -0.161% | 13.0% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00257 | -74.6% | 0.1919% | -7.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00223 | 82.8% | -0.1848% | 7.5% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00235 | 75.9% | -0.1783% | 7.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00068 | 259.7% | 0.1754% | -7.1% |  |
| 2022-10-31 | TSP@2021-04-15 | TSP | -0.00374 | -45.6% | 0.1705% | -6.9% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00234 | 69.4% | -0.1628% | 6.6% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00238 | 66.3% | 0.1581% | -6.4% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00155 | 99.7% | -0.1541% | 6.3% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00263 | 57.7% | 0.1514% | -6.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00055 | 268.1% | 0.1469% | -6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.78

- Top 1% of name-days: -52% of the gross P&L (19% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.76 (return a year -1.34% against -1.44%).
- Against the market: long side -2.09% a year (Sharpe -0.81), short side 0.62% (Sharpe 0.26; positive = its names lagged the market); long share 142%. Raw: long -1.23%, short -0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 167% | -2.41% | -2.02 | 0.35 |
| mid | 3% | -0.04% | -0.03 | 0.37 |
| high | -70% | 1.00% | 0.89 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RSVA@2021-01-05 | ENVX | -0.239% | 16.6% | 500 |
| CVNA@2017-04-28 | CVNA | 0.237% | -16.4% | 481 |
| CUTR@2004-03-31 | CUTR | 0.218% | -15.1% | 461 |
| FRC@2010-12-09 |  | -0.218% | 15.1% | 333 |
| HAQ.U@2005-07-29 | ALT | -0.194% | 13.5% | 230 |
| ACCD@2020-07-02 | ACCD | -0.190% | 13.2% | 501 |
| TMDX@2019-05-02 | TMDX | -0.182% | 12.6% | 501 |
| TWOU@2014-03-28 | TWOU | 0.164% | -11.4% | 355 |
| AYX@2017-03-24 | AYX | 0.161% | -11.1% | 501 |
| PAGS@2018-01-24 | PAGS | -0.159% | 11.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00248 | 82.8% | -0.2053% | 7.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00269 | -74.6% | 0.2007% | -7.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00260 | 75.9% | -0.1970% | 6.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00075 | 259.7% | 0.1949% | -6.8% |  |
| 2022-10-31 | TSP@2021-04-15 | TSP | -0.00415 | -45.6% | 0.1895% | -6.6% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00343 | -49.4% | -0.1695% | 5.9% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00251 | 66.3% | 0.1667% | -5.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00161 | 99.7% | -0.1609% | 5.6% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00269 | 57.7% | 0.1552% | -5.4% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00303 | 51.2% | -0.1552% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.14 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **1,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
