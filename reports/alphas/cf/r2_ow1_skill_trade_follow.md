# r2_ow1_skill_trade_follow

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); sum (sk - 0.5) x tau, L = 12, ROLL, live 100 sessions (catalogue).

Family OW, catalogue idea OW1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.16 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 549% / 16% / -274% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.61% / 0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.19 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.10 | -0.32 |
| residual Sharpe after momentum and reversal | 0.16 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.34 |
| rank IC x 100 | 0.00 | -0.14 |
| IC t-stat | 0.03 | -1.34 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.50 |
| Sharpe, gross, best-net half-life | 0.13 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.48 |
| best-net half-life | 20 | 60 |
| style R² | 0.10 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.13 | **0.16** | -0.06 | 0.03 | 0.04 |
| unsmoothed (h0) | -0.10 | -0.07 | -0.07 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | -0.03 | 0.10 | -0.02 | -0.01 | -0.17 | -0.13 | 0.00 | -0.07 | -0.03 | 0.07 | -0.08 | 0.06 | -0.02 | 0.10 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.10 | -1.30% | 0.89% | 7.1% |
| 2 | -0.76 | -0.18 | -1.23% | 0.68% | 5.4% |
| 5 | -0.59 | -0.05 | -0.94% | 0.60% | 4.8% |
| 10 | -0.37 | 0.13 | -0.59% | 0.54% | 4.3% |
| 20 | -0.33 | 0.13 | -0.53% | 0.49% | 3.9% |
| 40 | -0.36 | 0.04 | -0.62% | 0.45% | 3.6% |
| 60 | -0.37 | 0.01 | -0.67% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.04 | -0.02 | -0.05 | -0.04 | -0.06 | -0.05 | -0.06 | -0.09 | -0.09 | -0.08 | -0.07 | -0.06 | -0.06 | -0.09 | -0.06 | -0.06 | -0.09 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.06 | -0.17 | -0.68 | -0.35 | -1.04 | -0.19 | -0.66 |
| 2023 | -0.05 | 0.45 | -0.05 | 0.18 | -0.53 | 0.45 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.13

- Top 1% of name-days: 549% of the gross P&L (16% of the absolute contributions); top 10 names: -274%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.20%).
- Against the market: long side -0.54% a year (Sharpe -0.23), short side 0.79% (Sharpe 0.36; positive = its names lagged the market); long share -219%. Raw: long 0.30%, short -0.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -552% | -1.12% | -0.94 | 0.36 |
| mid | 154% | 0.31% | 0.29 | 0.37 |
| high | 497% | 1.01% | 1.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | 0.211% | 103.9% | 64 |
| ONEM@2020-01-31 |  | -0.183% | -89.9% | 291 |
| CVAC@2020-08-14 | CVAC | 0.183% | 89.9% | 501 |
| ARQT@2020-01-31 | ARQT | -0.164% | -80.9% | 251 |
| PRVB@2018-07-24 |  | 0.164% | 80.5% | 81 |
| CCXI@2012-02-08 |  | -0.161% | -79.2% | 210 |
| XMTR@2021-06-30 | XMTR | -0.159% | -78.4% | 376 |
| BAND@2017-11-10 | BAND | -0.158% | -77.8% | 501 |
| HAQ.U@2005-07-29 | ALT | -0.144% | -70.9% | 230 |
| WTW@2004-01-02 | WW | -0.144% | -70.7% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00149 | 259.7% | 0.3871% | 95.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00159 | 198.9% | 0.3170% | 78.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00214 | 109.2% | -0.2336% | -57.8% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00244 | -83.1% | 0.2027% | 50.2% | yes |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00273 | 69.4% | -0.1899% | -47.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00235 | 75.9% | -0.1783% | -44.1% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00229 | 67.7% | -0.1549% | -38.3% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00202 | -74.6% | 0.1505% | 37.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00107 | 135.8% | 0.1448% | 35.8% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | -0.00249 | -56.4% | 0.1404% | 34.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -512% of the gross P&L (16% of the absolute contributions); top 10 names: -220%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against -0.16%).
- Against the market: long side -0.59% a year (Sharpe -0.25), short side 0.46% (Sharpe 0.21; positive = its names lagged the market); long share 456%. Raw: long 0.24%, short -0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 824% | -1.33% | -1.14 | 0.36 |
| mid | -243% | 0.39% | 0.37 | 0.37 |
| high | -481% | 0.77% | 0.87 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.285% | -176.9% | 481 |
| SI@2019-11-07 | SI | -0.205% | 127.0% | 314 |
| ARQT@2020-01-31 | ARQT | -0.191% | 118.4% | 251 |
| CUTR@2004-03-31 | CUTR | 0.178% | -110.4% | 461 |
| MOTV@2021-02-01 | FRGE | 0.171% | -106.2% | 64 |
| HAQ.U@2005-07-29 | ALT | -0.167% | 103.8% | 230 |
| CVAC@2020-08-14 | CVAC | 0.154% | -95.4% | 501 |
| ONEM@2020-01-31 |  | -0.153% | 95.1% | 291 |
| FGEN@2014-11-14 | FGEN | 0.142% | -88.1% | 376 |
| PACB@2010-10-27 | PACB | 0.141% | -87.6% | 458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00215 | 109.2% | -0.2352% | 73.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00242 | -83.1% | 0.2013% | -62.9% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00243 | 82.8% | -0.2010% | 62.8% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00277 | 69.4% | -0.1922% | 60.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00072 | 259.7% | 0.1880% | -58.7% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00236 | 75.9% | -0.1790% | 55.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00216 | -74.6% | 0.1615% | -50.4% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00230 | 66.3% | 0.1527% | -47.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00221 | 67.7% | -0.1499% | 46.8% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00297 | 49.4% | -0.1467% | 45.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.31 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **1,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
