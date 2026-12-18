# r2_ow67_13d_first_fast__small_act_h1

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; __small_act, H = 1.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.31 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.30 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 51% / 131% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -3.45 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 13.6% |
| cost-model cost a year | 28.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.16 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.15 | -0.18 |
| residual Sharpe after momentum and reversal | 0.31 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.17 |
| rank IC x 100 | 0.57 | -0.26 |
| IC t-stat | 0.99 | -0.50 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.61 |
| Sharpe, gross, best-net half-life | 0.29 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.02 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.29 | **0.31** | -0.04 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.14 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.03 | 0.03 | -0.03 | -0.00 | -0.04 | 0.01 | -0.04 | 0.01 | 0.02 | -0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.15 | -2.51% | 2.02% | 16.0% |
| 2 | -0.01 | 0.29 | -0.05% | 1.72% | 13.6% |
| 5 | -0.35 | -0.18 | -3.28% | 1.42% | 11.3% |
| 10 | -0.37 | -0.20 | -2.62% | 1.01% | 8.0% |
| 20 | -0.34 | -0.18 | -1.88% | 0.64% | 5.1% |
| 40 | -0.26 | -0.10 | -1.18% | 0.46% | 3.7% |
| 60 | -0.24 | -0.08 | -1.06% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 2.14 | 1.55 | 0.45 | 0.16 | 1.04 | 0.49 | 0.08 | 0.26 | -0.65 | 0.86 | 0.73 | 1.17 | 0.10 | 0.59 | 0.56 | 0.23 | 0.75 | 1.13 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.23 | -1.23 | -1.53 | -0.36 | -0.76 | -1.23 | -1.53 |
| 2013 | 0.22 | 1.17 | 0.75 | -0.15 | -0.86 | 1.17 | 0.75 |
| 2014 | 0.78 | -0.21 | -0.72 | 0.07 | -0.73 | -0.21 | -0.72 |
| 2015 | 0.37 | 0.06 | -0.28 | -0.64 | -1.28 | 0.06 | -0.28 |
| 2016 | 0.20 | 0.27 | -0.05 | -0.90 | -1.69 | 0.27 | -0.05 |
| 2017 | -0.81 | 0.83 | 0.57 | 0.83 | 0.24 | 0.83 | 0.57 |
| 2018 | -0.24 | 2.08 | 1.78 | 0.73 | 0.15 | 2.08 | 1.78 |
| 2019 | 1.01 | -0.87 | -1.16 | -2.39 | -3.11 | -0.87 | -1.16 |
| 2020 | 0.81 | -1.19 | -1.41 | -0.70 | -1.47 | -1.19 | -1.41 |
| 2021 | 4.99 | 1.53 | 1.24 | 0.73 | 0.10 | 1.53 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.29

- Top 1% of name-days: 116% of the gross P&L (51% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.80% against 1.75%).
- Against the market: long side 1.45% a year (Sharpe 0.24), short side 0.28% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 4.44%, short -2.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.56% | 0.12 | 0.14 |
| mid | 43% | 0.75% | 0.19 | 0.12 |
| high | 25% | 0.44% | 0.40 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.650% | -37.1% | 870 |
| CUTR@2004-03-31 | CUTR | 0.591% | 33.7% | 335 |
| AXON@2015-06-11 | AXON | 0.473% | 27.0% | 86 |
| TNC@2004-01-02 | TNC | 0.385% | 22.0% | 870 |
| TOH@2007-10-08 |  | 0.380% | 21.7% | 452 |
| EGRX@2014-02-12 | EGRX | 0.380% | 21.7% | 588 |
| RUTH@2005-08-09 | RUTH | 0.379% | 21.7% | 250 |
| LXU@2004-01-02 | LXU | 0.370% | 21.1% | 565 |
| VRTU@2007-08-03 |  | -0.364% | -20.8% | 476 |
| JNS@2004-01-02 | JHG | 0.359% | 20.5% | 870 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35792 | -15.5% | -5.5565% | -31.8% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.19735 | -21.2% | -4.1786% | -23.9% |  |
| 2021-03-05 | PGNY@2019-10-25 | PGNY | 0.42350 | 7.1% | 2.9893% | 17.1% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27121 | 10.6% | 2.8642% | 16.4% |  |
| 2021-12-02 | RUTH@2005-08-09 | RUTH | 0.29414 | 9.3% | 2.7406% | 15.7% |  |
| 2020-10-08 | JNS@2004-01-02 | JHG | 0.35640 | 7.5% | 2.6901% | 15.4% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.16727 | 15.5% | 2.5858% | 14.8% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.21223 | -11.6% | -2.4625% | -14.1% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.16818 | 14.6% | 2.4507% | 14.0% |  |
| 2019-06-18 | GCP@2016-02-04 | GCP | 0.17437 | -13.2% | -2.3060% | -13.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -35% of the gross P&L (54% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.45% against -0.47%).
- Against the market: long side -0.67% a year (Sharpe -0.21), short side 0.20% (Sharpe 0.20; positive = its names lagged the market); long share 142%. Raw: long 1.02%, short -1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -0.45% | -0.16 | 0.03 |
| mid | 15% | -0.07% | -0.04 | 0.03 |
| high | -11% | 0.05% | 0.10 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WMS@2014-07-25 | WMS | -0.276% | 58.5% | 134 |
| CATM@2007-12-11 |  | 0.218% | -46.3% | 196 |
| CAS@2004-01-02 | CAS | 0.217% | -46.0% | 58 |
| PGNY@2019-10-25 | PGNY | -0.211% | 44.7% | 20 |
| AXON@2015-06-11 | AXON | 0.209% | -44.3% | 22 |
| HZNw@2015-06-23 | HZN | -0.199% | 42.2% | 39 |
| VRNT@2004-01-02 | VRNT | 0.199% | -42.1% | 204 |
| LXU@2004-01-02 | LXU | -0.197% | 41.8% | 135 |
| RES@2004-01-02 | RES | -0.194% | 41.0% | 168 |
| WGO@2004-01-02 | WGO | 0.179% | -37.9% | 173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | -61.4% |  |
| 2017-08-09 | WMS@2014-07-25 | WMS | 0.35429 | -7.8% | -2.7556% | 58.4% |  |
| 2018-02-01 | CATM@2007-12-11 | CATM | 0.29450 | 7.8% | 2.2876% | -48.5% |  |
| 2020-03-26 | WGO@2004-01-02 | WGO | 0.34653 | 6.4% | 2.2318% | -47.3% |  |
| 2021-03-04 | PGNY@2019-10-25 | PGNY | 0.42143 | -5.0% | -2.0884% | 44.3% |  |
| 2017-09-18 | AXON@2015-06-11 | AXON | 0.28890 | 7.2% | 2.0848% | -44.2% |  |
| 2020-05-20 | VRNT@2004-01-02 | VRNT | 0.42080 | 4.8% | 2.0098% | -42.6% |  |
| 2018-02-05 | HZNw@2015-06-23 | HZN | 0.23160 | -8.6% | -1.9814% | 42.0% |  |
| 2019-08-09 | RES@2004-01-02 | RES | 0.38097 | -5.1% | -1.9489% | 41.3% |  |
| 2021-06-01 | CUTR@2004-03-31 | CUTR | 0.27190 | 6.5% | 1.7569% | -37.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.45 | 1.32 |

## Trials

Trials in this window, every evaluation counted: **54,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
