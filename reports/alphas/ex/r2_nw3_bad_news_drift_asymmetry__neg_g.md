# r2_nw3_bad_news_drift_asymmetry__neg_g

Negative leg only, gated: z[k] standardised among the live bad-news names (do bigger bad-news moves drift more?).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 15% / 173% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -5.86 |
| annual return, net of 5 bps | -5.86% |
| daily turnover | 46.3% |
| cost-model cost a year | 51.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -3.07% / 3.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.29 |
| residual Sharpe after momentum and reversal | 0.03 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.28 |
| rank IC x 100 | -0.06 | 0.02 |
| IC t-stat | -1.33 | 0.43 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.93 |
| Sharpe, gross, best-net half-life | 0.03 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.29 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.03** | 0.13 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.03 | 0.03 | 0.13 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.05 | -0.04 | 0.01 | 0.04 | 0.08 | 0.04 | -0.01 | -0.04 | -0.03 | -0.00 | -0.03 | -0.03 | 0.04 | 0.02 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.03 | -5.86% | 5.84% | 46.3% |
| 2 | -0.71 | -0.21 | -4.95% | 3.24% | 25.7% |
| 5 | -0.84 | -0.40 | -4.55% | 2.13% | 16.9% |
| 10 | -0.93 | -0.54 | -3.99% | 1.42% | 11.3% |
| 20 | -0.93 | -0.61 | -3.32% | 0.92% | 7.3% |
| 40 | -0.90 | -0.61 | -2.79% | 0.63% | 5.0% |
| 60 | -0.84 | -0.57 | -2.49% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.00 | -0.07 | -0.03 | -0.07 | -0.09 | -0.09 | -0.08 | -0.08 | -0.07 | -0.10 | -0.16 | -0.12 | -0.12 | -0.09 | -0.08 | -0.09 | -0.08 | -0.10 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.20 | -1.08 | -0.20 | -1.08 | -0.20 | -1.08 |
| 2013 | 0.01 | 1.68 | 0.70 | 1.68 | 0.70 | 1.68 | 0.70 |
| 2014 | -0.39 | -1.08 | -2.16 | -1.08 | -2.16 | -1.08 | -2.16 |
| 2015 | 0.03 | -0.27 | -1.23 | -0.27 | -1.23 | -0.27 | -1.23 |
| 2016 | 0.20 | 1.35 | 0.57 | 1.35 | 0.57 | 1.35 | 0.57 |
| 2017 | -0.01 | -0.53 | -1.28 | -0.53 | -1.28 | -0.53 | -1.28 |
| 2018 | -0.15 | -1.60 | -2.39 | -1.60 | -2.39 | -1.60 | -2.39 |
| 2019 | -0.38 | -1.67 | -2.35 | -1.67 | -2.35 | -1.67 | -2.35 |
| 2020 | 0.08 | 1.10 | 0.57 | 1.10 | 0.57 | 1.10 | 0.57 |
| 2021 | 0.04 | 0.83 | 0.33 | 0.83 | 0.33 | 0.83 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: 23% of the gross P&L (15% of the absolute contributions); top 10 names: 173%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.11% against 0.23%).
- Against the market: long side -3.07% a year (Sharpe -0.49), short side 3.27% (Sharpe 0.46; positive = its names lagged the market); long share -1553%. Raw: long 4.28%, short -4.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 210% | 0.47% | 0.10 | 0.22 |
| mid | 169% | 0.38% | 0.07 | 0.29 |
| high | -280% | -0.63% | -0.13 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.609% | 270.1% | 225 |
| CCXI@2012-02-08 | CCXI | 0.560% | 248.4% | 23 |
| SGMO@2004-01-02 | SGMO | -0.392% | -173.8% | 100 |
| MMR@2004-01-02 |  | -0.391% | -173.7% | 49 |
| PTCT@2013-06-20 | PTCT | 0.389% | 172.5% | 159 |
| PTLA@2013-05-22 | PTLA | -0.377% | -167.2% | 130 |
| SABR@2014-04-17 | SABR | 0.371% | 164.7% | 116 |
| PRTA@2012-12-21 | PRTA | -0.361% | -160.0% | 90 |
| MDR@2004-01-02 | MDR | -0.344% | -152.7% | 38 |
| ARVN@2018-09-27 | ARVN | 0.326% | 144.6% | 29 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.09857 | -61.9% | 6.1064% | 271.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.04689 | 87.0% | -4.0795% | -181.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.05867 | 51.7% | -3.0337% | -134.8% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.08930 | 31.3% | -2.7975% | -124.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.04344 | -62.3% | -2.7066% | -120.3% |  |
| 2019-01-07 | SAGE@2014-07-18 | SAGE | 0.06136 | 42.7% | 2.6191% | 116.4% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.06653 | 37.2% | -2.4771% | -110.1% |  |
| 2020-10-22 | ALGN@2004-01-02 | ALGN | 0.06491 | 35.0% | 2.2698% | 100.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02892 | 73.9% | 2.1358% | 94.9% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | -0.07969 | -26.3% | 2.0947% | 93.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.01 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **33,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
