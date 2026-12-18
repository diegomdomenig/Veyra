# r2_ow67_13d_first_fast__small_act_h3

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; __small_act, H = 3.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.06 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 53% / 166% |
| rank IC (1 session ahead), mean | 0.0166 |
| IC information ratio, annualised | 2.31 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -2.64 |
| annual return, net of 5 bps | -2.59% |
| daily turnover | 13.7% |
| cost-model cost a year | 26.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.23% / 0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.02 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.08 |
| residual Sharpe after momentum and reversal | -0.06 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.07 |
| rank IC x 100 | 1.66 | 0.12 |
| IC t-stat | 3.64 | 0.39 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.25 |
| Sharpe, gross, best-net half-life | -0.08 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.12 |
| best-net half-life | 2 | 60 |
| style R² | 0.01 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **-0.06** | -0.03 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.05 | -0.06 | -0.03 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.00 | 0.02 | -0.03 | -0.00 | -0.03 | -0.00 | -0.03 | 0.04 | 0.00 | -0.00 | -0.00 | -0.01 | 0.01 | 0.01 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.05 | -2.35% | 2.01% | 16.0% |
| 2 | -0.28 | -0.08 | -2.59% | 1.72% | 13.7% |
| 5 | -0.49 | -0.28 | -3.68% | 1.37% | 10.9% |
| 10 | -0.36 | -0.19 | -2.54% | 0.96% | 7.6% |
| 20 | -0.41 | -0.26 | -2.38% | 0.62% | 5.0% |
| 40 | -0.32 | -0.16 | -1.52% | 0.48% | 3.8% |
| 60 | -0.29 | -0.13 | -1.32% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.66 | 1.67 | 0.95 | 0.66 | 0.66 | 0.57 | 0.35 | 0.10 | 0.45 | 0.40 | 1.14 | 0.55 | 0.30 | 0.08 | 0.25 | 0.43 | 0.90 | 0.68 | 0.23 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.20 | -0.56 | -0.20 | -0.56 | -1.20 | -1.50 |
| 2013 | 1.27 | 0.45 | -0.03 | 0.45 | -0.03 | 0.86 | 0.52 |
| 2014 | 3.08 | 0.53 | 0.02 | 0.53 | 0.02 | 0.64 | 0.22 |
| 2015 | 0.87 | -0.38 | -0.84 | -0.38 | -0.84 | -0.43 | -0.67 |
| 2016 | 0.63 | 0.30 | -0.14 | 0.30 | -0.14 | 0.29 | 0.00 |
| 2017 | 0.52 | 0.16 | -0.16 | 0.16 | -0.16 | -0.65 | -0.75 |
| 2018 | 1.06 | 1.05 | 0.72 | 1.05 | 0.72 | 1.76 | 1.47 |
| 2019 | 1.20 | -1.24 | -1.67 | -1.24 | -1.67 | -1.05 | -1.34 |
| 2020 | 1.76 | -2.09 | -2.31 | -2.09 | -2.31 | -1.20 | -1.40 |
| 2021 | 6.49 | 1.62 | 1.26 | 1.62 | 1.26 | 1.45 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 122% of the gross P&L (53% of the absolute contributions); top 10 names: 166%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.26% against -0.28%).
- Against the market: long side -1.10% a year (Sharpe -0.19), short side 0.81% (Sharpe 0.49; positive = its names lagged the market); long share 378%. Raw: long 0.99%, short -1.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -88% | 0.25% | 0.05 | 0.09 |
| mid | 316% | -0.88% | -0.23 | 0.08 |
| high | -128% | 0.36% | 0.41 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.784% | 279.9% | 563 |
| VRTU@2007-08-03 |  | -0.631% | 225.4% | 312 |
| AXON@2015-06-11 | AXON | 0.597% | -213.3% | 57 |
| CUTR@2004-03-31 | CUTR | 0.414% | -147.7% | 218 |
| WMS@2014-07-25 | WMS | -0.325% | 116.2% | 367 |
| WGO@2004-01-02 | WGO | 0.275% | -98.1% | 476 |
| GLNG@2004-01-02 | GLNG | -0.265% | 94.7% | 563 |
| TNC@2004-01-02 | TNC | 0.260% | -92.7% | 563 |
| ABER@2004-01-02 |  | -0.258% | 92.1% | 333 |
| VLCCF@2004-01-02 | VLCCF | 0.255% | -90.9% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 266.7% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | 198.7% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | -133.4% |  |
| 2021-03-05 | PGNY@2019-10-25 | PGNY | 0.42337 | 7.1% | 2.9883% | -106.9% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | -103.6% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27161 | 10.6% | 2.8683% | -102.6% |  |
| 2017-08-09 | WMS@2014-07-25 | WMS | 0.35429 | -7.8% | -2.7556% | 98.6% |  |
| 2021-12-02 | RUTH@2005-08-09 | RUTH | 0.29431 | 9.3% | 2.7423% | -98.1% |  |
| 2014-05-09 | VLCCF@2004-01-02 | VLCCF | 0.29252 | 7.8% | 2.2953% | -82.1% |  |
| 2018-02-01 | CATM@2007-12-11 | CATM | 0.29450 | 7.8% | 2.2876% | -81.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.14 | 1.10 | 1.54 |

## Trials

Trials in this window, every evaluation counted: **54,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
