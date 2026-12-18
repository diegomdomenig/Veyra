# r2_fs77_cfo_reclass_up__q_t10

Interim periods, threshold 0.1% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.65 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.64 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 39% / 63% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.71 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.44 | 0.57 |
| residual Sharpe after momentum and reversal | 0.65 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.70 |
| rank IC x 100 | 0.03 | 0.11 |
| IC t-stat | 0.19 | 0.78 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.88 |
| Sharpe, gross, best-net half-life | 0.66 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.52 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.65** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.43 | -0.03 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.04 | -0.06 | 0.03 | 0.02 | -0.01 | -0.03 | -0.02 | 0.01 | 0.05 | 0.03 | 0.08 | -0.01 | -0.04 | 0.02 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.44 | 0.44% | 0.41% | 3.2% |
| 2 | 0.23 | 0.47 | 0.56% | 0.35% | 2.8% |
| 5 | 0.25 | 0.48 | 0.61% | 0.33% | 2.6% |
| 10 | 0.31 | 0.54 | 0.76% | 0.32% | 2.5% |
| 20 | 0.37 | 0.59 | 0.87% | 0.31% | 2.5% |
| 40 | 0.43 | 0.66 | 1.00% | 0.30% | 2.4% |
| 60 | 0.39 | 0.63 | 0.90% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.05 | 0.05 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.11 | 0.12 | 0.13 | 0.14 | 0.13 | 0.08 | 0.11 | 0.11 | 0.09 | 0.11 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | -1.29 | -1.55 | -1.33 | -1.67 | -1.29 | -1.55 |
| 2013 | 0.02 | 3.58 | 3.27 | 2.70 | 2.36 | 3.58 | 3.27 |
| 2014 | 0.44 | 1.34 | 1.00 | 1.43 | 1.03 | 1.34 | 1.00 |
| 2015 | 0.40 | 0.07 | -0.18 | 0.05 | -0.23 | 0.07 | -0.18 |
| 2016 | 0.29 | 1.33 | 1.08 | 1.25 | 0.96 | 1.33 | 1.08 |
| 2017 | 0.96 | 1.31 | 0.99 | 0.49 | 0.13 | 1.31 | 0.99 |
| 2018 | 0.61 | -0.25 | -0.52 | -0.21 | -0.42 | -0.25 | -0.52 |
| 2019 | -0.86 | 0.49 | 0.32 | 0.36 | 0.15 | 0.49 | 0.32 |
| 2020 | -0.07 | -0.23 | -0.42 | -0.69 | -0.91 | -0.23 | -0.42 |
| 2021 | -0.84 | 1.71 | 1.52 | 1.44 | 1.23 | 1.71 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 108% of the gross P&L (39% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.45% against 1.54%).
- Against the market: long side 0.67% a year (Sharpe 0.36), short side 0.86% (Sharpe 0.44; positive = its names lagged the market); long share 44%. Raw: long 8.16%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.09% | 0.68 | 0.30 |
| mid | 29% | 0.45% | 0.28 | 0.31 |
| high | 0% | 0.00% | 0.00 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.344% | 22.3% | 1814 |
| AMD@2004-01-02 | AMD | 0.234% | 15.2% | 1417 |
| RUN@2015-08-05 | RUN | -0.232% | -15.0% | 1185 |
| DVN@2004-01-02 | DVN | 0.214% | 13.9% | 2402 |
| PETD@2004-01-02 | PDCE | 0.211% | 13.7% | 2360 |
| BCEI@2011-12-15 |  | 0.175% | 11.4% | 1350 |
| CWH@2016-10-07 | CWH | 0.158% | 10.2% | 955 |
| PZZA@2004-01-02 | PZZA | -0.137% | -8.9% | 2402 |
| CREE@2004-01-02 | WOLF | -0.131% | -8.5% | 2402 |
| SI@2019-11-07 | SI | 0.129% | 8.4% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.01536 | 51.9% | -0.7967% | -5.2% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02534 | -24.7% | 0.6261% | 4.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01251 | 47.8% | 0.5981% | 3.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01766 | -33.7% | 0.5951% | 3.9% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.01303 | 45.1% | 0.5881% | 3.8% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01409 | -39.9% | -0.5620% | -3.6% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02418 | -23.2% | 0.5618% | 3.6% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01203 | 46.3% | -0.5574% | -3.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01433 | 38.8% | -0.5556% | -3.6% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.01446 | -37.4% | 0.5406% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 140% of the gross P&L (41% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.09% against 1.08%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side 1.03% (Sharpe 0.51; positive = its names lagged the market); long share 5%. Raw: long 7.96%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 1.11% | 0.67 | 0.29 |
| mid | 8% | 0.08% | 0.05 | 0.30 |
| high | -11% | -0.12% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.289% | 26.7% | 1734 |
| PETD@2004-01-02 | PDCE | 0.261% | 24.2% | 2280 |
| DVN@2004-01-02 | DVN | 0.236% | 21.9% | 2322 |
| RUN@2015-08-05 | RUN | -0.213% | -19.7% | 1105 |
| AMD@2004-01-02 | AMD | 0.200% | 18.5% | 1337 |
| CATS@2017-04-26 | OTRK | 0.177% | 16.4% | 315 |
| PZZA@2004-01-02 | PZZA | -0.173% | -16.0% | 2322 |
| SI@2019-11-07 | SI | 0.151% | 14.0% | 232 |
| EXAS@2004-01-02 | EXAS | 0.146% | 13.5% | 2274 |
| EBIX@2004-01-02 | EBIX | 0.144% | 13.4% | 2270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.02834 | 51.9% | -1.4701% | -13.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01511 | -39.9% | -0.6026% | -5.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01248 | 47.8% | 0.5966% | 5.5% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01244 | 46.3% | -0.5767% | -5.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02251 | -24.7% | 0.5562% | 5.2% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.01230 | 45.1% | 0.5550% | 5.1% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01373 | 38.8% | -0.5321% | -4.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.01418 | -37.4% | 0.5302% | 4.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01570 | -33.7% | 0.5291% | 4.9% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01186 | -44.5% | 0.5280% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.07 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **32,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
