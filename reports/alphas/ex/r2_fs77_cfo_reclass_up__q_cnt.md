# r2_fs77_cfo_reclass_up__q_cnt

Interim periods, counts: -1 per upward, +0.25 per downward recast (clipped +-3).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.85 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.82 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 44% / 49% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.96 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.69 | 0.91 |
| residual Sharpe after momentum and reversal | 0.85 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.94 |
| rank IC x 100 | -0.18 | 0.12 |
| IC t-stat | -1.05 | 0.73 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.85 |
| Sharpe, gross, best-net half-life | 0.85 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.81 |
| best-net half-life | 40 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.85 | **0.85** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.67 | -0.04 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.02 | -0.03 | 0.05 | 0.01 | -0.02 | -0.01 | -0.03 | 0.01 | 0.06 | 0.04 | 0.08 | -0.02 | -0.07 | 0.02 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.69 | 1.39% | 0.41% | 3.3% |
| 2 | 0.55 | 0.75 | 1.61% | 0.36% | 2.8% |
| 5 | 0.58 | 0.77 | 1.68% | 0.34% | 2.7% |
| 10 | 0.60 | 0.79 | 1.75% | 0.33% | 2.6% |
| 20 | 0.64 | 0.83 | 1.85% | 0.32% | 2.5% |
| 40 | 0.66 | 0.85 | 1.85% | 0.31% | 2.4% |
| 60 | 0.61 | 0.81 | 1.69% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.15 | -0.14 | -0.13 | -0.11 | -0.13 | -0.13 | -0.14 | -0.15 | -0.12 | -0.10 | -0.11 | -0.12 | -0.09 | -0.13 | -0.12 | -0.14 | -0.15 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -1.19 | -1.44 | -0.98 | -1.29 | -1.19 | -1.44 |
| 2013 | 0.18 | 3.66 | 3.41 | 3.17 | 2.89 | 3.66 | 3.41 |
| 2014 | 0.04 | 1.85 | 1.59 | 1.68 | 1.35 | 1.85 | 1.59 |
| 2015 | -0.55 | 0.44 | 0.22 | 0.18 | -0.06 | 0.44 | 0.22 |
| 2016 | 0.02 | 1.72 | 1.50 | 2.03 | 1.79 | 1.72 | 1.50 |
| 2017 | 1.01 | 1.88 | 1.62 | 0.66 | 0.37 | 1.88 | 1.62 |
| 2018 | 0.80 | -0.88 | -1.13 | -0.06 | -0.29 | -0.88 | -1.13 |
| 2019 | -1.07 | 0.30 | 0.15 | -0.02 | -0.19 | 0.30 | 0.15 |
| 2020 | -0.52 | -0.31 | -0.46 | -0.69 | -0.86 | -0.31 | -0.46 |
| 2021 | -1.08 | 2.15 | 1.99 | 2.00 | 1.82 | 2.15 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.85

- Top 1% of name-days: 130% of the gross P&L (44% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.26% against 2.39%).
- Against the market: long side 1.13% a year (Sharpe 0.51), short side 1.27% (Sharpe 0.56; positive = its names lagged the market); long share 47%. Raw: long 9.13%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.48% | 0.76 | 0.31 |
| mid | 45% | 1.08% | 0.61 | 0.30 |
| high | -7% | -0.17% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.409% | 17.1% | 1780 |
| RUN@2015-08-05 | RUN | -0.335% | -14.0% | 1151 |
| PETD@2004-01-02 | PDCE | 0.320% | 13.4% | 2326 |
| AMD@2004-01-02 | AMD | 0.319% | 13.3% | 1383 |
| CWH@2016-10-07 | CWH | 0.243% | 10.1% | 921 |
| BCEI@2011-12-15 |  | 0.240% | 10.0% | 1349 |
| PZZA@2004-01-02 | PZZA | -0.194% | -8.1% | 2368 |
| CREE@2004-01-02 | WOLF | -0.193% | -8.1% | 2368 |
| EXAS@2004-01-02 | EXAS | 0.182% | 7.6% | 2320 |
| SI@2019-11-07 | SI | 0.179% | 7.5% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01789 | 47.8% | 0.8556% | 3.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02045 | -39.9% | -0.8158% | -3.4% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02078 | 38.8% | -0.8056% | -3.4% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02336 | -33.7% | 0.7875% | 3.3% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02102 | -37.4% | 0.7862% | 3.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03159 | -24.7% | 0.7807% | 3.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01634 | 46.3% | -0.7574% | -3.2% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02243 | -31.0% | 0.6962% | 2.9% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02950 | -23.2% | 0.6854% | 2.9% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.02021 | -33.2% | -0.6703% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 130% of the gross P&L (47% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.95% against 2.03%).
- Against the market: long side 0.64% a year (Sharpe 0.27), short side 1.41% (Sharpe 0.60; positive = its names lagged the market); long share 31%. Raw: long 8.57%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.49% | 0.73 | 0.30 |
| mid | 31% | 0.64% | 0.34 | 0.29 |
| high | -5% | -0.09% | -0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.407% | 20.0% | 2246 |
| UNT@2004-01-02 | UNT | 0.344% | 16.9% | 1700 |
| RUN@2015-08-05 | RUN | -0.310% | -15.2% | 1071 |
| AMD@2004-01-02 | AMD | 0.266% | 13.1% | 1303 |
| PZZA@2004-01-02 | PZZA | -0.242% | -11.9% | 2288 |
| CATS@2017-04-26 | OTRK | 0.232% | 11.4% | 315 |
| EBIX@2004-01-02 | EBIX | 0.227% | 11.2% | 2236 |
| EXAS@2004-01-02 | EXAS | 0.215% | 10.6% | 2240 |
| SI@2019-11-07 | SI | 0.210% | 10.3% | 232 |
| VLY@2004-01-02 | VLY | 0.194% | 9.5% | 2288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02139 | -39.9% | -0.8534% | -4.2% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02290 | 35.8% | 0.8194% | 4.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01687 | 47.8% | 0.8065% | 4.0% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02145 | -37.4% | 0.8020% | 3.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02044 | 38.8% | -0.7922% | -3.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01618 | 46.3% | -0.7499% | -3.7% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01614 | -44.5% | 0.7186% | 3.5% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02119 | -33.7% | 0.7141% | 3.5% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02832 | -24.7% | 0.6999% | 3.4% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01884 | -35.2% | -0.6639% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.19 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **31,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
