# r2_pm42_signed_volume_co__daily_inv

Daily form with quiet sessions weighted up: weights 1 / dv.

Family PM, catalogue idea PM42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.80 / -1.61 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.29 / -0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 330% / 12% / 33% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.32% / 0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | 0.01 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.55 | -0.08 |
| residual Sharpe after momentum and reversal | -0.80 | -0.55 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | 0.06 |
| rank IC x 100 | 0.53 | 1.18 |
| IC t-stat | 1.62 | 2.44 |
| P&L t-stat, gross, unsmoothed | -0.73 | -0.13 |
| Sharpe, gross, best-net half-life | -0.31 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.08 |
| best-net half-life | 60 | 40 |
| style R² | 0.81 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.31 | **-0.80** | 0.49 | 0.12 | 0.59 |
| unsmoothed (h0) | -0.55 | -1.61 | 0.65 | 0.07 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.23 | -0.05 | -0.00 | -0.15 | -0.30 | 0.77 | -0.05 | 0.30 | 0.25 | 0.00 | 0.11 | 0.38 | 0.13 | 0.19 | 0.81 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.55 | -3.89% | 1.59% | 12.6% |
| 2 | -0.78 | -0.53 | -2.91% | 0.68% | 5.4% |
| 5 | -0.71 | -0.50 | -2.59% | 0.51% | 4.0% |
| 10 | -0.64 | -0.45 | -2.30% | 0.43% | 3.4% |
| 20 | -0.58 | -0.39 | -1.99% | 0.38% | 3.0% |
| 40 | -0.52 | -0.34 | -1.73% | 0.35% | 2.8% |
| 60 | -0.49 | -0.31 | -1.60% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.56 | 0.59 | 0.57 | 0.63 | 0.64 | 0.64 | 0.62 | 0.65 | 0.70 | 0.69 | 0.72 | 0.74 | 0.74 | 0.72 | 0.73 | 0.76 | 0.78 | 0.74 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.50 | -0.48 | -0.65 | -0.44 | -0.83 | -0.48 | -0.65 |
| 2023 | 0.55 | -0.08 | -0.28 | -0.77 | -1.45 | -0.08 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.31

- Top 1% of name-days: 330% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.95% against -1.01%).
- Against the market: long side -1.32% a year (Sharpe -0.76), short side 0.29% (Sharpe 0.15; positive = its names lagged the market); long share 128%. Raw: long -0.40%, short -0.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | -0.70% | -0.50 | 0.33 |
| mid | -11% | 0.11% | 0.07 | 0.34 |
| high | 42% | -0.42% | -0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | -0.178% | 17.6% | 64 |
| SI@2019-11-07 | SI | -0.147% | 14.6% | 314 |
| CUTR@2004-03-31 | CUTR | -0.133% | 13.1% | 461 |
| LPG@2014-05-08 | LPG | 0.117% | -11.6% | 501 |
| SMCI@2007-03-29 | SMCI | 0.115% | -11.4% | 376 |
| IMGN@2004-01-02 | IMGN | 0.111% | -11.0% | 210 |
| SNTA@2007-02-06 | MDGL | -0.110% | 10.9% | 501 |
| NINE@2018-01-19 | NINE | -0.109% | 10.8% | 81 |
| ELF@2016-09-22 | ELF | 0.104% | -10.3% | 501 |
| RETA@2016-05-26 |  | -0.104% | 10.3% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00074 | 268.1% | -0.1981% | 9.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00117 | 135.8% | 0.1582% | -7.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00116 | 124.8% | -0.1449% | 7.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00068 | 198.9% | -0.1348% | 6.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00113 | 118.4% | -0.1334% | 6.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00077 | 165.7% | 0.1281% | -6.4% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | -0.00182 | 57.5% | -0.1048% | 5.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00128 | -70.5% | 0.0904% | -4.5% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00180 | 44.9% | -0.0810% | 4.0% |  |
| 2022-08-04 | MOTV@2021-02-01 | FRGE | 0.00238 | 33.0% | 0.0784% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 173% of the gross P&L (12% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -1.95% against -2.06%).
- Against the market: long side -1.45% a year (Sharpe -0.79), short side -0.62% (Sharpe -0.28; positive = its names lagged the market); long share 70%. Raw: long -0.54%, short -1.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | -1.15% | -0.78 | 0.34 |
| mid | 19% | -0.39% | -0.24 | 0.33 |
| high | 25% | -0.52% | -0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | -0.143% | 6.9% | 64 |
| SMCI@2007-03-29 | SMCI | 0.113% | -5.5% | 376 |
| CDLX@2018-02-09 | CDLX | 0.112% | -5.4% | 293 |
| RNG@2013-09-27 | RNG | 0.107% | -5.2% | 501 |
| LPG@2014-05-08 | LPG | 0.103% | -5.0% | 501 |
| ELF@2016-09-22 | ELF | 0.097% | -4.7% | 501 |
| SKYW@2004-01-02 | SKYW | 0.097% | -4.7% | 501 |
| FRC@2010-12-09 |  | 0.096% | -4.7% | 333 |
| AEHR@2004-01-02 | AEHR | 0.096% | -4.7% | 501 |
| NINE@2018-01-19 | NINE | -0.091% | 4.4% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00055 | 268.1% | -0.1469% | 3.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00111 | 124.8% | -0.1382% | 3.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00051 | 198.9% | -0.1022% | 2.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00055 | 165.7% | 0.0904% | -2.2% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00134 | 66.5% | -0.0891% | 2.2% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | -0.00141 | 57.5% | -0.0811% | 2.0% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00173 | 44.9% | -0.0776% | 1.9% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00140 | -53.4% | 0.0748% | -1.8% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00098 | 71.8% | 0.0702% | -1.7% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00104 | 65.6% | -0.0682% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.63 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **2,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
