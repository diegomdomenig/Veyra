# r2_fs77_cfo_reclass_up__nofloor

The catalogue formula as first run: the main score without the 10-name floor (any session with one event name holds a book).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.72 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.67 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 151% / 42% / 77% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.81 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.54 | 0.63 |
| residual Sharpe after momentum and reversal | 0.72 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.79 |
| rank IC x 100 | 0.02 | 0.19 |
| IC t-stat | 0.13 | 1.35 |
| P&L t-stat, gross, unsmoothed | 1.79 | 2.05 |
| Sharpe, gross, best-net half-life | 0.69 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.63 |
| best-net half-life | 20 | 10 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.69 | **0.72** | -0.06 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.55 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.01 | -0.05 | 0.05 | 0.02 | -0.06 | 0.01 | -0.03 | 0.01 | 0.09 | 0.04 | 0.09 | -0.02 | -0.08 | 0.03 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.54 | 0.78% | 0.47% | 3.7% |
| 2 | 0.35 | 0.58 | 0.97% | 0.40% | 3.1% |
| 5 | 0.39 | 0.61 | 1.09% | 0.37% | 3.0% |
| 10 | 0.47 | 0.68 | 1.29% | 0.35% | 2.8% |
| 20 | 0.48 | 0.69 | 1.32% | 0.34% | 2.7% |
| 40 | 0.46 | 0.67 | 1.22% | 0.33% | 2.6% |
| 60 | 0.37 | 0.59 | 0.95% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.05 | 0.03 | 0.05 | 0.04 | 0.03 | 0.04 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.08 | 0.04 | 0.03 | 0.02 | 0.01 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -0.99 | -1.25 | -0.79 | -1.10 | -0.99 | -1.25 |
| 2013 | -0.02 | 3.50 | 3.24 | 3.22 | 2.91 | 3.50 | 3.24 |
| 2014 | 0.22 | 1.05 | 0.77 | 1.38 | 1.03 | 1.05 | 0.77 |
| 2015 | 0.04 | -0.55 | -0.78 | -0.32 | -0.58 | -0.55 | -0.78 |
| 2016 | 0.18 | 1.54 | 1.30 | 1.31 | 1.04 | 1.54 | 1.30 |
| 2017 | 1.03 | 1.09 | 0.78 | 0.54 | 0.18 | 1.09 | 0.78 |
| 2018 | 0.60 | -0.85 | -1.08 | -0.60 | -0.91 | -0.85 | -1.08 |
| 2019 | -0.84 | 0.62 | 0.41 | 0.09 | -0.14 | 0.62 | 0.41 |
| 2020 | -0.04 | 0.26 | 0.10 | -0.01 | -0.21 | 0.26 | 0.10 |
| 2021 | -0.87 | 2.06 | 1.87 | 1.60 | 1.39 | 2.06 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.69

- Top 1% of name-days: 151% of the gross P&L (42% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.80% against 1.90%).
- Against the market: long side 1.03% a year (Sharpe 0.46), short side 0.90% (Sharpe 0.39; positive = its names lagged the market); long share 53%. Raw: long 8.78%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.58% | 0.84 | 0.32 |
| mid | 3% | 0.06% | 0.04 | 0.31 |
| high | 13% | 0.26% | 0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.438% | 23.0% | 1885 |
| DVN@2004-01-02 | DVN | 0.378% | 19.9% | 2473 |
| RUN@2015-08-05 | RUN | -0.297% | -15.6% | 1256 |
| AMD@2004-01-02 | AMD | 0.264% | 13.9% | 1488 |
| PETD@2004-01-02 | PDCE | 0.241% | 12.6% | 2431 |
| PZZA@2004-01-02 | PZZA | -0.213% | -11.2% | 2473 |
| LC@2014-12-11 | LC | 0.177% | 9.3% | 819 |
| BCEI@2011-12-15 |  | 0.164% | 8.6% | 1356 |
| MUR@2004-01-02 | MUR | 0.161% | 8.4% | 2473 |
| EXAS@2004-01-02 | EXAS | 0.160% | 8.4% | 2425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03231 | -24.7% | 0.7984% | 4.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01973 | 38.8% | -0.7649% | -4.0% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02202 | -33.7% | 0.7423% | 3.9% |  |
| 2019-02-21 | TTC@2004-01-02 | TTC | -0.10005 | 7.0% | -0.6960% | -3.7% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01714 | -39.7% | 0.6799% | 3.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01679 | -39.9% | -0.6698% | -3.5% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02873 | -23.2% | 0.6674% | 3.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01340 | 47.8% | 0.6408% | 3.4% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02024 | -31.0% | 0.6282% | 3.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01338 | 46.3% | -0.6200% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 172% of the gross P&L (43% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.42% against 1.49%).
- Against the market: long side 0.55% a year (Sharpe 0.24), short side 0.96% (Sharpe 0.41; positive = its names lagged the market); long share 36%. Raw: long 7.43%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 1.36% | 0.71 | 0.31 |
| mid | 27% | 0.41% | 0.22 | 0.31 |
| high | -19% | -0.28% | -0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.379% | 25.4% | 1845 |
| PETD@2004-01-02 | PDCE | 0.288% | 19.3% | 2391 |
| RUN@2015-08-05 | RUN | -0.272% | -18.3% | 1216 |
| LC@2014-12-11 | LC | 0.261% | 17.5% | 819 |
| PZZA@2004-01-02 | PZZA | -0.230% | -15.4% | 2433 |
| TTC@2004-01-02 | TTC | 0.227% | 15.2% | 2433 |
| AMD@2004-01-02 | AMD | 0.221% | 14.8% | 1448 |
| TSLA@2010-06-29 | TSLA | 0.186% | 12.5% | 2394 |
| EBIX@2004-01-02 | EBIX | 0.182% | 12.2% | 2381 |
| EXAS@2004-01-02 | EXAS | 0.177% | 11.9% | 2385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-04 | TTC@2004-01-02 | TTC | -0.29787 | -3.8% | 1.1442% | 7.7% |  |
| 2018-12-26 | TTC@2004-01-02 | TTC | -0.29588 | 3.7% | -1.0839% | -7.3% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 4.8% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01680 | -42.5% | -0.7139% | -4.8% |  |
| 2018-12-06 | TTC@2004-01-02 | TTC | -0.29566 | -2.4% | 0.7096% | 4.8% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 4.7% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01665 | -39.7% | 0.6604% | 4.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01353 | 47.8% | 0.6468% | 4.3% |  |
| 2018-12-17 | TTC@2004-01-02 | TTC | -0.29490 | -2.2% | 0.6385% | 4.3% |  |
| 2018-11-16 | GFF@2004-01-02 | GFF | 0.07135 | 8.9% | 0.6366% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.03 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **31,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
