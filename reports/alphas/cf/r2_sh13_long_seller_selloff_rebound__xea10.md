# r2_sh13_long_seller_selloff_rebound__xea10

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, names with an earnings release on t-9 .. t out (window plateau).

Family SH, catalogue idea SH13; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.34 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.19 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 491% / 16% / 19% |
| rank IC (1 session ahead), mean | -0.0055 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.57 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.07% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 1.13 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.03 | 0.94 |
| residual Sharpe after momentum and reversal | 0.34 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 1.04 |
| rank IC x 100 | -0.55 | 0.42 |
| IC t-stat | -1.50 | 1.43 |
| P&L t-stat, gross, unsmoothed | 0.05 | 1.61 |
| Sharpe, gross, best-net half-life | 0.23 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.36 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.34** | 0.01 | 0.49 | 0.56 |
| unsmoothed (h0) | 0.03 | -0.13 | 0.04 | 0.50 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.19 | 0.09 | -0.03 | 0.31 | -0.38 | -0.32 | 0.17 | -0.32 | -0.11 | -0.04 | -0.24 | -0.12 | 0.11 | 0.36 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.33 | 0.03 | -10.28% | 10.14% | 80.4% |
| 2 | -1.57 | 0.36 | -4.19% | 4.91% | 39.0% |
| 5 | -0.98 | 0.15 | -2.39% | 2.50% | 19.8% |
| 10 | -0.62 | 0.22 | -1.48% | 1.76% | 14.0% |
| 20 | -0.41 | 0.23 | -1.00% | 1.32% | 10.5% |
| 40 | -0.44 | 0.06 | -1.13% | 1.05% | 8.3% |
| 60 | -0.45 | 0.01 | -1.18% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.55 | -0.70 | -0.38 | -0.58 | -0.55 | -0.06 | -0.12 | 0.16 | -0.40 | -0.14 | 0.23 | -0.24 | -0.65 | -0.89 | -0.07 | 0.44 | 0.77 | 0.32 | 0.12 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.12 | 0.20 | -1.48 | -0.56 | -3.67 | 0.09 | -0.48 |
| 2023 | 0.02 | 0.62 | -1.76 | 0.75 | -2.96 | 0.43 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: 491% of the gross P&L (16% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.49% against 0.97%).
- Against the market: long side 3.28% a year (Sharpe 1.24), short side -2.29% (Sharpe -1.75; positive = its names lagged the market); long share 330%. Raw: long 4.18%, short -3.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.50% | 0.38 | 0.34 |
| mid | 74% | 0.72% | 0.51 | 0.33 |
| high | -26% | -0.25% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.329% | 33.8% | 453 |
| PRVB@2018-07-24 |  | 0.232% | 23.9% | 72 |
| SI@2019-11-07 | SI | -0.222% | -22.9% | 290 |
| RXDX@2021-03-12 |  | 0.201% | 20.7% | 162 |
| KOD@2018-10-04 | KOD | -0.171% | -17.6% | 40 |
| YNDX@2011-05-24 |  | -0.167% | -17.1% | 40 |
| VTYX@2021-10-21 | VTYX | -0.160% | -16.5% | 201 |
| AERI@2013-10-25 |  | 0.155% | 15.9% | 206 |
| CVNA@2017-04-28 | CVNA | -0.149% | -15.3% | 430 |
| DOMO@2018-06-29 | DOMO | 0.139% | 14.3% | 453 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00234 | 268.1% | 0.6286% | 32.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00182 | 259.7% | 0.4731% | 24.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00180 | 165.7% | 0.2977% | 15.4% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00430 | 57.7% | 0.2478% | 12.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00303 | -80.4% | -0.2439% | -12.6% | yes |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00387 | -55.0% | -0.2126% | -11.0% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00382 | 52.2% | 0.1997% | 10.3% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | 0.00712 | -27.1% | -0.1932% | -10.0% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00452 | -42.2% | -0.1906% | -9.9% |  |
| 2022-05-12 | CVNA@2017-04-28 | CVNA | 0.00578 | 24.7% | 0.1427% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 4618% of the gross P&L (20% of the absolute contributions); top 10 names: -411%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.08% against 0.10%).
- Against the market: long side 2.34% a year (Sharpe 0.64), short side -2.23% (Sharpe -1.17; positive = its names lagged the market); long share 2172%. Raw: long 3.26%, short -3.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 329% | 0.33% | 0.23 | 0.34 |
| mid | 70% | 0.07% | 0.05 | 0.33 |
| high | -299% | -0.30% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.313% | 307.9% | 146 |
| YNDX@2011-05-24 |  | -0.275% | -270.2% | 40 |
| VRX@2004-01-02 | BHC | -0.228% | -223.9% | 405 |
| YMAB@2018-09-21 | YMAB | -0.222% | -218.8% | 180 |
| AFRM@2021-01-13 | AFRM | -0.218% | -214.4% | 417 |
| FLNC@2021-10-28 | FLNC | 0.214% | 210.6% | 248 |
| OMI@2004-01-02 | OMI | 0.195% | 191.4% | 421 |
| U@2020-09-18 | U | -0.191% | -187.6% | 421 |
| BILL@2019-12-12 | BILL | -0.186% | -183.4% | 421 |
| CARG@2017-10-12 | CARG | 0.180% | 177.1% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00723 | 57.7% | 0.4169% | 206.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00225 | 165.7% | 0.3724% | 184.2% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00612 | -59.6% | -0.3644% | -180.3% |  |
| 2023-08-09 | UPST@2020-12-16 | UPST | 0.00932 | -34.2% | -0.3192% | -157.9% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00528 | -55.0% | -0.2903% | -143.6% |  |
| 2022-05-11 | KRNT@2015-04-02 | KRNT | 0.00822 | -33.3% | -0.2736% | -135.4% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | 0.00954 | -27.1% | -0.2589% | -128.1% |  |
| 2023-05-05 | OMI@2004-01-02 | OMI | 0.00686 | 37.5% | 0.2571% | 127.2% |  |
| 2022-05-11 | U@2020-09-18 | U | 0.00693 | -37.0% | -0.2567% | -127.0% |  |
| 2022-02-25 | CARG@2017-10-12 | CARG | 0.00547 | 44.0% | 0.2405% | 119.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | -0.44 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **3,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
