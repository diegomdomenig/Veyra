# r2_fs77_cfo_reclass_up__q_sym

Interim periods, both legs at full weight: -rc for every recast (the downward leg at 1 instead of 0.25).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.83 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.81 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 44% / 53% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.75% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 1.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.96 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.69 | 0.91 |
| residual Sharpe after momentum and reversal | 0.83 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.94 |
| rank IC x 100 | -0.16 | 0.11 |
| IC t-stat | -0.92 | 0.66 |
| P&L t-stat, gross, unsmoothed | 2.22 | 2.82 |
| Sharpe, gross, best-net half-life | 0.83 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.80 |
| best-net half-life | 40 | 20 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.83 | **0.83** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.67 | -0.04 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.02 | -0.03 | 0.05 | 0.00 | -0.03 | -0.01 | -0.04 | 0.02 | 0.07 | 0.03 | 0.09 | -0.02 | -0.07 | 0.02 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.69 | 1.35% | 0.41% | 3.3% |
| 2 | 0.55 | 0.76 | 1.58% | 0.36% | 2.8% |
| 5 | 0.57 | 0.77 | 1.65% | 0.34% | 2.7% |
| 10 | 0.59 | 0.79 | 1.70% | 0.33% | 2.6% |
| 20 | 0.62 | 0.82 | 1.76% | 0.32% | 2.5% |
| 40 | 0.63 | 0.83 | 1.75% | 0.31% | 2.4% |
| 60 | 0.59 | 0.79 | 1.60% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.15 | -0.13 | -0.11 | -0.09 | -0.11 | -0.10 | -0.10 | -0.12 | -0.09 | -0.07 | -0.07 | -0.08 | -0.07 | -0.11 | -0.12 | -0.14 | -0.14 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -1.20 | -1.44 | -0.98 | -1.29 | -1.20 | -1.44 |
| 2013 | 0.10 | 3.35 | 3.10 | 3.16 | 2.87 | 3.35 | 3.10 |
| 2014 | 0.02 | 1.71 | 1.44 | 1.55 | 1.22 | 1.71 | 1.44 |
| 2015 | -0.55 | 0.42 | 0.20 | 0.17 | -0.07 | 0.42 | 0.20 |
| 2016 | -0.06 | 1.67 | 1.45 | 1.92 | 1.67 | 1.67 | 1.45 |
| 2017 | 1.05 | 1.81 | 1.55 | 0.66 | 0.36 | 1.81 | 1.55 |
| 2018 | 0.80 | -0.89 | -1.15 | -0.07 | -0.30 | -0.89 | -1.15 |
| 2019 | -1.20 | 0.32 | 0.17 | 0.05 | -0.13 | 0.32 | 0.17 |
| 2020 | -0.14 | -0.22 | -0.37 | -0.59 | -0.76 | -0.22 | -0.37 |
| 2021 | -1.07 | 2.21 | 2.03 | 1.98 | 1.79 | 2.21 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.83

- Top 1% of name-days: 144% of the gross P&L (44% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.18% against 2.29%).
- Against the market: long side 1.19% a year (Sharpe 0.54), short side 1.11% (Sharpe 0.49; positive = its names lagged the market); long share 52%. Raw: long 9.19%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.30% | 0.68 | 0.31 |
| mid | 44% | 1.02% | 0.58 | 0.30 |
| high | -1% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.410% | 17.9% | 1780 |
| RUN@2015-08-05 | RUN | -0.334% | -14.6% | 1151 |
| AMD@2004-01-02 | AMD | 0.317% | 13.8% | 1383 |
| PETD@2004-01-02 | PDCE | 0.285% | 12.4% | 2326 |
| DVN@2004-01-02 | DVN | 0.271% | 11.8% | 2368 |
| CWH@2016-10-07 | CWH | 0.242% | 10.5% | 921 |
| BCEI@2011-12-15 |  | 0.221% | 9.6% | 1349 |
| PZZA@2004-01-02 | PZZA | -0.193% | -8.4% | 2368 |
| CREE@2004-01-02 | WOLF | -0.189% | -8.2% | 2368 |
| EXAS@2004-01-02 | EXAS | 0.179% | 7.8% | 2320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01741 | 47.8% | 0.8326% | 3.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02089 | 38.8% | -0.8096% | -3.5% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02337 | -33.7% | 0.7878% | 3.4% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01972 | -39.9% | -0.7866% | -3.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03155 | -24.7% | 0.7796% | 3.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01632 | 46.3% | -0.7563% | -3.3% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02235 | -31.0% | 0.6935% | 3.0% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02960 | -23.2% | 0.6876% | 3.0% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.02003 | -33.2% | -0.6640% | -2.9% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01744 | 35.8% | 0.6240% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 136% of the gross P&L (46% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.91% against 1.99%).
- Against the market: long side 0.69% a year (Sharpe 0.29), short side 1.31% (Sharpe 0.56; positive = its names lagged the market); long share 34%. Raw: long 8.62%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.38% | 0.69 | 0.30 |
| mid | 27% | 0.53% | 0.28 | 0.29 |
| high | 4% | 0.08% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.363% | 18.2% | 2246 |
| UNT@2004-01-02 | UNT | 0.345% | 17.3% | 1700 |
| RUN@2015-08-05 | RUN | -0.306% | -15.3% | 1071 |
| AMD@2004-01-02 | AMD | 0.263% | 13.2% | 1303 |
| DVN@2004-01-02 | DVN | 0.242% | 12.2% | 2288 |
| PZZA@2004-01-02 | PZZA | -0.241% | -12.1% | 2288 |
| CATS@2017-04-26 | OTRK | 0.227% | 11.4% | 315 |
| EBIX@2004-01-02 | EBIX | 0.218% | 10.9% | 2236 |
| EXAS@2004-01-02 | EXAS | 0.210% | 10.5% | 2240 |
| SI@2019-11-07 | SI | 0.202% | 10.1% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01752 | 47.8% | 0.8376% | 4.2% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02071 | -39.9% | -0.8260% | -4.1% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02033 | 38.8% | -0.7879% | -4.0% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02197 | 35.8% | 0.7862% | 3.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.02071 | -37.4% | -0.7744% | -3.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01617 | 46.3% | -0.7493% | -3.8% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02120 | -33.7% | 0.7147% | 3.6% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 3.5% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01552 | -44.5% | 0.6909% | 3.5% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01851 | -35.2% | -0.6523% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.16 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **32,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
