# r2_nw7_large_move_no_news_reversal__up_listonly_hold42

__up_hold42 on LIST-only up moves (a movers-list or 6+ ticker article and no other coverage: variant b).

Family NW, catalogue idea NW7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.52** |
| Sharpe, gross, unsmoothed | -0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.61 / -0.76 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.53 / -0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 21% / 48% |
| rank IC (1 session ahead), mean | -0.0103 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -1.79 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0207 / -2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.23 |
| Sharpe, net, traded one session later | 1.23 |
| Sharpe, net of the cost model ($100M) | 0.77 |
| annual return, net of 5 bps | 2.94% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 3.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.52 | 1.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.68 | -0.10 |
| residual Sharpe after momentum and reversal | 1.61 | 1.60 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.32 |
| rank IC x 100 | -1.03 | -0.15 |
| IC t-stat | -1.79 | -0.48 |
| P&L t-stat, gross, unsmoothed | -0.95 | -0.15 |
| Sharpe, gross, best-net half-life | 1.52 | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.23 | 1.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.52 | **1.61** | -0.10 | -0.03 | 0.04 |
| unsmoothed (h0) | -0.68 | -0.76 | -0.01 | 0.25 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.04 | -0.24 | -0.02 | -0.01 | -0.14 | -0.20 | -0.00 | 0.04 | -0.03 | -0.03 | -0.03 | 0.22 | -0.01 | -0.09 | 0.18 | 1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.68 | -4.25% | 1.39% | 11.0% |
| 2 | -0.69 | -0.39 | -2.53% | 0.85% | 6.8% |
| 5 | -0.30 | -0.02 | -1.05% | 0.73% | 5.8% |
| 10 | 0.10 | 0.38 | 0.31% | 0.64% | 5.1% |
| 20 | 0.44 | 0.72 | 1.28% | 0.55% | 4.4% |
| 40 | 0.97 | 1.26 | 2.46% | 0.48% | 3.8% |
| 60 | 1.23 | 1.52 | 2.94% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.03 | -1.02 | -0.93 | -0.83 | -0.84 | -0.90 | -1.05 | -0.97 | -0.92 | -0.88 | -0.94 | -0.72 | -0.70 | -0.67 | -0.74 | -0.81 | -1.09 | -0.91 | -0.97 | -1.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.63 | 2.62 | 2.33 | -0.24 | -0.58 | 2.62 | 2.33 |
| 2023 | -0.41 | 0.32 | 0.03 | -1.26 | -1.80 | 0.32 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.52

- Top 1% of name-days: -6% of the gross P&L (21% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 3.57% against 3.64%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 3.67% (Sharpe 1.08; positive = its names lagged the market); long share -0%. Raw: long 0.88%, short 2.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.80% | 0.55 | 0.33 |
| mid | 91% | 3.32% | 2.28 | 0.35 |
| high | -13% | -0.48% | -0.34 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.491% | -13.5% | 501 |
| MOTV@2021-02-01 | FRGE | 0.436% | 12.0% | 64 |
| NINE@2018-01-19 | NINE | 0.411% | 11.3% | 81 |
| SIGA@2004-01-02 | SIGA | 0.327% | 9.0% | 274 |
| INDO@2019-12-19 | INDO | 0.310% | 8.5% | 169 |
| REV@2004-01-02 |  | 0.291% | 8.0% | 42 |
| DMYI@2021-01-04 | IONQ | -0.280% | -7.7% | 418 |
| ARQT@2020-01-31 | ARQT | 0.261% | 7.2% | 251 |
| EBIX@2004-01-02 | EBIX | 0.245% | 6.7% | 482 |
| STPK@2020-10-08 | STEM | 0.221% | 6.1% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00252 | 109.2% | -0.2754% | -3.8% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00410 | 57.7% | -0.2366% | -3.3% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00343 | 57.7% | -0.1978% | -2.7% |  |
| 2023-01-23 | CPRX@2006-11-08 | CPRX | -0.00679 | -29.0% | 0.1970% | 2.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00091 | 198.9% | 0.1800% | 2.5% |  |
| 2022-05-16 | INDO@2019-12-19 | INDO | -0.00652 | 27.1% | -0.1767% | -2.4% |  |
| 2023-02-03 | TWOU@2014-03-28 | TWOU | -0.00595 | 29.7% | -0.1764% | -2.4% |  |
| 2022-06-09 | MOTV@2021-02-01 | FRGE | -0.00672 | -25.2% | 0.1694% | 2.3% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.00856 | 19.7% | -0.1683% | -2.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00064 | 259.7% | 0.1664% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.68

- Top 1% of name-days: 186% of the gross P&L (36% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe -0.70 (return a year -2.60% against -2.61%).
- Against the market: long side -1.05% a year (Sharpe -0.37), short side -1.52% (Sharpe -0.31; positive = its names lagged the market); long share 41%. Raw: long 1.02%, short -3.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | -2.05% | -0.90 | 0.32 |
| mid | -8% | 0.21% | 0.09 | 0.33 |
| high | 30% | -0.77% | -0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DMYI@2021-01-04 | IONQ | -0.627% | 24.0% | 418 |
| BAND@2017-11-10 | BAND | -0.527% | 20.1% | 492 |
| APPY@2007-08-28 | RIOT | -0.400% | 15.3% | 419 |
| LMND@2020-07-02 | LMND | 0.342% | -13.1% | 492 |
| RCL@2004-01-02 | RCL | -0.331% | 12.7% | 492 |
| MOTV@2021-02-01 | FRGE | 0.309% | -11.8% | 64 |
| MRVI@2020-11-20 | MRVI | 0.306% | -11.7% | 492 |
| TWST@2018-10-31 | TWST | -0.296% | 11.3% | 492 |
| RAD@2004-01-02 | RAD | 0.291% | -11.1% | 231 |
| VTYX@2021-10-21 | VTYX | -0.290% | 11.1% | 221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00657 | 82.5% | -0.5425% | 10.4% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00927 | 57.7% | -0.5349% | 10.3% |  |
| 2023-08-25 | DOMO@2018-06-29 | DOMO | -0.01227 | -35.8% | 0.4392% | -8.5% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.01002 | -42.5% | 0.4262% | -8.2% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | -0.00981 | 41.6% | -0.4085% | 7.9% |  |
| 2022-07-13 | ATRA@2014-10-16 | ATRA | -0.00710 | -55.1% | 0.3909% | -7.5% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00776 | 49.4% | -0.3832% | 7.4% |  |
| 2023-08-23 | APLS@2017-11-09 | APLS | -0.01229 | 30.2% | -0.3708% | 7.1% |  |
| 2023-01-23 | CPRX@2006-11-08 | CPRX | -0.01232 | -29.0% | 0.3577% | -6.9% |  |
| 2022-07-28 | VRX@2004-01-02 | BHC | -0.00857 | -41.2% | 0.3537% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.40 | -0.85 | -0.55 |

## Trials

Trials in this window, every evaluation counted: **4,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
