# r2_fs77_cfo_reclass_up__q_t50

Interim periods, threshold 0.5% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.45 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.34 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 260% / 49% / 126% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.08 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.44 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.16 | 0.33 |
| residual Sharpe after momentum and reversal | 0.45 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.41 |
| rank IC x 100 | -0.42 | -0.08 |
| IC t-stat | -2.08 | -0.37 |
| P&L t-stat, gross, unsmoothed | 0.50 | 1.00 |
| Sharpe, gross, best-net half-life | 0.39 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.32 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.39 | **0.45** | -0.08 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.16 | 0.21 | -0.10 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.04 | 0.01 | -0.01 | -0.04 | -0.09 | 0.03 | -0.06 | 0.02 | 0.12 | 0.07 | 0.10 | 0.05 | -0.06 | 0.03 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.16 | -0.08% | 0.43% | 3.4% |
| 2 | 0.05 | 0.22 | 0.19% | 0.37% | 3.0% |
| 5 | 0.09 | 0.25 | 0.31% | 0.36% | 2.8% |
| 10 | 0.15 | 0.31 | 0.51% | 0.34% | 2.7% |
| 20 | 0.23 | 0.39 | 0.78% | 0.32% | 2.6% |
| 40 | 0.23 | 0.39 | 0.76% | 0.32% | 2.5% |
| 60 | 0.18 | 0.35 | 0.59% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.41 | -0.40 | -0.43 | -0.38 | -0.41 | -0.41 | -0.42 | -0.44 | -0.42 | -0.40 | -0.38 | -0.37 | -0.36 | -0.38 | -0.40 | -0.42 | -0.42 | -0.36 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -1.19 | -1.42 | -1.23 | -1.51 | -1.31 | -1.54 |
| 2013 | -0.14 | 1.41 | 1.21 | 1.91 | 1.67 | 1.46 | 1.26 |
| 2014 | -0.15 | -0.13 | -0.35 | -0.31 | -0.59 | -0.21 | -0.45 |
| 2015 | -1.21 | -0.10 | -0.28 | -0.56 | -0.76 | -0.22 | -0.39 |
| 2016 | 0.00 | 1.69 | 1.51 | 1.31 | 1.11 | 1.62 | 1.45 |
| 2017 | 1.01 | 1.47 | 1.29 | 0.32 | 0.11 | 1.34 | 1.16 |
| 2018 | 2.60 | -1.35 | -1.52 | -1.93 | -2.02 | -0.58 | -0.71 |
| 2019 | -1.01 | 0.70 | 0.58 | 0.84 | 0.67 | 0.71 | 0.59 |
| 2020 | -1.90 | -0.99 | -1.13 | -1.46 | -1.63 | -1.19 | -1.33 |
| 2021 | -0.66 | 1.71 | 1.57 | 1.64 | 1.48 | 1.84 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.39

- Top 1% of name-days: 260% of the gross P&L (49% of the absolute contributions); top 10 names: 126%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.12% against 1.31%).
- Against the market: long side 0.75% a year (Sharpe 0.28), short side 0.57% (Sharpe 0.22; positive = its names lagged the market); long share 57%. Raw: long 8.86%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.66% | 0.30 | 0.30 |
| mid | 70% | 0.91% | 0.40 | 0.32 |
| high | -21% | -0.27% | -0.14 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.528% | 40.4% | 1703 |
| RUN@2015-08-05 | RUN | -0.472% | -36.1% | 1074 |
| AMD@2004-01-02 | AMD | 0.448% | 34.3% | 1306 |
| PETD@2004-01-02 | PDCE | 0.432% | 33.0% | 2249 |
| DVN@2004-01-02 | DVN | 0.431% | 33.0% | 2291 |
| BCEI@2011-12-15 |  | 0.288% | 22.1% | 1347 |
| PZZA@2004-01-02 | PZZA | -0.262% | -20.0% | 2291 |
| SI@2019-11-07 | SI | 0.244% | 18.7% | 232 |
| CATS@2017-04-26 | OTRK | 0.242% | 18.5% | 315 |
| CURO@2017-12-07 | CURO | -0.230% | -17.6% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02862 | -39.9% | -1.1416% | -8.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.02321 | 47.8% | 1.1096% | 8.5% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04412 | -24.7% | 1.0903% | 8.3% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02787 | 38.8% | -1.0802% | -8.3% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02824 | -37.4% | 1.0561% | 8.1% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03114 | -33.7% | 1.0497% | 8.0% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02656 | 35.8% | 0.9504% | 7.3% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03002 | -31.0% | 0.9318% | 7.1% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03943 | -23.2% | 0.9160% | 7.0% |  |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | 0.01378 | 63.8% | 0.8792% | 6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 477% of the gross P&L (52% of the absolute contributions); top 10 names: 391%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.48% against 0.57%).
- Against the market: long side 0.47% a year (Sharpe 0.17), short side 0.13% (Sharpe 0.05; positive = its names lagged the market); long share 78%. Raw: long 7.76%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.53% | 0.23 | 0.29 |
| mid | 90% | 0.52% | 0.22 | 0.30 |
| high | -83% | -0.48% | -0.24 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.535% | 93.3% | 2149 |
| DVN@2004-01-02 | DVN | 0.475% | 82.9% | 2191 |
| UNT@2004-01-02 | UNT | 0.471% | 82.1% | 1603 |
| RUN@2015-08-05 | RUN | -0.434% | -75.6% | 974 |
| CATS@2017-04-26 | OTRK | 0.325% | 56.7% | 315 |
| EBIX@2004-01-02 | EBIX | 0.325% | 56.7% | 2139 |
| PZZA@2004-01-02 | PZZA | -0.320% | -55.8% | 2191 |
| AMD@2004-01-02 | AMD | 0.312% | 54.4% | 1206 |
| SI@2019-11-07 | SI | 0.299% | 52.1% | 232 |
| LC@2014-12-11 | LC | 0.253% | 44.1% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.03258 | 35.8% | 1.1661% | 20.4% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02914 | -39.9% | -1.1625% | -20.3% |  |
| 2017-12-01 | AMWD@2004-01-02 | AMWD | -0.04072 | 28.2% | -1.1487% | -20.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.02324 | 47.8% | 1.1111% | 19.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04418 | -24.7% | 1.0918% | 19.1% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02819 | -37.4% | 1.0541% | 18.4% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02700 | 38.8% | -1.0467% | -18.3% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02275 | -44.5% | 1.0127% | 17.7% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02655 | -33.7% | 0.8949% | 15.6% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.02510 | -35.2% | -0.8846% | -15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.41 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **32,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
