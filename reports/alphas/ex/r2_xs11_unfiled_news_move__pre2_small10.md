# r2_xs11_unfiled_news_move__pre2_small10

As __pre2, small half only, 10 live names suffice.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.52 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.49 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 18% / 28% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 4.84% |
| daily turnover | 5.0% |
| cost-model cost a year | 10.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 5.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.08.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.43 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.01 | 0.32 |
| residual Sharpe after momentum and reversal | 0.52 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.32 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.46 | 0.74 |
| P&L t-stat, gross, unsmoothed | 0.02 | 1.09 |
| Sharpe, gross, best-net half-life | 0.53 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.31 |
| best-net half-life | 20 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.52** | -0.08 | 0.08 | 0.00 |
| unsmoothed (h0) | 0.01 | -0.01 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.06 | 0.02 | 0.02 | -0.03 | -0.02 | -0.01 | -0.03 | -0.02 | 0.03 | 0.04 | 0.08 | 0.04 | -0.08 | 0.01 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.01 | -0.08% | 0.09% | 0.7% |
| 2 | 0.17 | 0.25 | 0.86% | 0.36% | 2.8% |
| 5 | 0.35 | 0.42 | 2.21% | 0.37% | 2.9% |
| 10 | 0.29 | 0.36 | 2.51% | 0.52% | 4.1% |
| 20 | 0.46 | 0.53 | 4.84% | 0.63% | 5.0% |
| 40 | 0.08 | 0.16 | 0.81% | 0.62% | 4.9% |
| 60 | -0.02 | 0.06 | -0.22% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.09 | 0.08 | 0.00 | 0.19 | 0.01 | -0.07 | 0.06 | 0.02 | -0.06 | 0.03 | 0.17 | 0.13 | -0.16 | -0.14 | -0.02 | -0.03 | -0.01 | 0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.42 | 0.35 | n/a | n/a | 0.42 | 0.35 |
| 2013 | 1.47 | 0.02 | -0.03 | n/a | n/a | 0.02 | -0.03 |
| 2014 | -0.36 | -0.12 | -0.21 | n/a | n/a | -0.12 | -0.21 |
| 2015 | -0.24 | 2.20 | 2.08 | 1.00 | 0.92 | 2.20 | 2.08 |
| 2016 | 0.21 | 0.15 | 0.07 | -1.22 | -1.27 | 0.15 | 0.07 |
| 2017 | -0.07 | 0.71 | 0.63 | 1.00 | 0.94 | 0.71 | 0.63 |
| 2018 | 0.10 | 1.02 | 0.94 | 1.42 | 1.32 | 1.02 | 0.94 |
| 2019 | 0.09 | n/a | -1.00 | n/a | n/a | n/a | -1.00 |
| 2020 | 0.29 | 0.23 | 0.19 | -0.20 | -0.33 | 0.23 | 0.19 |
| 2021 | 0.03 | 0.74 | 0.66 | 1.29 | 1.20 | 0.74 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: 86% of the gross P&L (18% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 4.83% against 5.61%).
- Against the market: long side -0.16% a year (Sharpe -0.02), short side 5.79% (Sharpe 0.59; positive = its names lagged the market); long share -3%. Raw: long 5.22%, short 0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.38% | 0.04 | 0.31 |
| mid | 54% | 3.02% | 0.46 | 0.23 |
| high | 39% | 2.21% | 0.80 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WYNw@2006-07-19 | WYND | -1.078% | -19.2% | 51 |
| ATRA@2014-10-16 | ATRA | 0.998% | 17.8% | 250 |
| WWE@2004-01-02 | WWE | -0.978% | -17.4% | 256 |
| PKw@2016-12-13 | PK | 0.909% | 16.2% | 51 |
| USNA@2004-01-02 | USNA | 0.811% | 14.5% | 50 |
| NBIX@2004-01-02 | NBIX | 0.703% | 12.5% | 258 |
| TSRO@2012-06-28 | TSRO | 0.689% | 12.3% | 151 |
| FLXN@2014-02-12 | FLXN | 0.663% | 11.8% | 109 |
| MACK@2012-03-29 | MACK | -0.590% | -10.5% | 376 |
| ECYT@2011-02-04 | ECYT | -0.572% | -10.2% | 216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.08188 | 89.7% | 7.3442% | 13.1% |  |
| 2018-08-30 | INSY@2013-05-02 | INSY | -0.17059 | 34.0% | -5.8078% | -10.4% |  |
| 2017-11-24 | BPA@2004-01-02 | ANIP | -0.31669 | 17.7% | -5.6040% | -10.0% |  |
| 2017-04-26 | FLXN@2014-02-12 | FLXN | -0.22478 | -20.6% | 4.6411% | 8.3% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | -0.10846 | -39.9% | 4.3265% | 7.7% |  |
| 2016-11-03 | BPA@2004-01-02 | ANIP | -0.18495 | -23.3% | 4.3178% | 7.7% |  |
| 2020-03-25 | PKw@2016-12-13 | PK | 0.21680 | 18.4% | 3.9809% | 7.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.04341 | 88.3% | 3.8348% | 6.8% |  |
| 2020-03-26 | WYNw@2006-07-19 | WYND | -0.21647 | 17.5% | -3.7904% | -6.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.04675 | 78.7% | 3.6798% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -2367% of the gross P&L (18% of the absolute contributions); top 10 names: -998%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.01%).
- Against the market: long side 0.10% a year (Sharpe 0.09), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 1061%. Raw: long -0.05%, short 0.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 644% | 0.06% | 0.13 | 0.00 |
| mid | -242% | -0.02% | -0.02 | 0.00 |
| high | -302% | -0.03% | -0.19 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INVN@2011-11-16 | INVN | -0.363% | -3766.2% | 4 |
| USNA@2004-01-02 | USNA | 0.185% | 1922.9% | 2 |
| PENN@2004-01-02 | PENN | 0.148% | 1535.5% | 4 |
| PKw@2016-12-13 | PK | -0.137% | -1421.7% | 1 |
| ATNX@2017-06-14 | ATNX | -0.121% | -1257.3% | 1 |
| RDUS@2014-06-06 | RDUS | -0.114% | -1182.4% | 8 |
| CLVS@2011-11-16 | CLVS | 0.088% | 917.9% | 4 |
| SAGE@2014-07-18 | SAGE | 0.081% | 837.5% | 5 |
| LJPC@2004-01-02 | LJPC | 0.071% | 731.6% | 1 |
| MDCO@2004-01-02 | MDCO | 0.066% | 684.0% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-21 | INVN@2011-11-16 | INVN | -0.19603 | 17.6% | -3.4541% | -3588.2% |  |
| 2020-04-02 | USNA@2004-01-02 | USNA | 0.18932 | 13.4% | 2.5441% | 2642.8% |  |
| 2020-03-27 | PKw@2016-12-13 | PK | 0.11921 | -11.5% | -1.3685% | -1421.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.23 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **17,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
