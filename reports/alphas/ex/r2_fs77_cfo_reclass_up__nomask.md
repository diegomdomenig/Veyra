# r2_fs77_cfo_reclass_up__nomask

As the main score without the adoption mask (shows the mechanical 2017-2018 recasts).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.69 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.59 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 206% / 37% / 102% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.73 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.65 |
| residual Sharpe after momentum and reversal | 0.69 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.72 |
| rank IC x 100 | 0.09 | 0.24 |
| IC t-stat | 0.57 | 1.67 |
| P&L t-stat, gross, unsmoothed | 1.58 | 2.06 |
| Sharpe, gross, best-net half-life | 0.61 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.52 |
| best-net half-life | 10 | 5 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.61 | **0.69** | -0.08 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.49 | 0.54 | -0.07 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.02 | -0.02 | 0.02 | -0.02 | -0.09 | 0.04 | -0.07 | -0.00 | 0.11 | 0.10 | 0.07 | 0.02 | -0.08 | 0.03 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.49 | 0.51% | 0.42% | 3.3% |
| 2 | 0.31 | 0.56 | 0.73% | 0.36% | 2.9% |
| 5 | 0.35 | 0.60 | 0.82% | 0.34% | 2.7% |
| 10 | 0.37 | 0.61 | 0.86% | 0.33% | 2.6% |
| 20 | 0.36 | 0.60 | 0.82% | 0.31% | 2.5% |
| 40 | 0.29 | 0.54 | 0.64% | 0.30% | 2.4% |
| 60 | 0.20 | 0.45 | 0.42% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.10 | 0.09 | 0.11 | 0.11 | 0.12 | 0.14 | 0.14 | 0.15 | 0.16 | 0.17 | 0.19 | 0.20 | 0.18 | 0.17 | 0.16 | 0.15 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -0.94 | -1.20 | -0.79 | -1.10 | -0.94 | -1.20 |
| 2013 | -0.02 | 3.45 | 3.18 | 3.22 | 2.91 | 3.45 | 3.18 |
| 2014 | 0.22 | 1.01 | 0.72 | 1.38 | 1.03 | 1.01 | 0.72 |
| 2015 | 0.04 | -0.48 | -0.71 | -0.32 | -0.58 | -0.48 | -0.71 |
| 2016 | 0.18 | 1.50 | 1.27 | 1.31 | 1.04 | 1.50 | 1.27 |
| 2017 | 0.86 | -0.24 | -0.58 | -0.69 | -1.10 | -0.24 | -0.58 |
| 2018 | 0.73 | -1.19 | -1.61 | -1.41 | -1.87 | -1.19 | -1.61 |
| 2019 | 0.09 | 0.14 | -0.14 | 0.10 | -0.22 | 0.14 | -0.14 |
| 2020 | 0.01 | -0.17 | -0.40 | -0.40 | -0.66 | -0.17 | -0.40 |
| 2021 | -0.87 | 2.08 | 1.90 | 1.60 | 1.39 | 2.08 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.61

- Top 1% of name-days: 206% of the gross P&L (37% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.36% against 1.44%).
- Against the market: long side 0.62% a year (Sharpe 0.32), short side 0.82% (Sharpe 0.42; positive = its names lagged the market); long share 43%. Raw: long 8.49%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.35% | 0.90 | 0.31 |
| mid | 26% | 0.38% | 0.25 | 0.32 |
| high | -20% | -0.29% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | 0.288% | 20.0% | 2517 |
| PETD@2004-01-02 | PDCE | 0.238% | 16.5% | 2475 |
| RUN@2015-08-05 | RUN | -0.210% | -14.6% | 1300 |
| TSLA@2010-06-29 | TSLA | 0.178% | 12.4% | 2478 |
| EXAS@2004-01-02 | EXAS | 0.171% | 11.9% | 2469 |
| LC@2014-12-11 | LC | 0.169% | 11.8% | 819 |
| EBIX@2004-01-02 | EBIX | 0.168% | 11.7% | 2465 |
| CATS@2017-04-26 | OTRK | 0.167% | 11.6% | 315 |
| SI@2019-11-07 | SI | 0.157% | 10.9% | 232 |
| MUR@2004-01-02 | MUR | 0.146% | 10.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01667 | -39.9% | -0.6651% | -4.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01335 | 47.8% | 0.6383% | 4.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01297 | 46.3% | -0.6010% | -4.2% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01285 | -44.5% | 0.5719% | 4.0% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.01186 | 48.1% | -0.5712% | -4.0% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01025 | -47.8% | 0.4893% | 3.4% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01342 | 35.8% | 0.4804% | 3.3% |  |
| 2021-06-25 | IPOA@2017-09-29 | SPCE | 0.01171 | 38.9% | 0.4551% | 3.2% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.01354 | 33.0% | 0.4475% | 3.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00738 | -59.5% | 0.4393% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 226% of the gross P&L (38% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.12% against 1.18%).
- Against the market: long side 0.43% a year (Sharpe 0.21), short side 0.75% (Sharpe 0.37; positive = its names lagged the market); long share 37%. Raw: long 8.31%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 1.41% | 0.92 | 0.31 |
| mid | 22% | 0.26% | 0.17 | 0.32 |
| high | -41% | -0.49% | -0.33 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.266% | 22.5% | 2475 |
| LC@2014-12-11 | LC | 0.218% | 18.5% | 819 |
| EBIX@2004-01-02 | EBIX | 0.196% | 16.6% | 2465 |
| DVN@2004-01-02 | DVN | 0.196% | 16.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.189% | 16.0% | 2478 |
| RUN@2015-08-05 | RUN | -0.176% | -14.9% | 1300 |
| EXAS@2004-01-02 | EXAS | 0.175% | 14.8% | 2469 |
| SI@2019-11-07 | SI | 0.175% | 14.8% | 232 |
| CATS@2017-04-26 | OTRK | 0.169% | 14.3% | 315 |
| ESV@2004-01-02 |  | -0.151% | -12.8% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01353 | 47.8% | 0.6468% | 5.5% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01549 | -39.9% | -0.6179% | -5.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01302 | 46.3% | -0.6036% | -5.1% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01271 | -44.5% | 0.5657% | 4.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.01154 | 48.1% | -0.5558% | -4.7% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01411 | 35.8% | 0.5050% | 4.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01003 | -47.8% | 0.4791% | 4.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01146 | -39.7% | 0.4547% | 3.9% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00762 | -59.5% | 0.4537% | 3.9% |  |
| 2021-06-25 | IPOA@2017-09-29 | SPCE | 0.01166 | 38.9% | 0.4534% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **31,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
