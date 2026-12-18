# r2_fs77_cfo_reclass_up__t10

As the main score, event threshold 0.1% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.54 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.52 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 37% / 74% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.62 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.34 | 0.47 |
| residual Sharpe after momentum and reversal | 0.54 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.58 |
| rank IC x 100 | 0.09 | 0.22 |
| IC t-stat | 0.58 | 1.67 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.52 |
| Sharpe, gross, best-net half-life | 0.56 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.54** | -0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.34 | 0.28 | -0.02 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | 0.08 | -0.08 | 0.04 | 0.05 | -0.01 | -0.04 | -0.01 | 0.00 | 0.05 | 0.01 | 0.06 | -0.03 | -0.03 | 0.03 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.34 | 0.12% | 0.41% | 3.3% |
| 2 | 0.10 | 0.36 | 0.22% | 0.36% | 2.8% |
| 5 | 0.14 | 0.39 | 0.31% | 0.34% | 2.7% |
| 10 | 0.18 | 0.43 | 0.40% | 0.33% | 2.6% |
| 20 | 0.25 | 0.50 | 0.57% | 0.31% | 2.5% |
| 40 | 0.31 | 0.56 | 0.68% | 0.30% | 2.4% |
| 60 | 0.29 | 0.54 | 0.62% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.11 | 0.10 | 0.11 | 0.10 | 0.10 | 0.13 | 0.12 | 0.14 | 0.16 | 0.16 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | -1.49 | -1.77 | -1.32 | -1.68 | -1.49 | -1.77 |
| 2013 | 0.09 | 3.50 | 3.19 | 2.95 | 2.60 | 3.50 | 3.19 |
| 2014 | 0.40 | 0.24 | -0.09 | 0.50 | 0.09 | 0.24 | -0.09 |
| 2015 | 0.71 | -0.21 | -0.48 | -0.33 | -0.65 | -0.21 | -0.48 |
| 2016 | 0.17 | 1.09 | 0.80 | 0.80 | 0.47 | 1.09 | 0.80 |
| 2017 | 1.07 | 1.75 | 1.39 | 1.52 | 1.11 | 1.75 | 1.39 |
| 2018 | 0.51 | -1.25 | -1.55 | -1.01 | -1.34 | -1.25 | -1.55 |
| 2019 | -0.86 | 0.64 | 0.43 | 0.36 | 0.15 | 0.64 | 0.43 |
| 2020 | -0.05 | 0.14 | -0.05 | -0.31 | -0.54 | 0.14 | -0.05 |
| 2021 | -0.83 | 1.79 | 1.58 | 1.22 | 0.99 | 1.79 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: 84% of the gross P&L (37% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.11% against 1.23%).
- Against the market: long side 0.59% a year (Sharpe 0.32), short side 0.64% (Sharpe 0.33; positive = its names lagged the market); long share 48%. Raw: long 8.45%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.03% | 0.69 | 0.30 |
| mid | 25% | 0.31% | 0.21 | 0.31 |
| high | -9% | -0.12% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.347% | 28.2% | 1880 |
| DVN@2004-01-02 | DVN | 0.244% | 19.9% | 2468 |
| AMD@2004-01-02 | AMD | 0.228% | 18.5% | 1483 |
| RUN@2015-08-05 | RUN | -0.215% | -17.5% | 1251 |
| PETD@2004-01-02 | PDCE | 0.169% | 13.8% | 2426 |
| PZZA@2004-01-02 | PZZA | -0.146% | -11.9% | 2468 |
| BCEI@2011-12-15 |  | 0.145% | 11.8% | 1350 |
| CWH@2016-10-07 | CWH | 0.137% | 11.1% | 1021 |
| EBIX@2004-01-02 | EBIX | 0.131% | 10.6% | 2416 |
| BANF@2004-01-05 | BANF | -0.131% | -10.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02534 | -24.7% | 0.6261% | 5.1% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01766 | -33.7% | 0.5951% | 4.9% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02418 | -23.2% | 0.5618% | 4.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01389 | 38.8% | -0.5382% | -4.4% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01304 | -39.7% | 0.5171% | 4.2% |  |
| 2020-03-24 | GTLS@2006-07-26 | GTLS | 0.01461 | 35.0% | 0.5110% | 4.2% |  |
| 2020-03-18 | GTLS@2006-07-26 | GTLS | 0.01476 | -34.5% | -0.5094% | -4.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01040 | 47.8% | 0.4971% | 4.1% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.02528 | -19.4% | 0.4918% | 4.0% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01229 | -39.9% | -0.4903% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 85% of the gross P&L (38% of the absolute contributions); top 10 names: 139%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.73% against 0.77%).
- Against the market: long side -0.12% a year (Sharpe -0.06), short side 0.91% (Sharpe 0.47; positive = its names lagged the market); long share -15%. Raw: long 7.35%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 0.91% | 0.60 | 0.30 |
| mid | 25% | 0.20% | 0.13 | 0.30 |
| high | -43% | -0.33% | -0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.294% | 38.0% | 1800 |
| PETD@2004-01-02 | PDCE | 0.205% | 26.5% | 2346 |
| RUN@2015-08-05 | RUN | -0.195% | -25.2% | 1171 |
| LC@2014-12-11 | LC | 0.194% | 25.1% | 819 |
| AMD@2004-01-02 | AMD | 0.190% | 24.5% | 1403 |
| PZZA@2004-01-02 | PZZA | -0.173% | -22.4% | 2388 |
| TSLA@2010-06-29 | TSLA | 0.145% | 18.8% | 2349 |
| CATS@2017-04-26 | OTRK | 0.142% | 18.4% | 315 |
| EBIX@2004-01-02 | EBIX | 0.137% | 17.7% | 2336 |
| SI@2019-11-07 | SI | 0.132% | 17.0% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.01489 | 51.9% | -0.7723% | -10.0% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01180 | 58.6% | 0.6916% | 8.9% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02251 | -24.7% | 0.5562% | 7.2% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01570 | -33.7% | 0.5291% | 6.8% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01232 | -42.5% | -0.5236% | -6.8% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.01083 | 45.1% | 0.4888% | 6.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01016 | 47.8% | 0.4858% | 6.3% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01057 | -44.5% | 0.4704% | 6.1% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01005 | 46.3% | -0.4659% | -6.0% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01160 | -39.9% | -0.4628% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.04 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **32,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
