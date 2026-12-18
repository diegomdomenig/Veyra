# r2_fs77_cfo_reclass_up

Sum over the last 252 sessions of comparative-column recasts of a prior period's operating cash flow with net income unchanged (|dNI| < 0.05% of assets): -rc for upward recasts (rc = (restated - first-reported cfo) / first-reported assets > 0.25% and > 2% of |first cfo|), +0.25|rc| for downward ones; ASU 2016-09/15/18 adoption years masked; clipped +-0.05; known at filed + 1; other names 0.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.68 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.63 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 171% / 41% / 68% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.76 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | 0.54 | 0.70 |
| residual Sharpe after momentum and reversal | 0.68 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.74 |
| rank IC x 100 | 0.01 | 0.19 |
| IC t-stat | 0.05 | 1.32 |
| P&L t-stat, gross, unsmoothed | 1.78 | 2.25 |
| Sharpe, gross, best-net half-life | 0.66 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.58 |
| best-net half-life | 40 | 10 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.68** | -0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.55 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.00 | -0.05 | 0.05 | 0.03 | -0.06 | 0.01 | -0.04 | 0.01 | 0.08 | 0.03 | 0.08 | -0.02 | -0.08 | 0.02 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.54 | 0.80% | 0.42% | 3.4% |
| 2 | 0.36 | 0.58 | 0.96% | 0.37% | 2.9% |
| 5 | 0.41 | 0.63 | 1.11% | 0.35% | 2.8% |
| 10 | 0.42 | 0.64 | 1.15% | 0.34% | 2.7% |
| 20 | 0.43 | 0.64 | 1.17% | 0.32% | 2.6% |
| 40 | 0.45 | 0.66 | 1.18% | 0.32% | 2.5% |
| 60 | 0.37 | 0.59 | 0.96% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.05 | 0.04 | 0.06 | 0.06 | 0.06 | 0.06 | 0.10 | 0.07 | 0.05 | 0.05 | 0.04 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -1.12 | -1.37 | -0.79 | -1.10 | -1.12 | -1.37 |
| 2013 | -0.02 | 3.58 | 3.31 | 3.22 | 2.91 | 3.58 | 3.31 |
| 2014 | 0.22 | 1.11 | 0.84 | 1.38 | 1.03 | 1.11 | 0.84 |
| 2015 | 0.04 | -0.53 | -0.77 | -0.32 | -0.58 | -0.53 | -0.77 |
| 2016 | 0.18 | 1.27 | 1.03 | 1.31 | 1.04 | 1.27 | 1.03 |
| 2017 | 1.03 | 1.21 | 0.90 | 0.54 | 0.18 | 1.21 | 0.90 |
| 2018 | 0.75 | -1.03 | -1.29 | -0.81 | -1.09 | -1.03 | -1.29 |
| 2019 | -1.08 | 0.53 | 0.35 | -0.02 | -0.20 | 0.53 | 0.35 |
| 2020 | -0.04 | 0.30 | 0.14 | -0.01 | -0.21 | 0.30 | 0.14 |
| 2021 | -0.87 | 1.93 | 1.73 | 1.60 | 1.39 | 1.93 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 171% of the gross P&L (41% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.63% against 1.74%).
- Against the market: long side 1.05% a year (Sharpe 0.49), short side 0.71% (Sharpe 0.32; positive = its names lagged the market); long share 59%. Raw: long 8.92%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.41% | 0.77 | 0.31 |
| mid | 13% | 0.22% | 0.13 | 0.31 |
| high | 6% | 0.11% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.415% | 23.9% | 1877 |
| DVN@2004-01-02 | DVN | 0.336% | 19.3% | 2465 |
| AMD@2004-01-02 | AMD | 0.302% | 17.4% | 1480 |
| RUN@2015-08-05 | RUN | -0.293% | -16.8% | 1248 |
| PETD@2004-01-02 | PDCE | 0.230% | 13.2% | 2423 |
| CWH@2016-10-07 | CWH | 0.205% | 11.8% | 1018 |
| PZZA@2004-01-02 | PZZA | -0.198% | -11.4% | 2465 |
| BCEI@2011-12-15 |  | 0.186% | 10.7% | 1349 |
| MUR@2004-01-02 | MUR | 0.162% | 9.3% | 2465 |
| CREE@2004-01-02 | WOLF | -0.161% | -9.3% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02335 | -33.7% | 0.7872% | 4.5% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02017 | 38.8% | -0.7818% | -4.5% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03155 | -24.7% | 0.7796% | 4.5% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01866 | -39.7% | 0.7403% | 4.3% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02960 | -23.2% | 0.6876% | 4.0% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02163 | -31.0% | 0.6714% | 3.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01380 | 47.8% | 0.6597% | 3.8% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01641 | -39.9% | -0.6546% | -3.8% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01940 | -33.2% | -0.6433% | -3.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01340 | 46.3% | -0.6210% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 162% of the gross P&L (43% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.39% against 1.46%).
- Against the market: long side 0.49% a year (Sharpe 0.22), short side 0.99% (Sharpe 0.43; positive = its names lagged the market); long share 33%. Raw: long 7.89%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.45% | 0.78 | 0.31 |
| mid | 14% | 0.20% | 0.12 | 0.30 |
| high | -13% | -0.20% | -0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.351% | 24.1% | 1797 |
| PETD@2004-01-02 | PDCE | 0.289% | 19.8% | 2343 |
| RUN@2015-08-05 | RUN | -0.269% | -18.5% | 1168 |
| LC@2014-12-11 | LC | 0.261% | 17.9% | 819 |
| AMD@2004-01-02 | AMD | 0.248% | 17.0% | 1400 |
| PZZA@2004-01-02 | PZZA | -0.234% | -16.1% | 2385 |
| TSLA@2010-06-29 | TSLA | 0.186% | 12.8% | 2346 |
| EBIX@2004-01-02 | EBIX | 0.182% | 12.5% | 2333 |
| EXAS@2004-01-02 | EXAS | 0.177% | 12.1% | 2337 |
| SI@2019-11-07 | SI | 0.175% | 12.0% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 4.9% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01680 | -42.5% | -0.7139% | -4.9% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 4.8% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01665 | -39.7% | 0.6604% | 4.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01353 | 47.8% | 0.6468% | 4.4% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01752 | 35.8% | 0.6269% | 4.3% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01595 | 38.8% | -0.6183% | -4.3% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01549 | -39.9% | -0.6179% | -4.2% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.01647 | -37.4% | -0.6161% | -4.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01302 | 46.3% | -0.6036% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.02 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **31,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
