# r2_an52_pt_batch_relative__u_mkt

As u, market + style neutralisation.

Family AN, catalogue idea AN52; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.51 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 19% / -65% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.28% / -1.37% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.70.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.48 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.01 | 0.23 |
| residual Sharpe after momentum and reversal | 0.51 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.41 |
| rank IC x 100 | 0.17 | 0.09 |
| IC t-stat | 1.66 | 0.81 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.41 |
| Sharpe, gross, best-net half-life | 0.46 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.21 |
| best-net half-life | 10 | 10 |
| style R² | 0.11 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.48 | **0.51** | -0.00 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.01 | 0.02 | 0.01 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.18 | 0.15 | -0.02 | -0.11 | -0.02 | -0.04 | -0.20 | 0.07 | -0.06 | -0.02 | 0.14 | -0.00 | 0.13 | 0.07 | 0.11 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.01 | -1.64% | 1.41% | 11.2% |
| 2 | -0.25 | 0.35 | -0.54% | 1.05% | 8.3% |
| 5 | -0.04 | 0.48 | -0.08% | 0.85% | 6.7% |
| 10 | 0.00 | 0.46 | 0.00% | 0.68% | 5.4% |
| 20 | -0.04 | 0.38 | -0.07% | 0.53% | 4.2% |
| 40 | -0.09 | 0.28 | -0.17% | 0.42% | 3.3% |
| 60 | -0.23 | 0.13 | -0.40% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.23 | 0.23 | 0.23 | 0.23 | 0.21 | 0.17 | 0.18 | 0.18 | 0.21 | 0.18 | 0.19 | 0.24 | 0.23 | 0.19 | 0.15 | 0.14 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.22 | 1.28 | 0.77 | 0.68 | -0.00 | 1.09 | 0.64 |
| 2023 | 0.11 | -0.41 | -0.95 | -0.80 | -1.60 | -0.24 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.48

- Top 1% of name-days: -56% of the gross P&L (19% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.81% against 1.02%).
- Against the market: long side 3.22% a year (Sharpe 1.17), short side -2.22% (Sharpe -0.97; positive = its names lagged the market); long share 321%. Raw: long 4.15%, short -3.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.13% | 0.14 | 0.15 |
| mid | 92% | 0.94% | 0.72 | 0.30 |
| high | -5% | -0.05% | -0.03 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAND@2017-11-10 | BAND | -0.323% | -31.7% | 501 |
| RNG@2013-09-27 | RNG | -0.302% | -29.6% | 501 |
| TWLO@2016-06-23 | TWLO | -0.280% | -27.6% | 501 |
| SI@2019-11-07 | SI | 0.252% | 24.8% | 314 |
| SNAP@2017-03-02 | SNAP | -0.238% | -23.4% | 501 |
| TPTX@2019-04-17 |  | 0.227% | 22.3% | 168 |
| SQ@2015-11-19 | SQ | 0.225% | 22.1% | 501 |
| ENPH@2012-03-30 | ENPH | -0.219% | -21.5% | 501 |
| U@2020-09-18 | U | -0.170% | -16.7% | 501 |
| WAL@2005-06-30 | WAL | 0.170% | 16.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00346 | 118.4% | 0.4090% | 20.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00357 | 81.7% | 0.2918% | 14.4% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00433 | 65.7% | 0.2847% | 14.1% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00440 | 60.7% | 0.2672% | 13.2% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00257 | 97.0% | -0.2489% | -12.3% |  |
| 2023-01-05 | SI@2019-11-07 | SI | 0.00474 | -42.7% | -0.2027% | -10.0% |  |
| 2022-03-16 | EPAM@2012-02-08 | EPAM | 0.00777 | 25.2% | 0.1957% | 9.7% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00375 | -50.6% | -0.1896% | -9.4% |  |
| 2022-02-25 | SQ@2015-11-19 | SQ | 0.00696 | 26.1% | 0.1820% | 9.0% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00398 | -45.7% | -0.1818% | -9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -6750% of the gross P&L (14% of the absolute contributions); top 10 names: -2159%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against 0.02%).
- Against the market: long side 3.68% a year (Sharpe 1.23), short side -3.67% (Sharpe -1.47; positive = its names lagged the market); long share 23201%. Raw: long 4.61%, short -4.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.03% | 0.02 | 0.15 |
| mid | 1752% | 0.43% | 0.30 | 0.30 |
| high | -1753% | -0.43% | -0.25 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | -0.295% | -1190.0% | 489 |
| SI@2019-11-07 | SI | 0.283% | 1141.2% | 159 |
| COUP@2016-10-06 | COUP | -0.280% | -1127.6% | 259 |
| TPTX@2019-04-17 | TPTX | 0.274% | 1102.8% | 93 |
| SNAP@2017-03-02 | SNAP | -0.273% | -1099.2% | 409 |
| SQ@2015-11-19 | SQ | 0.263% | 1058.8% | 494 |
| ENPH@2012-03-30 | ENPH | -0.260% | -1046.6% | 445 |
| BAND@2017-11-10 | BAND | -0.256% | -1032.0% | 453 |
| AR@2013-10-10 | AR | 0.230% | 926.6% | 474 |
| TWLO@2016-06-23 | TWLO | -0.221% | -892.6% | 486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00398 | 118.4% | 0.4708% | 954.2% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00528 | 60.7% | 0.3209% | 650.5% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00690 | -45.7% | -0.3154% | -639.2% |  |
| 2023-01-05 | SI@2019-11-07 | SI | 0.00606 | -42.7% | -0.2589% | -524.7% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00466 | -53.6% | -0.2494% | -505.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00241 | 97.0% | -0.2341% | -474.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00406 | -56.7% | -0.2300% | -466.3% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00494 | 46.5% | -0.2295% | -465.3% |  |
| 2022-03-16 | EPAM@2012-02-08 | EPAM | 0.00827 | 25.2% | 0.2083% | 422.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00253 | 81.7% | 0.2066% | 418.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **7,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
