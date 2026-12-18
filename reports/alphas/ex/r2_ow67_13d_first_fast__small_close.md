# r2_ow67_13d_first_fast__small_close

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, close clock.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 285% / 53% / 78% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -5.58 |
| annual return, net of 5 bps | -2.70% |
| daily turnover | 27.1% |
| cost-model cost a year | 64.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.18 |
| residual Sharpe after momentum and reversal | 0.14 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.18 |
| rank IC x 100 | 0.40 | -0.06 |
| IC t-stat | 1.32 | -0.29 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.54 |
| Sharpe, gross, best-net half-life | 0.10 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.14** | -0.04 | -0.07 | 0.00 |
| unsmoothed (h0) | 0.10 | 0.14 | -0.04 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.01 | 0.01 | 0.01 | -0.01 | -0.03 | 0.01 | -0.02 | 0.01 | 0.02 | -0.01 | -0.02 | -0.03 | 0.01 | 0.01 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.10 | -2.70% | 3.41% | 27.1% |
| 2 | -0.62 | -0.32 | -5.48% | 2.45% | 19.4% |
| 5 | -0.74 | -0.51 | -6.14% | 1.65% | 13.1% |
| 10 | -0.76 | -0.56 | -4.89% | 1.03% | 8.2% |
| 20 | -0.64 | -0.45 | -3.12% | 0.67% | 5.3% |
| 40 | -0.53 | -0.35 | -2.31% | 0.53% | 4.2% |
| 60 | -0.49 | -0.31 | -2.05% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.67 | 0.47 | 0.35 | 0.19 | 0.25 | 0.01 | 0.52 | 0.60 | 0.48 | 0.43 | 0.68 | 0.67 | 0.76 | 1.01 | 0.93 | 0.74 | 0.91 | 0.98 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -1.71 | -2.13 | -1.71 | -2.13 | -1.71 | -2.13 |
| 2013 | -0.10 | 1.03 | 0.50 | 1.03 | 0.50 | 1.03 | 0.50 |
| 2014 | 1.10 | -0.95 | -1.54 | -0.95 | -1.54 | -0.95 | -1.54 |
| 2015 | 0.50 | 1.22 | 0.72 | 1.22 | 0.72 | 1.22 | 0.72 |
| 2016 | 0.18 | 0.42 | -0.10 | 0.42 | -0.10 | 0.42 | -0.10 |
| 2017 | -0.04 | 0.50 | 0.07 | 0.50 | 0.07 | 0.50 | 0.07 |
| 2018 | -1.06 | 1.79 | 1.24 | 1.79 | 1.24 | 1.79 | 1.24 |
| 2019 | 0.32 | -0.39 | -0.96 | -0.39 | -0.96 | -0.39 | -0.96 |
| 2020 | 0.39 | -1.17 | -1.42 | -1.17 | -1.42 | -1.17 | -1.42 |
| 2021 | 3.25 | 0.71 | 0.35 | 0.71 | 0.35 | 0.71 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 285% of the gross P&L (53% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.91% against 0.85%).
- Against the market: long side 0.89% a year (Sharpe 0.11), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 6.26%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.34% | -0.05 | 0.25 |
| mid | 112% | 0.96% | 0.18 | 0.19 |
| high | 28% | 0.24% | 0.15 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.106% | -129.5% | 1442 |
| TOH@2007-10-08 |  | 0.672% | 78.8% | 777 |
| LXU@2004-01-02 | LXU | 0.599% | 70.1% | 931 |
| CUTR@2004-03-31 | CUTR | 0.598% | 70.1% | 568 |
| GORO@2010-08-30 | GORO | -0.567% | -66.4% | 275 |
| CRSP@2016-10-19 | CRSP | 0.490% | 57.4% | 540 |
| KNL@2004-12-14 |  | 0.451% | 52.9% | 1376 |
| GEF@2004-01-02 | GEF | -0.447% | -52.4% | 1442 |
| MGLN@2004-01-06 | MGLN | -0.432% | -50.7% | 1442 |
| HTWR@2009-02-25 |  | 0.406% | 47.6% | 660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | -87.5% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | 65.6% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | -65.2% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.36702 | -11.6% | -4.2585% | -50.0% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | 46.4% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.17424 | -20.1% | -3.4966% | -41.0% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | 0.40349 | 8.3% | 3.3429% | 39.2% |  |
| 2017-04-25 | STRP@2013-08-01 | STRP | 0.20374 | 16.3% | 3.3200% | 38.9% |  |
| 2013-04-17 | GORO@2010-08-30 | GORO | 0.28143 | -11.1% | -3.1205% | -36.6% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | 34.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.07 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **54,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
