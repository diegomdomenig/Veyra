# r2_ps33_clv_resid

Minus 2^(-j/2) over the 3 newest full days (close panel) of CLV net of z, cv/sigma_id and x_on/sigma_on (catalogue main).

Family PS, catalogue idea PS33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.59 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.87 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 13% / 46% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 12.0% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 1.75% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.56 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.71 | 0.14 |
| residual Sharpe after momentum and reversal | 1.59 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.37 |
| rank IC x 100 | -0.01 | -0.18 |
| IC t-stat | -0.09 | -0.94 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.25 |
| Sharpe, gross, best-net half-life | 1.18 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.49 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.18 | **1.59** | -0.22 | 0.02 | 0.33 |
| unsmoothed (h0) | 0.71 | 0.71 | -0.02 | 0.11 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.30 | 0.11 | 0.09 | 0.06 | 0.45 | -0.55 | -0.04 | -0.12 | -0.38 | -0.05 | -0.20 | -0.24 | -0.20 | -0.03 | 0.49 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.77 | 0.71 | -9.56% | 10.31% | 81.8% |
| 2 | -3.55 | 0.48 | -5.20% | 5.65% | 44.8% |
| 5 | -1.85 | 0.80 | -2.86% | 3.85% | 30.5% |
| 10 | -0.84 | 0.99 | -1.40% | 2.80% | 22.2% |
| 20 | -0.12 | 1.13 | -0.22% | 2.04% | 16.2% |
| 40 | 0.31 | 1.18 | 0.62% | 1.51% | 12.0% |
| 60 | 0.20 | 0.95 | 0.41% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.26 | -0.24 | -0.15 | 0.09 | -0.06 | 0.05 | 0.01 | -0.02 | -0.10 | -0.23 | -0.08 | -0.10 | -0.17 | -0.11 | -0.06 | -0.13 | -0.15 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.04 | 0.83 | 0.02 | -0.20 | -7.18 | 0.83 | 0.02 |
| 2023 | 0.01 | 1.62 | 0.66 | 1.79 | -6.35 | 1.62 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.18

- Top 1% of name-days: 117% of the gross P&L (13% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.66% against 2.38%).
- Against the market: long side 0.68% a year (Sharpe 0.52), short side 1.75% (Sharpe 1.61; positive = its names lagged the market); long share 28%. Raw: long 1.53%, short 0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.15% | 0.95 | 0.35 |
| mid | 36% | 0.86% | 0.85 | 0.33 |
| high | 16% | 0.38% | 0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.381% | 16.0% | 208 |
| INDO@2019-12-19 | INDO | -0.168% | -7.1% | 168 |
| PSAC@2020-09-02 | FFIE | 0.159% | 6.7% | 19 |
| RXDX@2021-03-12 |  | 0.122% | 5.1% | 186 |
| CVNA@2017-04-28 | CVNA | 0.109% | 4.6% | 481 |
| VTYX@2021-10-21 | VTYX | 0.108% | 4.5% | 229 |
| UPST@2020-12-16 | UPST | 0.107% | 4.5% | 501 |
| PRVB@2018-07-24 |  | 0.102% | 4.3% | 80 |
| ACMR@2017-11-03 | ACMR | 0.094% | 4.0% | 501 |
| YMAB@2018-09-21 | YMAB | 0.091% | 3.8% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00574 | 135.8% | 0.7789% | 16.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00148 | 165.7% | 0.2454% | 5.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00074 | 259.7% | 0.1913% | 4.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00238 | 66.5% | 0.1584% | 3.3% |  |
| 2022-05-16 | INDO@2019-12-19 | INDO | 0.00554 | 27.1% | 0.1502% | 3.2% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00463 | 32.0% | -0.1480% | -3.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00171 | 82.0% | 0.1401% | 3.0% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00288 | -44.3% | 0.1276% | 2.7% |  |
| 2022-05-09 | INDO@2019-12-19 | INDO | 0.00547 | -22.7% | -0.1242% | -2.6% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00227 | 50.3% | 0.1141% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 35% of the gross P&L (10% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.97% against 1.01%).
- Against the market: long side 0.53% a year (Sharpe 0.67), short side 0.48% (Sharpe 0.54; positive = its names lagged the market); long share 52%. Raw: long 1.45%, short -0.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.14% | 0.15 | 0.35 |
| mid | 74% | 0.74% | 0.84 | 0.33 |
| high | 12% | 0.12% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.120% | 11.9% | 333 |
| RETA@2016-05-26 |  | -0.113% | -11.3% | 436 |
| AMC@2013-12-18 | AMC | 0.108% | 10.8% | 415 |
| AEHR@2004-01-02 | AEHR | 0.106% | 10.5% | 501 |
| RXDX@2021-03-12 |  | 0.102% | 10.2% | 177 |
| TRUP@2014-07-18 | TRUP | 0.086% | 8.5% | 501 |
| GRPN@2011-11-04 | GRPN | -0.082% | -8.2% | 375 |
| PTIE@2004-01-02 | SAVA | 0.081% | 8.0% | 500 |
| GSHD@2018-04-27 | GSHD | 0.079% | 7.9% | 501 |
| TPIC@2016-07-22 | TPIC | 0.075% | 7.5% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00123 | 198.9% | -0.2453% | -12.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00086 | 268.1% | -0.2318% | -11.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00094 | 165.7% | 0.1562% | 7.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00099 | 135.8% | 0.1347% | 6.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00106 | 82.5% | 0.0879% | 4.4% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.00142 | -59.6% | 0.0843% | 4.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00067 | 124.8% | 0.0837% | 4.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00108 | -74.6% | -0.0809% | -4.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00080 | 97.0% | -0.0779% | -3.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00095 | 81.7% | -0.0773% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.01 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **5,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
