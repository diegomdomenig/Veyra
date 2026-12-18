# r2_fs77_cfo_reclass_up__down

Downward leg only: +|rc| for downward recasts (the mirror image), other names 0.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.05 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.06 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10128% / 41% / 4233% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.96% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.11 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.19 | -0.01 |
| residual Sharpe after momentum and reversal | 0.05 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.16 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.08 | 0.06 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.03 |
| Sharpe, gross, best-net half-life | 0.02 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.02 | **0.05** | -0.09 | 0.02 | 0.02 |
| unsmoothed (h0) | -0.19 | -0.14 | -0.10 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.02 | -0.04 | 0.03 | 0.02 | -0.11 | -0.04 | -0.13 | -0.02 | 0.14 | 0.09 | 0.14 | 0.06 | -0.10 | 0.05 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.19 | -1.13% | 0.38% | 3.0% |
| 2 | -0.34 | -0.15 | -0.97% | 0.32% | 2.6% |
| 5 | -0.30 | -0.11 | -0.84% | 0.31% | 2.4% |
| 10 | -0.25 | -0.07 | -0.71% | 0.30% | 2.4% |
| 20 | -0.19 | -0.01 | -0.54% | 0.29% | 2.3% |
| 40 | -0.16 | 0.02 | -0.45% | 0.29% | 2.3% |
| 60 | -0.18 | 0.01 | -0.49% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.03 | 0.02 | 0.03 | 0.03 | 0.05 | 0.04 | 0.03 | 0.05 | 0.04 | 0.02 | 0.03 | 0.08 | 0.03 | 0.01 | 0.00 | 0.01 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.84 | -1.25 | -1.49 | -1.90 | -2.17 | -1.25 | -1.49 |
| 2013 | 0.33 | 0.78 | 0.49 | 0.56 | 0.24 | 0.78 | 0.49 |
| 2014 | 0.65 | 1.01 | 0.73 | 0.96 | 0.62 | 1.01 | 0.73 |
| 2015 | -0.15 | -1.86 | -2.12 | -1.57 | -1.86 | -1.86 | -2.12 |
| 2016 | -0.34 | 1.67 | 1.45 | 1.47 | 1.22 | 1.67 | 1.45 |
| 2017 | 0.23 | 1.44 | 1.25 | 1.22 | 1.00 | 1.44 | 1.25 |
| 2018 | 1.32 | -1.13 | -1.28 | -1.65 | -1.78 | -1.13 | -1.28 |
| 2019 | -0.74 | -1.01 | -1.11 | -0.92 | -1.03 | -1.01 | -1.11 |
| 2020 | 0.17 | 0.09 | -0.08 | -0.53 | -0.72 | 0.09 | -0.08 |
| 2021 | 0.18 | 0.25 | 0.09 | -0.05 | -0.23 | 0.25 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.02

- Top 1% of name-days: 10128% of the gross P&L (41% of the absolute contributions); top 10 names: 4233%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.17% against 0.06%).
- Against the market: long side 1.00% a year (Sharpe 0.33), short side -0.96% (Sharpe -0.62; positive = its names lagged the market); long share 2556%. Raw: long 8.83%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -463% | -0.27% | -0.16 | 0.30 |
| mid | 380% | 0.22% | 0.13 | 0.29 |
| high | 184% | 0.11% | 0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.342% | 587.8% | 1257 |
| PETD@2004-01-02 | PDCE | 0.324% | 555.8% | 2200 |
| DVN@2004-01-02 | DVN | 0.275% | 471.6% | 2242 |
| CWH@2016-10-07 | CWH | 0.263% | 451.8% | 795 |
| EXAS@2004-01-02 | EXAS | 0.246% | 422.6% | 2194 |
| MUR@2004-01-02 | MUR | 0.245% | 419.9% | 2242 |
| SI@2019-11-07 | SI | 0.208% | 356.8% | 232 |
| RH@2012-11-02 | RH | 0.191% | 327.3% | 1780 |
| NPO@2004-01-02 | NPO | 0.190% | 325.4% | 2203 |
| FMC@2004-01-02 | FMC | 0.183% | 313.9% | 2242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.02576 | -37.4% | -0.9634% | -165.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.02010 | 47.8% | 0.9611% | 165.2% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02325 | -39.9% | -0.9275% | -159.4% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.02693 | -33.2% | -0.8931% | -153.5% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.03014 | -26.5% | -0.7994% | -137.4% |  |
| 2020-03-24 | CWH@2016-10-07 | CWH | 0.02657 | 29.0% | 0.7716% | 132.6% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02114 | 35.8% | 0.7565% | 130.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01211 | -59.5% | -0.7208% | -123.9% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.02996 | -23.6% | -0.7063% | -121.4% |  |
| 2020-03-19 | FLEX@2004-01-02 | FLEX | 0.02966 | 23.3% | 0.6911% | 118.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: -985% of the gross P&L (43% of the absolute contributions); top 10 names: -491%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.39% against -0.54%).
- Against the market: long side 0.31% a year (Sharpe 0.09), short side -0.86% (Sharpe -0.51; positive = its names lagged the market); long share -55%. Raw: long 7.78%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.11% | -0.06 | 0.30 |
| mid | 54% | -0.29% | -0.16 | 0.28 |
| high | 26% | -0.14% | -0.08 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.409% | -76.0% | 2120 |
| EXAS@2004-01-02 | EXAS | 0.297% | -55.1% | 2114 |
| AMD@2004-01-02 | AMD | 0.275% | -51.1% | 1177 |
| EBIX@2004-01-02 | EBIX | 0.266% | -49.3% | 2110 |
| SI@2019-11-07 | SI | 0.263% | -48.8% | 232 |
| DVN@2004-01-02 | DVN | 0.254% | -47.1% | 2162 |
| LC@2014-12-11 | LC | 0.227% | -42.2% | 819 |
| AAOI@2013-09-26 | AAOI | 0.221% | -41.0% | 1198 |
| NPO@2004-01-02 | NPO | 0.217% | -40.4% | 2123 |
| TSLA@2010-06-29 | TSLA | 0.216% | -40.1% | 2123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.02404 | -42.5% | -1.0215% | 19.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01964 | 47.8% | 0.9390% | -17.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.02393 | -37.4% | -0.8948% | 16.6% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02494 | 35.8% | 0.8926% | -16.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02209 | -39.9% | -0.8813% | 16.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01215 | -59.5% | -0.7231% | 13.4% |  |
| 2021-06-25 | IPOA@2017-09-29 | SPCE | 0.01760 | 38.9% | 0.6843% | -12.7% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01907 | -35.2% | -0.6719% | 12.5% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.01926 | 33.0% | 0.6364% | -11.8% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01863 | -33.2% | -0.6177% | 11.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.11 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **31,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
