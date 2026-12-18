# r2_fs77_cfo_reclass_up__q_res

Interim periods, residualised among event names on accruals and on cfo_ttm / assets (other names 0).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.66 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.61 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 44% / 65% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 1.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.64 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.64 |
| residual Sharpe after momentum and reversal | 0.66 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.64 |
| rank IC x 100 | 0.02 | 0.14 |
| IC t-stat | 0.12 | 0.85 |
| P&L t-stat, gross, unsmoothed | 1.82 | 2.07 |
| Sharpe, gross, best-net half-life | 0.65 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.47 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.65 | **0.66** | -0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.54 | -0.05 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | -0.02 | -0.02 | 0.06 | 0.02 | -0.06 | 0.01 | -0.02 | -0.02 | 0.05 | 0.03 | 0.05 | -0.02 | -0.08 | 0.02 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.56 | 0.84% | 0.56% | 4.5% |
| 2 | 0.31 | 0.55 | 0.94% | 0.46% | 3.7% |
| 5 | 0.31 | 0.52 | 0.91% | 0.41% | 3.3% |
| 10 | 0.38 | 0.58 | 1.11% | 0.38% | 3.0% |
| 20 | 0.40 | 0.60 | 1.18% | 0.36% | 2.8% |
| 40 | 0.45 | 0.65 | 1.31% | 0.34% | 2.7% |
| 60 | 0.45 | 0.64 | 1.28% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.00 | 0.04 | 0.00 | -0.03 | 0.03 | 0.09 | 0.16 | 0.15 | 0.11 | 0.15 | 0.14 | 0.17 | 0.11 | 0.07 | 0.06 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.04 | -0.24 | 0.11 | -0.29 | 0.04 | -0.24 |
| 2013 | 0.32 | 2.45 | 2.20 | 2.75 | 2.39 | 2.45 | 2.20 |
| 2014 | -0.15 | 0.86 | 0.59 | 0.50 | 0.13 | 0.86 | 0.59 |
| 2015 | 0.40 | 0.80 | 0.58 | 0.59 | 0.27 | 0.80 | 0.58 |
| 2016 | -0.11 | 1.44 | 1.22 | 2.05 | 1.74 | 1.44 | 1.22 |
| 2017 | 1.07 | 0.21 | -0.05 | -0.93 | -1.29 | 0.21 | -0.05 |
| 2018 | 0.55 | -0.76 | -0.97 | -1.06 | -1.29 | -0.76 | -0.97 |
| 2019 | -0.82 | 0.79 | 0.63 | 0.55 | 0.32 | 0.79 | 0.63 |
| 2020 | -0.75 | -0.20 | -0.36 | 0.13 | -0.07 | -0.20 | -0.36 |
| 2021 | -0.31 | 1.36 | 1.20 | 0.99 | 0.77 | 1.36 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.65

- Top 1% of name-days: 51% of the gross P&L (44% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.74% against 1.88%).
- Against the market: long side 0.60% a year (Sharpe 0.29), short side 1.28% (Sharpe 0.51; positive = its names lagged the market); long share 32%. Raw: long 8.61%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.22% | 0.61 | 0.31 |
| mid | 48% | 0.90% | 0.46 | 0.31 |
| high | -13% | -0.24% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.435% | 23.1% | 1780 |
| RUN@2015-08-05 | RUN | -0.362% | -19.2% | 1151 |
| CWH@2016-10-07 | CWH | 0.326% | 17.3% | 921 |
| PETD@2004-01-02 | PDCE | 0.319% | 16.9% | 2326 |
| DVN@2004-01-02 | DVN | 0.282% | 15.0% | 2368 |
| BCEI@2011-12-15 |  | 0.256% | 13.6% | 1349 |
| PZZA@2004-01-02 | PZZA | -0.213% | -11.3% | 2368 |
| CATS@2017-04-26 | OTRK | 0.190% | 10.1% | 315 |
| CURO@2017-12-07 | CURO | -0.186% | -9.9% | 169 |
| AMD@2004-01-02 | AMD | 0.179% | 9.5% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.01941 | 47.8% | 0.9283% | 4.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02574 | -33.7% | 0.8675% | 4.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02190 | 38.8% | -0.8490% | -4.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02206 | -37.4% | 0.8251% | 4.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01748 | 46.3% | -0.8101% | -4.3% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02029 | -39.9% | -0.8094% | -4.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03258 | -24.7% | 0.8051% | 4.3% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03305 | -23.2% | 0.7677% | 4.1% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02348 | -31.0% | 0.7286% | 3.9% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.03337 | -19.4% | 0.6491% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 56% of the gross P&L (46% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.59% against 1.63%).
- Against the market: long side 0.35% a year (Sharpe 0.15), short side 1.29% (Sharpe 0.52; positive = its names lagged the market); long share 21%. Raw: long 8.28%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.42% | 0.68 | 0.30 |
| mid | 29% | 0.48% | 0.25 | 0.29 |
| high | -17% | -0.27% | -0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | 0.437% | 26.8% | 841 |
| PETD@2004-01-02 | PDCE | 0.354% | 21.7% | 2246 |
| DVN@2004-01-02 | DVN | 0.353% | 21.6% | 2288 |
| UNT@2004-01-02 | UNT | 0.332% | 20.3% | 1700 |
| RUN@2015-08-05 | RUN | -0.258% | -15.8% | 1071 |
| LC@2014-12-11 | LC | 0.239% | 14.6% | 819 |
| PZZA@2004-01-02 | PZZA | -0.229% | -14.0% | 2288 |
| CATS@2017-04-26 | OTRK | 0.223% | 13.7% | 315 |
| ESV@2004-01-02 |  | -0.185% | -11.4% | 1511 |
| R@2004-01-02 | R | 0.179% | 11.0% | 2288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02199 | -39.9% | -0.8773% | -5.4% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02426 | 35.8% | 0.8683% | 5.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01738 | 47.8% | 0.8312% | 5.1% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02217 | -37.4% | 0.8293% | 5.1% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02056 | 38.8% | -0.7969% | -4.9% |  |
| 2017-12-01 | AMWD@2004-01-02 | AMWD | -0.02565 | 28.2% | -0.7237% | -4.4% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02119 | -33.7% | 0.7142% | 4.4% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01570 | -44.5% | 0.6991% | 4.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02754 | -24.7% | 0.6806% | 4.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01460 | 46.3% | -0.6766% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.02 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **32,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
