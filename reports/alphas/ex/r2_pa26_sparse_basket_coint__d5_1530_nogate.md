# r2_pa26_sparse_basket_coint__d5_1530_nogate

__d5_1530 on every fitted basket (no ADF or half-life gate).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.57** |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.95 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.69 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 1.03% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.57 | 1.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.57 | 1.45 |
| residual Sharpe after momentum and reversal | 1.47 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.54 |
| rank IC x 100 | 0.35 | 0.34 |
| IC t-stat | 3.27 | 3.05 |
| P&L t-stat, gross, unsmoothed | 3.95 | 3.77 |
| Sharpe, gross, best-net half-life | 1.03 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.57 | **1.47** | 0.01 | 0.48 | 0.56 |
| unsmoothed (h0) | 1.57 | 1.47 | 0.01 | 0.48 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.34 | -0.03 | -0.11 | 0.09 | 0.23 | -0.39 | -0.51 | -0.07 | -0.35 | 0.18 | 0.28 | 0.19 | 0.21 | -0.06 | 0.57 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 1.57 | -4.03% | 7.53% | 59.7% |
| 2 | -0.54 | 1.41 | -1.24% | 4.25% | 33.7% |
| 5 | -0.12 | 1.35 | -0.26% | 3.06% | 24.3% |
| 10 | 0.11 | 1.26 | 0.25% | 2.33% | 18.5% |
| 20 | 0.18 | 1.03 | 0.42% | 1.72% | 13.7% |
| 40 | 0.11 | 0.73 | 0.28% | 1.29% | 10.3% |
| 60 | 0.06 | 0.57 | 0.16% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | -0.03 | 0.01 | 0.03 | 0.02 | -0.01 | -0.03 | -0.01 | -0.01 | 0.01 | 0.03 | 0.05 | 0.02 | 0.03 | 0.00 | -0.01 | 0.02 | -0.11 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 3.11 | -3.28 | 3.11 | -3.28 | 2.82 | 1.77 |
| 2013 | 0.32 | 2.13 | -5.86 | 2.13 | -5.86 | 1.45 | -0.11 |
| 2014 | 0.44 | 1.97 | -3.58 | 1.97 | -3.58 | 0.80 | -0.36 |
| 2015 | 0.59 | 2.42 | -3.71 | 2.42 | -3.71 | -0.84 | -1.99 |
| 2016 | 0.27 | 2.27 | -3.07 | 2.27 | -3.07 | 2.41 | 1.22 |
| 2017 | 0.54 | 3.30 | -4.93 | 3.30 | -4.93 | 0.29 | -1.08 |
| 2018 | 0.48 | 3.51 | -2.37 | 3.51 | -2.37 | -0.61 | -1.88 |
| 2019 | -0.05 | 0.57 | -5.34 | 0.57 | -5.34 | 0.66 | -0.40 |
| 2020 | 0.55 | 1.93 | 0.61 | 1.93 | 0.61 | 1.56 | 1.15 |
| 2021 | -0.10 | 0.80 | -1.88 | 0.80 | -1.88 | 1.66 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.57

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 3.72% against 3.74%).
- Against the market: long side 1.94% a year (Sharpe 1.39), short side 1.81% (Sharpe 1.55; positive = its names lagged the market); long share 52%. Raw: long 9.82%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.49% | 1.47 | 0.31 |
| mid | 32% | 1.19% | 1.09 | 0.34 |
| high | 29% | 1.07% | 1.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.033% | -0.9% | 1241 |
| GIII@2004-01-02 | GIII | 0.032% | 0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.031% | 0.8% | 2420 |
| MGNX@2013-10-10 | MGNX | 0.030% | 0.8% | 1352 |
| WYNw@2006-07-19 | TNL | 0.029% | 0.8% | 2491 |
| VRX@2004-01-02 | BHC | 0.029% | 0.8% | 2313 |
| MTW@2004-01-02 | MTW | 0.028% | 0.7% | 2282 |
| ARWR@2004-09-03 | ARWR | -0.028% | -0.7% | 1362 |
| W@2014-10-02 | W | -0.028% | -0.7% | 1509 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.7% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 230.9% | 0.2491% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.2002% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00104 | 146.0% | 0.1521% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1430% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00060 | 193.5% | 0.1160% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00114 | 99.8% | 0.1139% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1132% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1057% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1056% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00103 | 95.2% | -0.0981% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.18 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **60,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
