# r2_pm6_id_mom_term__sign_xmom

Up/down-day balance (__sign) with the total-return 12-1 T-stat regressed out.

Family PM, catalogue idea PM6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.03 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -846% / 12% / -94% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.86 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / 0.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | 0.11 |
| residual Sharpe after momentum and reversal | 0.03 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.44 |
| rank IC x 100 | 0.42 | 0.69 |
| IC t-stat | 3.04 | 3.15 |
| P&L t-stat, gross, unsmoothed | -0.03 | 0.19 |
| Sharpe, gross, best-net half-life | 0.09 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.03** | 0.06 | 0.06 | 0.03 |
| unsmoothed (h0) | -0.02 | -0.12 | 0.11 | 0.07 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.10 | -0.22 | 0.09 | -0.17 | -0.29 | 0.14 | -0.13 | 0.34 | 0.09 | -0.10 | 0.04 | 0.41 | 0.15 | 0.04 | 0.40 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.02 | -1.46% | 1.17% | 9.3% |
| 2 | -0.44 | 0.01 | -0.82% | 0.59% | 4.6% |
| 5 | -0.41 | -0.04 | -0.77% | 0.45% | 3.6% |
| 10 | -0.44 | -0.10 | -0.83% | 0.39% | 3.1% |
| 20 | -0.43 | -0.11 | -0.81% | 0.35% | 2.8% |
| 40 | -0.30 | 0.00 | -0.58% | 0.33% | 2.7% |
| 60 | -0.21 | 0.09 | -0.40% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.44 | 0.46 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 | 0.47 | 0.47 | 0.47 | 0.47 | 0.47 | 0.47 | 0.44 | 0.44 | 0.43 | 0.42 | 0.41 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | -0.15 | -0.47 | 0.06 | -0.75 | -0.15 | -0.47 |
| 2023 | 0.57 | 0.33 | 0.05 | -0.09 | -0.80 | 0.33 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -846% of the gross P&L (12% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.60% against 0.17%).
- Against the market: long side -0.32% a year (Sharpe -0.31), short side 0.47% (Sharpe 0.36; positive = its names lagged the market); long share -220%. Raw: long 0.60%, short -0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -640% | -1.11% | -1.06 | 0.35 |
| mid | 564% | 0.98% | 0.88 | 0.33 |
| high | 176% | 0.31% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.229% | -131.7% | 501 |
| PRVB@2018-07-24 |  | -0.169% | -97.1% | 81 |
| CVNA@2017-04-28 | CVNA | -0.144% | -82.8% | 481 |
| VACQ@2020-11-24 | RKLB | 0.139% | 80.1% | 209 |
| PSAC@2020-09-02 | FFIE | 0.132% | 76.0% | 20 |
| SI@2019-11-07 | SI | -0.108% | -62.4% | 314 |
| JWS@2020-07-06 | CANO | 0.106% | 61.1% | 103 |
| AMC@2013-12-18 | AMC | 0.105% | 60.3% | 417 |
| ELF@2016-09-22 | ELF | 0.097% | 56.0% | 501 |
| NVAX@2004-01-02 | NVAX | -0.093% | -53.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00160 | 268.1% | -0.4299% | -124.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00145 | 259.7% | -0.3767% | -109.0% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00195 | 82.0% | -0.1595% | -46.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00067 | 165.7% | 0.1105% | 32.0% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00221 | 49.4% | -0.1092% | -31.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00083 | 124.8% | -0.1034% | -29.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00047 | 198.9% | -0.0930% | -26.9% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00170 | -53.6% | 0.0908% | 26.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00202 | 44.9% | -0.0906% | -26.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00124 | -70.5% | 0.0871% | 25.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 6683% of the gross P&L (12% of the absolute contributions); top 10 names: 741%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.52% against -0.04%).
- Against the market: long side -0.23% a year (Sharpe -0.23), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 253%. Raw: long 0.70%, short -0.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2023% | -0.75% | -0.69 | 0.34 |
| mid | -1661% | 0.62% | 0.56 | 0.33 |
| high | -261% | 0.10% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.151% | 407.6% | 81 |
| RETA@2016-05-26 |  | -0.132% | 357.0% | 439 |
| SNTA@2007-02-06 | MDGL | -0.130% | 350.9% | 501 |
| PSAC@2020-09-02 | FFIE | 0.117% | -315.2% | 20 |
| CDLX@2018-02-09 | CDLX | 0.107% | -288.0% | 293 |
| VACQ@2020-11-24 | RKLB | 0.104% | -280.5% | 209 |
| CVNA@2017-04-28 | CVNA | -0.096% | 259.0% | 481 |
| JWS@2020-07-06 | CANO | 0.094% | -254.3% | 103 |
| COIN@2021-04-14 | COIN | -0.094% | 254.0% | 438 |
| NVAX@2004-01-02 | NVAX | -0.093% | 250.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00129 | 259.7% | -0.3351% | 454.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00101 | 268.1% | -0.2695% | 365.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00092 | 198.9% | -0.1839% | 249.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00136 | 124.8% | -0.1692% | 229.5% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00197 | 82.0% | -0.1614% | 218.9% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00200 | 49.4% | -0.0989% | 134.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00081 | 118.4% | -0.0963% | 130.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00110 | -83.1% | -0.0911% | 123.5% | yes |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00145 | 56.0% | -0.0810% | 109.9% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00111 | -70.5% | 0.0781% | -105.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.56 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
