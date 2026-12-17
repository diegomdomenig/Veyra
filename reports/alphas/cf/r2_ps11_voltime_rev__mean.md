# r2_ps11_voltime_rev__mean

PS11 main with ADV = 63-session mean dollar volume (a normal week then sums to about 5; the median makes it about 6).

Family PS, catalogue idea PS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.91 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 226% / 14% / -10% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 1.76% |
| beta to the equal-weighted market | 0.11 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.34.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 1.15 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 1.15 |
| residual Sharpe after momentum and reversal | 0.91 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 1.09 |
| rank IC x 100 | -0.23 | 0.31 |
| IC t-stat | -0.69 | 0.64 |
| P&L t-stat, gross, unsmoothed | 0.39 | 1.79 |
| Sharpe, gross, best-net half-life | 0.37 | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.00 |
| best-net half-life | 60 | 0 |
| style R² | 0.77 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.91** | -0.77 | 0.34 | 0.69 |
| unsmoothed (h0) | 0.27 | 0.55 | 0.00 | 0.85 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.50 | 0.10 | 0.02 | 0.01 | 0.49 | -0.73 | -0.24 | 0.08 | -0.55 | 0.06 | -0.09 | -0.27 | -0.14 | 0.04 | 0.77 | 0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 0.27 | -6.09% | 6.84% | 54.2% |
| 2 | -0.93 | 0.13 | -3.65% | 3.92% | 31.1% |
| 5 | -0.66 | 0.08 | -2.75% | 2.82% | 22.4% |
| 10 | -0.40 | 0.15 | -1.73% | 2.14% | 17.0% |
| 20 | -0.13 | 0.26 | -0.63% | 1.62% | 12.9% |
| 40 | 0.02 | 0.32 | 0.12% | 1.25% | 9.9% |
| 60 | 0.12 | 0.37 | 0.61% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.31 | -0.44 | -0.34 | -0.26 | -0.23 | -0.40 | -0.35 | -0.24 | -0.16 | -0.24 | -0.19 | -0.17 | -0.22 | -0.12 | -0.12 | -0.22 | -0.04 | 0.16 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.53 | -0.02 | -0.24 | -0.27 | -1.95 | -0.02 | -0.24 |
| 2023 | 0.07 | 0.94 | 0.63 | 1.07 | -1.36 | 0.94 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: 226% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.62% against 1.95%).
- Against the market: long side 0.17% a year (Sharpe 0.05), short side 1.76% (Sharpe 0.77; positive = its names lagged the market); long share 9%. Raw: long 1.01%, short 0.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.24% | -0.12 | 0.34 |
| mid | 71% | 1.38% | 0.69 | 0.34 |
| high | 41% | 0.80% | 0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.368% | 18.9% | 81 |
| RXDX@2021-03-12 |  | 0.235% | 12.1% | 187 |
| HCCHW@2018-07-18 | RDBX | 0.208% | 10.7% | 41 |
| PSAC@2020-09-02 | FFIE | -0.195% | -10.0% | 20 |
| HYFM@2020-12-10 | HYFM | -0.164% | -8.4% | 125 |
| SFIX@2017-11-17 | SFIX | -0.138% | -7.1% | 188 |
| VRM@2020-06-09 | VRM | -0.133% | -6.8% | 63 |
| MOTV@2004-06-25 | FRGE | -0.125% | -6.4% | 64 |
| RETA@2016-05-26 |  | -0.125% | -6.4% | 439 |
| EVA@2015-04-29 | EVA | -0.117% | -6.0% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00286 | 259.7% | 0.7415% | 19.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00230 | 165.7% | 0.3805% | 9.8% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00326 | 82.0% | 0.2673% | 6.9% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | 0.00633 | 32.0% | 0.2023% | 5.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00272 | -67.2% | -0.1827% | -4.7% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00244 | 66.5% | 0.1625% | 4.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00078 | 198.9% | -0.1549% | -4.0% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | 0.00651 | -23.7% | -0.1543% | -4.0% |  |
| 2022-06-07 | HCCHW@2018-07-18 | RDBX | 0.00497 | 27.6% | 0.1371% | 3.5% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00225 | -56.7% | -0.1278% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 108% of the gross P&L (10% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.61% against 0.99%).
- Against the market: long side 0.68% a year (Sharpe 0.34), short side 0.31% (Sharpe 0.18; positive = its names lagged the market); long share 68%. Raw: long 1.53%, short -0.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.30% | -0.22 | 0.34 |
| mid | 77% | 0.77% | 0.53 | 0.33 |
| high | 53% | 0.52% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.138% | -14.0% | 481 |
| RETA@2016-05-26 |  | 0.130% | 13.1% | 436 |
| SI@2019-11-07 | SI | -0.110% | -11.1% | 314 |
| BBIO@2019-06-27 | BBIO | 0.093% | 9.4% | 501 |
| FRC@2010-12-09 |  | -0.091% | -9.2% | 333 |
| AXSM@2015-11-19 | AXSM | 0.087% | 8.7% | 501 |
| PRVB@2018-07-24 |  | 0.076% | 7.7% | 80 |
| RUBI@2014-04-02 | MGNI | 0.076% | 7.7% | 501 |
| APPY@2007-08-28 | RIOT | -0.076% | -7.7% | 440 |
| PEGA@2004-01-02 | PEGA | 0.076% | 7.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00086 | 198.9% | 0.1702% | 8.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00060 | 259.7% | 0.1549% | 7.9% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00123 | 95.5% | 0.1178% | 6.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00068 | 165.7% | 0.1124% | 5.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00076 | 135.8% | -0.1031% | -5.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00082 | 118.4% | 0.0965% | 4.9% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00107 | 82.0% | 0.0878% | 4.5% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00127 | -61.8% | -0.0782% | -4.0% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00140 | 56.0% | 0.0782% | 4.0% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00108 | 69.4% | 0.0748% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.28 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
