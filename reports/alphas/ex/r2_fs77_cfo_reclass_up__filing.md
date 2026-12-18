# r2_fs77_cfo_reclass_up__filing

One value per filing (the largest recast in size) instead of one per period: a reclass recasts the prior-year YTD in each 10-Q and the prior years in the 10-K, so the main score counts it up to 4-5 times.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.71 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 41% / 63% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.77 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.57 | 0.72 |
| residual Sharpe after momentum and reversal | 0.71 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.76 |
| rank IC x 100 | 0.01 | 0.17 |
| IC t-stat | 0.06 | 1.15 |
| P&L t-stat, gross, unsmoothed | 1.88 | 2.31 |
| Sharpe, gross, best-net half-life | 0.68 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.60 |
| best-net half-life | 40 | 10 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.68 | **0.71** | -0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.57 | 0.58 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.01 | -0.05 | 0.05 | 0.03 | -0.06 | 0.01 | -0.04 | 0.01 | 0.08 | 0.03 | 0.07 | -0.02 | -0.08 | 0.02 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.57 | 0.87% | 0.42% | 3.4% |
| 2 | 0.38 | 0.60 | 1.03% | 0.37% | 2.9% |
| 5 | 0.43 | 0.65 | 1.18% | 0.35% | 2.8% |
| 10 | 0.45 | 0.66 | 1.22% | 0.34% | 2.7% |
| 20 | 0.46 | 0.67 | 1.24% | 0.32% | 2.6% |
| 40 | 0.47 | 0.68 | 1.24% | 0.32% | 2.5% |
| 60 | 0.40 | 0.61 | 1.03% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.05 | 0.04 | 0.06 | 0.06 | 0.06 | 0.06 | 0.10 | 0.07 | 0.05 | 0.05 | 0.04 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -1.12 | -1.37 | -0.79 | -1.10 | -1.12 | -1.37 |
| 2013 | -0.02 | 3.58 | 3.31 | 3.22 | 2.91 | 3.58 | 3.31 |
| 2014 | 0.22 | 1.11 | 0.84 | 1.38 | 1.03 | 1.11 | 0.84 |
| 2015 | 0.04 | -0.53 | -0.76 | -0.32 | -0.58 | -0.53 | -0.76 |
| 2016 | 0.12 | 1.34 | 1.11 | 1.38 | 1.11 | 1.34 | 1.11 |
| 2017 | 1.03 | 1.54 | 1.24 | 0.85 | 0.49 | 1.54 | 1.24 |
| 2018 | 0.75 | -1.03 | -1.29 | -0.81 | -1.09 | -1.03 | -1.29 |
| 2019 | -1.08 | 0.53 | 0.35 | -0.02 | -0.20 | 0.53 | 0.35 |
| 2020 | -0.04 | 0.30 | 0.14 | -0.01 | -0.21 | 0.30 | 0.14 |
| 2021 | -0.81 | 1.88 | 1.69 | 1.61 | 1.41 | 1.88 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.68

- Top 1% of name-days: 166% of the gross P&L (41% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.69% against 1.80%).
- Against the market: long side 1.05% a year (Sharpe 0.49), short side 0.77% (Sharpe 0.35; positive = its names lagged the market); long share 58%. Raw: long 8.93%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.46% | 0.79 | 0.31 |
| mid | 16% | 0.28% | 0.17 | 0.31 |
| high | 3% | 0.06% | 0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.415% | 23.0% | 1877 |
| AMD@2004-01-02 | AMD | 0.302% | 16.8% | 1480 |
| RUN@2015-08-05 | RUN | -0.293% | -16.2% | 1248 |
| DVN@2004-01-02 | DVN | 0.273% | 15.1% | 2465 |
| PETD@2004-01-02 | PDCE | 0.233% | 12.9% | 2423 |
| CWH@2016-10-07 | CWH | 0.205% | 11.4% | 1018 |
| PZZA@2004-01-02 | PZZA | -0.198% | -11.0% | 2465 |
| BCEI@2011-12-15 |  | 0.188% | 10.4% | 1349 |
| MUR@2004-01-02 | MUR | 0.165% | 9.1% | 2465 |
| CREE@2004-01-02 | WOLF | -0.162% | -9.0% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02335 | -33.7% | 0.7872% | 4.4% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02017 | 38.8% | -0.7819% | -4.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03155 | -24.7% | 0.7796% | 4.3% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01866 | -39.7% | 0.7403% | 4.1% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02960 | -23.2% | 0.6876% | 3.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02164 | -31.0% | 0.6717% | 3.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01400 | 47.8% | 0.6696% | 3.7% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01642 | -39.9% | -0.6552% | -3.6% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01940 | -33.2% | -0.6433% | -3.6% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01340 | 46.3% | -0.6209% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 155% of the gross P&L (43% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.46% against 1.53%).
- Against the market: long side 0.50% a year (Sharpe 0.22), short side 1.05% (Sharpe 0.46; positive = its names lagged the market); long share 32%. Raw: long 7.90%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 1.50% | 0.81 | 0.31 |
| mid | 18% | 0.28% | 0.16 | 0.30 |
| high | -16% | -0.25% | -0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.351% | 23.0% | 1797 |
| PETD@2004-01-02 | PDCE | 0.294% | 19.2% | 2343 |
| RUN@2015-08-05 | RUN | -0.269% | -17.6% | 1168 |
| LC@2014-12-11 | LC | 0.261% | 17.0% | 819 |
| AMD@2004-01-02 | AMD | 0.248% | 16.2% | 1400 |
| PZZA@2004-01-02 | PZZA | -0.234% | -15.3% | 2385 |
| TSLA@2010-06-29 | TSLA | 0.186% | 12.1% | 2346 |
| EBIX@2004-01-02 | EBIX | 0.181% | 11.8% | 2333 |
| EXAS@2004-01-02 | EXAS | 0.177% | 11.6% | 2337 |
| SI@2019-11-07 | SI | 0.174% | 11.3% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 4.7% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01680 | -42.5% | -0.7139% | -4.7% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 4.6% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01665 | -39.7% | 0.6604% | 4.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01356 | 47.8% | 0.6482% | 4.2% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01582 | -39.9% | -0.6310% | -4.1% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01751 | 35.8% | 0.6268% | 4.1% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01595 | 38.8% | -0.6183% | -4.0% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.01647 | -37.4% | -0.6161% | -4.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01302 | 46.3% | -0.6036% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.02 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **31,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
