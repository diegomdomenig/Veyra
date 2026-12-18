# r2_pr20_semibeta_spread__mc_corr_mm

Minus ρM⁻ ⟂ ρ (semicorrelation), exact centring, monthly formation.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.01 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.08 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3871% / 11% / 3065% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.22% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.26 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.00 | -0.29 |
| residual Sharpe after momentum and reversal | 0.01 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.33 |
| rank IC x 100 | -0.03 | -0.53 |
| IC t-stat | -0.19 | -1.92 |
| P&L t-stat, gross, unsmoothed | -0.00 | -0.47 |
| Sharpe, gross, best-net half-life | 0.01 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.46 |
| best-net half-life | 2 | 20 |
| style R² | 0.23 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.01 | **0.01** | -0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.00 | 0.00 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.31 | -0.16 | -0.03 | 0.02 | 0.10 | 0.11 | -0.07 | -0.06 | -0.02 | 0.06 | -0.04 | -0.07 | 0.01 | -0.04 | -0.07 | 0.23 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.00 | -0.76% | 0.51% | 4.0% |
| 2 | -0.46 | 0.01 | -0.68% | 0.44% | 3.5% |
| 5 | -0.50 | -0.05 | -0.73% | 0.41% | 3.2% |
| 10 | -0.49 | -0.06 | -0.71% | 0.38% | 3.0% |
| 20 | -0.54 | -0.13 | -0.78% | 0.35% | 2.8% |
| 40 | -0.72 | -0.32 | -1.03% | 0.33% | 2.6% |
| 60 | -0.81 | -0.40 | -1.14% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.07 | -0.05 | -0.02 | -0.02 | -0.05 | -0.04 | -0.06 | -0.03 | -0.05 | -0.04 | -0.01 | 0.01 | -0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | -0.15 | -0.60 | -0.06 | -0.55 | -0.15 | -0.60 |
| 2023 | 0.04 | 0.18 | -0.30 | 0.07 | -0.46 | 0.18 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.01

- Top 1% of name-days: -3871% of the gross P&L (11% of the absolute contributions); top 10 names: 3065%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.11% against 0.01%).
- Against the market: long side -0.11% a year (Sharpe -0.12), short side 0.22% (Sharpe 0.23; positive = its names lagged the market); long share -107%. Raw: long 0.73%, short -0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1192% | -0.10% | -0.12 | 0.34 |
| mid | 7745% | 0.65% | 0.73 | 0.34 |
| high | -6453% | -0.54% | -0.65 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.128% | 1517.9% | 439 |
| PSAC@2020-09-02 | FFIE | 0.113% | 1347.7% | 20 |
| HMST@2012-02-10 | HMST | 0.108% | 1282.3% | 461 |
| PRVB@2018-07-24 |  | -0.097% | -1150.7% | 81 |
| OM@2020-09-15 | OM | 0.089% | 1060.0% | 147 |
| CTRN@2005-05-18 | CTRN | 0.087% | 1034.0% | 501 |
| CUTR@2004-03-31 | CUTR | -0.086% | -1024.5% | 461 |
| APP@2021-04-15 | APP | -0.084% | -995.3% | 438 |
| SNTA@2007-02-06 | MDGL | -0.082% | -976.1% | 501 |
| MRVI@2020-11-20 | MRVI | 0.081% | 969.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00082 | 259.7% | -0.2138% | -1279.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00059 | 268.1% | -0.1575% | -942.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00065 | 198.9% | 0.1287% | 770.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00088 | 109.2% | 0.0966% | 578.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00112 | 82.5% | -0.0926% | -554.7% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00108 | 82.8% | 0.0898% | 537.4% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00106 | 82.0% | -0.0867% | -518.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00112 | 69.7% | 0.0778% | 465.7% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00096 | 79.2% | 0.0763% | 456.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00056 | 135.8% | -0.0754% | -451.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 3707% of the gross P&L (11% of the absolute contributions); top 10 names: -5373%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.00%).
- Against the market: long side -0.07% a year (Sharpe -0.07), short side 0.16% (Sharpe 0.16; positive = its names lagged the market); long share -75%. Raw: long 0.77%, short -0.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3069% | -0.13% | -0.15 | 0.34 |
| mid | -14574% | 0.63% | 0.69 | 0.34 |
| high | 11604% | -0.50% | -0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.123% | -2864.8% | 439 |
| PRVB@2018-07-24 |  | -0.120% | 2788.1% | 81 |
| PSAC@2020-09-02 | FFIE | 0.113% | -2630.9% | 20 |
| HMST@2012-02-10 | HMST | 0.112% | -2607.4% | 461 |
| OM@2020-09-15 | OM | 0.089% | -2065.2% | 147 |
| CUTR@2004-03-31 | CUTR | -0.088% | 2048.1% | 461 |
| MRVI@2020-11-20 | MRVI | 0.085% | -1967.7% | 501 |
| CTRN@2005-05-18 | CTRN | 0.084% | -1948.0% | 501 |
| CYTK@2004-04-29 | CYTK | -0.084% | 1944.0% | 501 |
| SNTA@2007-02-06 | MDGL | -0.083% | 1930.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00101 | 259.7% | -0.2614% | 3050.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00058 | 268.1% | -0.1555% | 1815.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00059 | 198.9% | 0.1182% | -1379.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00117 | 82.5% | -0.0964% | 1124.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00088 | 109.2% | 0.0962% | -1123.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00140 | 66.5% | -0.0930% | 1085.7% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00108 | 82.8% | 0.0895% | -1044.6% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00107 | 82.0% | -0.0877% | 1023.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00097 | 79.2% | 0.0769% | -897.6% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00109 | 69.7% | 0.0762% | -889.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.23 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
