# r2_an34_pt_against_price__small

As main, ranks 1,001-2,000 only.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 23% / 44% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 1.91% |
| daily turnover | 2.6% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.74% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.00 |
| residual Sharpe after momentum and reversal | 0.30 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.65 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.67 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.02 |
| Sharpe, gross, best-net half-life | 0.38 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.30** | 0.09 | 0.12 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.04 | 0.10 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.08 | -0.01 | 0.03 | -0.04 | 0.05 | -0.12 | 0.03 | 0.00 | -0.06 | -0.06 | 0.01 | -0.07 | 0.05 | 0.04 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.10 | -0.31% | 0.95% | 7.6% |
| 2 | -0.23 | -0.13 | -1.62% | 0.65% | 5.2% |
| 5 | -0.22 | -0.14 | -1.55% | 0.50% | 3.9% |
| 10 | -0.10 | -0.03 | -0.68% | 0.41% | 3.3% |
| 20 | 0.12 | 0.18 | 0.75% | 0.34% | 2.7% |
| 40 | 0.21 | 0.28 | 1.36% | 0.32% | 2.6% |
| 60 | 0.31 | 0.38 | 1.91% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | 0.01 | -0.02 | 0.00 | -0.00 | 0.01 | 0.08 | 0.10 | 0.12 | 0.11 | 0.15 | 0.22 | 0.14 | 0.16 | 0.10 | 0.13 | 0.10 | 0.13 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.14 | 0.03 | -0.02 | 0.74 | 0.67 | 0.03 | -0.02 |
| 2013 | 0.21 | 0.90 | 0.77 | 1.20 | 0.88 | 0.90 | 0.77 |
| 2014 | 0.22 | 0.11 | -0.00 | -0.66 | -0.80 | 0.11 | -0.00 |
| 2015 | nan | 0.32 | 0.27 | n/a | n/a | 0.32 | 0.27 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | -0.33 | -0.09 | -0.16 | -1.17 | -1.35 | -0.09 | -0.16 |
| 2020 | -0.04 | 0.64 | 0.55 | 0.28 | 0.04 | 0.64 | 0.55 |
| 2021 | 0.05 | 1.25 | 1.12 | -0.13 | -0.34 | 1.25 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 46% of the gross P&L (23% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 2.21% against 2.37%).
- Against the market: long side 2.74% a year (Sharpe 0.46), short side -0.43% (Sharpe -0.08; positive = its names lagged the market); long share 119%. Raw: long 8.39%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.17% | -0.04 | 0.22 |
| mid | 119% | 2.82% | 0.62 | 0.26 |
| high | -12% | -0.28% | -0.15 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.655% | 27.6% | 574 |
| NUVA@2004-05-13 | NUVA | 0.584% | 24.7% | 601 |
| ASIA@2004-01-02 |  | -0.580% | -24.5% | 377 |
| TEN@2004-01-02 | TEN | 0.543% | 22.9% | 193 |
| HTI@2004-11-01 | HALO | -0.490% | -20.7% | 1054 |
| MPWR@2004-11-19 | MPWR | 0.464% | 19.6% | 651 |
| SMSC@2004-01-02 | SMSC | -0.441% | -18.6% | 127 |
| VC@2011-01-10 | VC | -0.404% | -17.1% | 574 |
| MDV@2006-03-15 | MDVN | 0.360% | 15.2% | 127 |
| VPHM@2004-01-02 |  | 0.348% | 14.7% | 215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-02 | SMSC@2004-01-02 | SMSC | -0.10142 | 38.8% | -3.9384% | -16.6% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | -0.18666 | -18.5% | 3.4573% | 14.6% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | -0.18770 | 14.7% | -2.7596% | -11.7% |  |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | 0.08283 | 33.1% | 2.7395% | 11.6% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.09607 | -27.8% | -2.6675% | -11.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.02684 | 95.9% | 2.5749% | 10.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.03633 | -64.1% | 2.3296% | 9.8% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | -0.18819 | 11.8% | -2.2215% | -9.4% |  |
| 2012-06-15 | ASIA@2004-01-02 | ASIA | -0.14075 | 15.4% | -2.1722% | -9.2% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.05208 | -36.7% | -1.9101% | -8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -173% of the gross P&L (14% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.37% against 0.70%).
- Against the market: long side 0.85% a year (Sharpe 0.13), short side -0.14% (Sharpe -0.02; positive = its names lagged the market); long share 120%. Raw: long 4.47%, short -3.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -131% | -0.92% | -0.22 | 0.10 |
| mid | 365% | 2.57% | 0.46 | 0.13 |
| high | -134% | -0.94% | -0.35 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.760% | 108.1% | 63 |
| ALLK@2018-07-19 | ALLK | -0.607% | -86.3% | 13 |
| AMHC@2004-01-02 | TVTY | 0.538% | 76.5% | 100 |
| IRTC@2016-10-20 | IRTC | 0.523% | 74.3% | 22 |
| HAQ.U@2005-07-29 | ALT | -0.478% | -68.0% | 52 |
| PETD@2004-01-02 | PDCE | -0.458% | -65.1% | 184 |
| SIG@2004-11-16 | SIG | -0.430% | -61.1% | 43 |
| RARE@2014-01-31 | RARE | -0.424% | -60.3% | 26 |
| XENT@2014-07-24 | XENT | 0.422% | 60.0% | 42 |
| ARCT@2017-11-16 | ARCT | -0.367% | -52.2% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.09298 | -89.9% | -8.3563% | -118.9% | yes |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.07144 | -48.2% | -3.4452% | -49.0% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.08928 | -38.1% | -3.3970% | -48.3% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.07523 | 40.2% | -3.0248% | -43.1% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.07433 | -40.2% | -2.9910% | -42.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.04603 | 62.4% | 2.8710% | 40.9% |  |
| 2020-01-10 | RARE@2014-01-31 | RARE | -0.12190 | 23.4% | -2.8517% | -40.6% |  |
| 2020-03-16 | BHVN@2017-05-04 | BHVN | 0.12477 | -22.7% | -2.8272% | -40.2% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.04548 | 56.7% | -2.5808% | -36.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.03994 | -64.1% | 2.5610% | 36.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.02 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **92,073**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
