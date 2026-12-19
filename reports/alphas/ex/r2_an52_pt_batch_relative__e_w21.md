# r2_an52_pt_batch_relative__e_w21

As e with rolling batches: the broker's route (c) changes in the same 2-digit SIC known in the last 21 sessions (through k), at least 4.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 25% / 61% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / -1.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.44 |
| residual Sharpe after momentum and reversal | 0.18 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.66 |
| rank IC x 100 | -0.00 | -0.00 |
| IC t-stat | -0.08 | -0.02 |
| P&L t-stat, gross, unsmoothed | 0.52 | 1.33 |
| Sharpe, gross, best-net half-life | 0.20 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.18** | -0.09 | 0.06 | 0.03 |
| unsmoothed (h0) | 0.19 | 0.15 | -0.06 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.04 | -0.03 | 0.07 | 0.00 | -0.12 | -0.08 | -0.02 | -0.09 | 0.01 | 0.08 | 0.00 | 0.04 | -0.08 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.19 | -0.71% | 1.22% | 9.7% |
| 2 | -0.15 | 0.14 | -0.55% | 0.88% | 7.0% |
| 5 | -0.27 | -0.01 | -0.93% | 0.71% | 5.6% |
| 10 | -0.30 | -0.08 | -1.03% | 0.59% | 4.7% |
| 20 | -0.25 | -0.05 | -0.83% | 0.49% | 3.9% |
| 40 | -0.12 | 0.08 | -0.35% | 0.38% | 3.1% |
| 60 | 0.00 | 0.20 | 0.01% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.00 | -0.02 | -0.06 | -0.04 | -0.06 | -0.04 | -0.04 | -0.04 | -0.04 | -0.02 | -0.00 | -0.01 | -0.02 | 0.01 | -0.01 | 0.04 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 2.15 | 1.88 | -1.43 | -1.69 | 2.15 | 1.88 |
| 2013 | 0.10 | -0.43 | -0.80 | 0.94 | -0.03 | -0.43 | -0.80 |
| 2014 | 0.17 | 0.84 | 0.49 | 1.76 | 1.35 | 0.84 | 0.49 |
| 2015 | 0.33 | 0.96 | 0.75 | 1.70 | 1.58 | 0.96 | 0.75 |
| 2016 | -0.31 | -0.13 | -0.24 | -0.09 | -0.27 | -0.13 | -0.24 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.23 | -0.55 | -0.70 | -1.10 | -1.46 | -0.55 | -0.70 |
| 2019 | 0.08 | 0.22 | -0.08 | 0.62 | 0.05 | 0.22 | -0.08 |
| 2020 | -0.17 | -0.40 | -0.67 | 0.97 | 0.29 | -0.40 | -0.67 |
| 2021 | 0.13 | 1.73 | 1.34 | 0.95 | 0.11 | 1.73 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: 24% of the gross P&L (25% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.86% against 0.57%).
- Against the market: long side 1.89% a year (Sharpe 0.57), short side -1.35% (Sharpe -0.39; positive = its names lagged the market); long share 349%. Raw: long 9.59%, short -9.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.08% | 0.04 | 0.10 |
| mid | 49% | 0.28% | 0.15 | 0.22 |
| high | 37% | 0.21% | 0.10 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADXS@2013-10-17 | ADXS | -0.431% | -75.3% | 203 |
| AVXS@2016-02-11 |  | -0.300% | -52.5% | 61 |
| ENDP@2004-01-02 | ENDP | 0.226% | 39.5% | 1109 |
| UAUA@2006-02-02 | UAL | -0.217% | -38.0% | 1624 |
| ESPR@2013-06-26 | ESPR | 0.208% | 36.4% | 1125 |
| TSO@2004-01-02 |  | 0.201% | 35.1% | 813 |
| MDV@2006-03-15 |  | 0.179% | 31.4% | 1063 |
| FGEN@2014-11-14 | FGEN | 0.170% | 29.6% | 556 |
| OKE@2004-01-02 | OKE | 0.158% | 27.6% | 1119 |
| BCEI@2011-12-15 |  | 0.157% | 27.4% | 1083 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.04071 | 81.6% | -3.3212% | -58.1% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | -0.08454 | 26.6% | -2.2497% | -39.4% |  |
| 2016-03-02 | ESPR@2013-06-26 | ESPR | 0.11558 | 17.5% | 2.0243% | 35.4% |  |
| 2016-03-08 | ESPR@2013-06-26 | ESPR | 0.10718 | -13.8% | -1.4743% | -25.8% |  |
| 2016-03-15 | FGEN@2014-11-14 | FGEN | 0.14003 | -10.5% | -1.4736% | -25.8% |  |
| 2016-03-08 | FGEN@2014-11-14 | FGEN | 0.14818 | -8.6% | -1.2787% | -22.4% |  |
| 2016-03-14 | ESPR@2013-06-26 | ESPR | 0.10580 | 10.7% | 1.1285% | 19.7% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.02867 | -39.2% | 1.1233% | 19.7% |  |
| 2016-03-15 | ESPR@2013-06-26 | ESPR | 0.10477 | -10.3% | -1.0832% | -19.0% |  |
| 2016-03-04 | ADXS@2013-10-17 | ADXS | -0.07932 | 12.6% | -1.0031% | -17.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 11% of the gross P&L (24% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.02% against 0.68%).
- Against the market: long side 1.31% a year (Sharpe 0.31), short side -0.62% (Sharpe -0.15; positive = its names lagged the market); long share 189%. Raw: long 8.28%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.06% | -0.03 | 0.07 |
| mid | -2% | -0.02% | -0.01 | 0.16 |
| high | 111% | 0.75% | 0.27 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.373% | 55.2% | 593 |
| ADXS@2013-10-17 | ADXS | -0.351% | -52.0% | 40 |
| AVXS@2016-02-11 | AVXS | -0.313% | -46.3% | 42 |
| REXX@2007-07-25 | REXX | 0.274% | 40.5% | 157 |
| DO@2004-01-02 | DO | 0.267% | 39.5% | 161 |
| EGN@2004-01-02 | EGN | 0.255% | 37.8% | 155 |
| JBX@2004-01-02 | JACK | 0.223% | 33.0% | 657 |
| RIG@2004-01-02 | RIG | -0.205% | -30.3% | 108 |
| GGC@2004-01-02 | AXLL | -0.197% | -29.2% | 82 |
| ANF@2004-01-02 | ANF | 0.195% | 28.8% | 350 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.03926 | 81.6% | -3.2026% | -47.4% |  |
| 2012-07-24 | GNTX@2004-01-02 | GNTX | 0.08442 | -29.1% | -2.4528% | -36.3% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | -0.08614 | 26.6% | -2.2921% | -33.9% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.05944 | 34.4% | 2.0475% | 30.3% |  |
| 2016-03-02 | ESPR@2013-06-26 | ESPR | 0.11234 | 17.5% | 1.9677% | 29.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03040 | 54.5% | -1.6554% | -24.5% |  |
| 2014-11-28 | BCEI@2011-12-15 | BCEI | -0.06573 | -23.7% | 1.5572% | 23.1% |  |
| 2016-03-15 | FGEN@2014-11-14 | FGEN | 0.13359 | -10.5% | -1.4059% | -20.8% |  |
| 2012-08-30 | FSLR@2006-11-17 | FSLR | -0.07372 | -18.7% | 1.3794% | 20.4% |  |
| 2016-03-08 | ESPR@2013-06-26 | ESPR | 0.09604 | -13.8% | -1.3211% | -19.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.02 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **93,333**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
