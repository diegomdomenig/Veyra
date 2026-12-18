# r2_ow67_13d_first_fast__small_act

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, ACTFLAG required.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 52% / 137% |
| rank IC (1 session ahead), mean | 0.0130 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -3.77 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 15.6% |
| cost-model cost a year | 35.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.16 |
| residual Sharpe after momentum and reversal | 0.22 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.17 |
| rank IC x 100 | 1.30 | 0.02 |
| IC t-stat | 3.05 | 0.06 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.50 |
| Sharpe, gross, best-net half-life | 0.21 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.00 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.22** | -0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.21 | 0.22 | -0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.01 | 0.03 | -0.03 | 0.00 | -0.03 | -0.00 | -0.03 | 0.01 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.21 | -0.63% | 1.97% | 15.6% |
| 2 | -0.38 | -0.19 | -3.64% | 1.67% | 13.2% |
| 5 | -0.52 | -0.33 | -4.01% | 1.32% | 10.5% |
| 10 | -0.31 | -0.15 | -2.31% | 1.00% | 7.9% |
| 20 | -0.37 | -0.22 | -2.21% | 0.64% | 5.0% |
| 40 | -0.33 | -0.18 | -1.63% | 0.50% | 3.9% |
| 60 | -0.30 | -0.15 | -1.44% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.30 | 1.31 | 0.97 | 0.61 | 0.44 | 0.35 | 0.41 | 0.50 | 0.82 | 0.64 | 0.68 | 0.34 | 0.32 | 0.46 | 0.71 | 0.54 | 0.56 | 0.55 | 0.40 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.37 | -0.35 | -0.66 | -0.35 | -0.66 | -0.35 | -0.66 |
| 2013 | 0.83 | 1.09 | 0.69 | 1.09 | 0.69 | 1.09 | 0.69 |
| 2014 | 2.55 | -0.30 | -0.79 | -0.30 | -0.79 | -0.30 | -0.79 |
| 2015 | 0.54 | 0.29 | -0.04 | 0.29 | -0.04 | 0.29 | -0.04 |
| 2016 | -0.26 | 0.11 | -0.23 | 0.11 | -0.23 | 0.11 | -0.23 |
| 2017 | 0.72 | 0.25 | -0.05 | 0.25 | -0.05 | 0.25 | -0.05 |
| 2018 | 0.73 | 1.97 | 1.63 | 1.97 | 1.63 | 1.97 | 1.63 |
| 2019 | 0.64 | 0.17 | -0.22 | 0.17 | -0.22 | 0.17 | -0.22 |
| 2020 | 2.47 | -1.59 | -1.78 | -1.59 | -1.78 | -1.59 | -1.78 |
| 2021 | 5.68 | 1.21 | 0.94 | 1.21 | 0.94 | 1.21 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 124% of the gross P&L (52% of the absolute contributions); top 10 names: 137%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.48% against 1.43%).
- Against the market: long side 1.15% a year (Sharpe 0.17), short side 0.26% (Sharpe 0.12; positive = its names lagged the market); long share 81%. Raw: long 4.12%, short -2.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.99% | 0.19 | 0.14 |
| mid | 9% | 0.12% | 0.03 | 0.12 |
| high | 22% | 0.32% | 0.28 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.137% | -79.8% | 868 |
| CUTR@2004-03-31 | CUTR | 0.591% | 41.5% | 338 |
| LXU@2004-01-02 | LXU | 0.527% | 37.0% | 563 |
| AXON@2015-06-11 | AXON | 0.473% | 33.2% | 86 |
| EGRX@2014-02-12 | EGRX | 0.390% | 27.4% | 588 |
| RUTH@2005-08-09 | RUTH | 0.385% | 27.0% | 250 |
| TOH@2007-10-08 |  | 0.385% | 27.0% | 450 |
| VRTU@2007-08-03 |  | -0.365% | -25.6% | 476 |
| JNS@2004-01-02 | JHG | 0.359% | 25.2% | 868 |
| VLCCF@2004-01-02 | VLCCF | 0.337% | 23.6% | 233 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | -52.4% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | -39.0% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.36702 | -11.6% | -4.2585% | -29.9% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | 27.8% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | 26.2% |  |
| 2021-03-05 | PGNY@2019-10-25 | PGNY | 0.42337 | 7.1% | 2.9883% | 21.0% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | 20.3% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27161 | 10.6% | 2.8683% | 20.1% |  |
| 2021-12-02 | RUTH@2005-08-09 | RUTH | 0.29431 | 9.3% | 2.7423% | 19.3% |  |
| 2020-10-08 | JNS@2004-01-02 | JHG | 0.35636 | 7.5% | 2.6898% | 18.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.99 | 0.82 | 1.37 |

## Trials

Trials in this window, every evaluation counted: **54,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
