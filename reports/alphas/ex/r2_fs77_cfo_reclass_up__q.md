# r2_fs77_cfo_reclass_up__q

As the main score, interim periods only: recasts of a prior-year quarter or year to date first shown in a 10-Q.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.86 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.84 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 44% / 52% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.88% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 1.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.99 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.71 | 0.93 |
| residual Sharpe after momentum and reversal | 0.86 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.97 |
| rank IC x 100 | -0.21 | 0.04 |
| IC t-stat | -1.21 | 0.27 |
| P&L t-stat, gross, unsmoothed | 2.29 | 2.91 |
| Sharpe, gross, best-net half-life | 0.87 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.84 |
| best-net half-life | 40 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.87 | **0.86** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.71 | 0.68 | -0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.02 | -0.03 | 0.05 | 0.01 | -0.02 | -0.01 | -0.03 | 0.01 | 0.07 | 0.03 | 0.08 | -0.02 | -0.07 | 0.02 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.71 | 1.42% | 0.41% | 3.3% |
| 2 | 0.57 | 0.78 | 1.67% | 0.36% | 2.8% |
| 5 | 0.60 | 0.80 | 1.76% | 0.34% | 2.7% |
| 10 | 0.63 | 0.82 | 1.83% | 0.33% | 2.6% |
| 20 | 0.67 | 0.86 | 1.91% | 0.32% | 2.5% |
| 40 | 0.67 | 0.87 | 1.88% | 0.31% | 2.5% |
| 60 | 0.62 | 0.82 | 1.72% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.18 | -0.16 | -0.15 | -0.13 | -0.15 | -0.15 | -0.16 | -0.17 | -0.14 | -0.12 | -0.13 | -0.13 | -0.11 | -0.15 | -0.14 | -0.17 | -0.17 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -1.19 | -1.44 | -0.98 | -1.29 | -1.19 | -1.44 |
| 2013 | 0.07 | 3.63 | 3.39 | 3.16 | 2.87 | 3.63 | 3.39 |
| 2014 | 0.03 | 1.83 | 1.56 | 1.66 | 1.33 | 1.83 | 1.56 |
| 2015 | -0.55 | 0.42 | 0.21 | 0.17 | -0.07 | 0.42 | 0.21 |
| 2016 | 0.02 | 1.72 | 1.51 | 2.04 | 1.80 | 1.72 | 1.51 |
| 2017 | 1.02 | 1.82 | 1.56 | 0.66 | 0.37 | 1.82 | 1.56 |
| 2018 | 0.80 | -0.88 | -1.14 | -0.07 | -0.30 | -0.88 | -1.14 |
| 2019 | -1.08 | 0.30 | 0.15 | -0.02 | -0.20 | 0.30 | 0.15 |
| 2020 | -0.55 | -0.25 | -0.40 | -0.65 | -0.82 | -0.25 | -0.40 |
| 2021 | -1.22 | 2.26 | 2.09 | 2.04 | 1.86 | 2.26 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.87

- Top 1% of name-days: 137% of the gross P&L (44% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.29% against 2.43%).
- Against the market: long side 1.27% a year (Sharpe 0.57), short side 1.17% (Sharpe 0.51; positive = its names lagged the market); long share 52%. Raw: long 9.27%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.40% | 0.73 | 0.31 |
| mid | 39% | 0.95% | 0.53 | 0.30 |
| high | 3% | 0.08% | 0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.410% | 16.9% | 1780 |
| RUN@2015-08-05 | RUN | -0.337% | -13.9% | 1151 |
| AMD@2004-01-02 | AMD | 0.318% | 13.1% | 1383 |
| DVN@2004-01-02 | DVN | 0.302% | 12.4% | 2368 |
| PETD@2004-01-02 | PDCE | 0.300% | 12.4% | 2326 |
| CWH@2016-10-07 | CWH | 0.242% | 9.9% | 921 |
| BCEI@2011-12-15 |  | 0.230% | 9.4% | 1349 |
| PZZA@2004-01-02 | PZZA | -0.194% | -8.0% | 2368 |
| CREE@2004-01-02 | WOLF | -0.191% | -7.9% | 2368 |
| EXAS@2004-01-02 | EXAS | 0.181% | 7.5% | 2320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01744 | 47.8% | 0.8340% | 3.4% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02087 | 38.8% | -0.8090% | -3.3% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01988 | -39.9% | -0.7930% | -3.3% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02335 | -33.7% | 0.7872% | 3.2% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02093 | -37.4% | 0.7829% | 3.2% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03155 | -24.7% | 0.7796% | 3.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01630 | 46.3% | -0.7553% | -3.1% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02245 | -31.0% | 0.6967% | 2.9% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02960 | -23.2% | 0.6876% | 2.8% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.02014 | -33.2% | -0.6678% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 142% of the gross P&L (46% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.97% against 2.06%).
- Against the market: long side 0.73% a year (Sharpe 0.31), short side 1.34% (Sharpe 0.57; positive = its names lagged the market); long share 35%. Raw: long 8.66%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.40% | 0.69 | 0.30 |
| mid | 22% | 0.46% | 0.24 | 0.29 |
| high | 10% | 0.20% | 0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.376% | 18.2% | 2246 |
| UNT@2004-01-02 | UNT | 0.345% | 16.8% | 1700 |
| DVN@2004-01-02 | DVN | 0.341% | 16.5% | 2288 |
| RUN@2015-08-05 | RUN | -0.311% | -15.1% | 1071 |
| AMD@2004-01-02 | AMD | 0.267% | 13.0% | 1303 |
| PZZA@2004-01-02 | PZZA | -0.242% | -11.7% | 2288 |
| CATS@2017-04-26 | OTRK | 0.232% | 11.2% | 315 |
| EBIX@2004-01-02 | EBIX | 0.222% | 10.8% | 2236 |
| EXAS@2004-01-02 | EXAS | 0.214% | 10.4% | 2240 |
| SI@2019-11-07 | SI | 0.206% | 10.0% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01754 | 47.8% | 0.8384% | 4.1% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02071 | -39.9% | -0.8260% | -4.0% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02136 | -37.4% | 0.7987% | 3.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02054 | 38.8% | -0.7960% | -3.9% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02197 | 35.8% | 0.7862% | 3.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01614 | 46.3% | -0.7481% | -3.6% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 3.5% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01591 | -44.5% | 0.7084% | 3.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 3.4% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01879 | -35.2% | -0.6623% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.22 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **31,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
