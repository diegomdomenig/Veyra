# r2_ps14_liq_matched_horizon_rev__slow21_z3

-Z_3 to t-1 only in the slowest third of slow built on 21-session turnover and volatility.

Family PS, catalogue idea PS14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.10** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.89 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.12 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 13% / -27% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.34% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.54% / 0.18% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.13 | 0.48 |
| residual Sharpe after momentum and reversal | 1.89 | 1.93 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 1.41 |
| rank IC x 100 | -0.15 | -0.03 |
| IC t-stat | -0.97 | -0.19 |
| P&L t-stat, gross, unsmoothed | -0.18 | 0.72 |
| Sharpe, gross, best-net half-life | 1.10 | 1.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.10 | **1.89** | -0.33 | 0.17 | 0.59 |
| unsmoothed (h0) | -0.13 | -0.38 | 0.03 | 0.41 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.30 | -0.10 | -0.10 | 0.06 | 0.27 | -0.64 | -0.30 | -0.09 | -0.34 | 0.18 | 0.14 | 0.00 | 0.07 | -0.08 | 0.60 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.69 | -0.13 | -11.14% | 10.59% | 84.0% |
| 2 | -2.27 | 0.12 | -5.76% | 5.81% | 46.1% |
| 5 | -1.24 | 0.35 | -3.19% | 3.84% | 30.5% |
| 10 | -0.55 | 0.62 | -1.38% | 2.69% | 21.4% |
| 20 | 0.00 | 0.86 | 0.01% | 1.87% | 14.9% |
| 40 | 0.39 | 1.03 | 0.96% | 1.34% | 10.6% |
| 60 | 0.54 | 1.10 | 1.34% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.05 | -0.09 | 0.15 | 0.22 | 0.09 | -0.10 | -0.04 | -0.03 | 0.11 | -0.07 | -0.06 | 0.02 | 0.19 | 0.18 | -0.00 | -0.15 | 0.01 | 0.14 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.18 | 1.53 | 1.00 | -0.37 | -4.69 | 1.53 | 1.00 |
| 2023 | -0.11 | 0.63 | 0.05 | 0.14 | -4.69 | 0.63 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.10

- Top 1% of name-days: 102% of the gross P&L (13% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.76% against 2.71%).
- Against the market: long side 2.54% a year (Sharpe 0.76), short side 0.18% (Sharpe 0.04; positive = its names lagged the market); long share 94%. Raw: long 3.47%, short -0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.25% | 0.90 | 0.38 |
| mid | 23% | 0.62% | 0.62 | 0.28 |
| high | 31% | 0.84% | 0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FARO@2004-01-02 | FARO | -0.124% | -4.6% | 501 |
| LNTH@2015-06-25 | LNTH | -0.100% | -3.7% | 501 |
| XM@2021-01-28 |  | -0.097% | -3.6% | 336 |
| BANF@2004-01-05 | BANF | -0.092% | -3.4% | 501 |
| EDR@2021-04-29 | EDR | -0.088% | -3.2% | 418 |
| UBNT@2011-10-14 | UI | -0.086% | -3.2% | 501 |
| CNS@2004-08-13 | CNS | 0.082% | 3.0% | 501 |
| MLAB@2004-01-02 | MLAB | -0.081% | -3.0% | 501 |
| RMBS@2004-01-02 | RMBS | -0.079% | -2.9% | 501 |
| FYBR@2021-05-04 | FYBR | -0.077% | -2.8% | 418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-09 | FYBR@2021-05-04 | FYBR | 0.02230 | -5.6% | -0.1258% | -2.3% |  |
| 2022-05-05 | EDR@2021-04-29 | EDR | 0.01400 | -8.4% | -0.1174% | -2.2% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00349 | -32.8% | -0.1146% | -2.1% |  |
| 2022-05-10 | FYBR@2021-05-04 | FYBR | 0.01923 | -5.6% | -0.1077% | -2.0% |  |
| 2022-05-05 | FYBR@2021-05-04 | FYBR | 0.02241 | -4.5% | -0.1004% | -1.9% |  |
| 2023-11-08 | BPA@2004-01-02 | ANIP | -0.00653 | -14.6% | 0.0957% | 1.8% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00177 | 53.7% | 0.0951% | 1.8% |  |
| 2022-12-19 | CERE@2020-10-28 | CERE | 0.00409 | 22.3% | 0.0913% | 1.7% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00269 | -33.5% | 0.0900% | 1.7% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00124 | 71.8% | -0.0891% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: -42% of the gross P&L (9% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.31% against -0.30%).
- Against the market: long side 0.53% a year (Sharpe 0.13), short side -0.82% (Sharpe -0.18; positive = its names lagged the market); long share -182%. Raw: long 1.46%, short -1.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.05% | -0.04 | 0.39 |
| mid | -131% | 0.39% | 0.34 | 0.27 |
| high | 215% | -0.64% | -0.52 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LASR@2018-04-26 | LASR | -0.141% | 47.1% | 83 |
| FFIN@2004-01-02 | FFIN | 0.140% | -46.9% | 459 |
| SNV@2004-01-02 | SNV | -0.126% | 42.3% | 315 |
| CBSH@2004-01-02 | CBSH | 0.122% | -40.9% | 475 |
| SPSC@2010-04-22 | SPSC | 0.111% | -36.9% | 355 |
| WBS@2004-01-02 | WBS | -0.110% | 36.6% | 351 |
| WOW@2017-05-25 | WOW | 0.106% | -35.3% | 67 |
| CADE@2017-04-13 | CADE | 0.106% | -35.3% | 347 |
| DIOD@2004-01-02 | DIOD | -0.103% | 34.5% | 346 |
| BLK@2004-01-02 | BLK | -0.103% | 34.4% | 496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00298 | -56.9% | 0.1694% | -28.5% |  |
| 2023-03-01 | EYE@2017-10-26 | EYE | 0.00364 | -39.1% | -0.1424% | 23.9% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00292 | 44.7% | 0.1304% | -21.9% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00362 | -33.5% | 0.1212% | -20.4% |  |
| 2023-05-05 | LASR@2018-04-26 | LASR | -0.00297 | 38.1% | -0.1131% | 19.0% |  |
| 2022-02-23 | GSAH@2018-07-30 | VRT | 0.00269 | -36.7% | -0.0990% | 16.6% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00297 | -32.8% | -0.0976% | 16.4% |  |
| 2023-02-22 | ZIP@2021-05-26 | ZIP | -0.00413 | -22.6% | 0.0934% | -15.7% |  |
| 2023-08-10 | ALRM@2015-06-26 | ALRM | 0.00386 | 24.1% | 0.0929% | -15.6% |  |
| 2022-11-04 | PRLB@2012-02-24 | PRLB | 0.00292 | -31.1% | -0.0907% | 15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.15 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **2,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
