# r2_ea19_streak_break__fade21_k8

EA19 reversed (see __fade21) on beat runs of K >= 8 only (where the event study's rebound is); held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -137% / 25% / -7% |
| rank IC (1 session ahead), mean | -0.0080 |
| IC information ratio, annualised | -1.29 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0030 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | -0.10 |
| residual Sharpe after momentum and reversal | 0.45 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.39 |
| rank IC x 100 | -0.80 | -0.61 |
| IC t-stat | -2.38 | -2.00 |
| P&L t-stat, gross, unsmoothed | 0.06 | -0.35 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.45** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.02 | 0.17 | -0.02 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.11 | 0.00 | 0.04 | -0.02 | 0.01 | 0.03 | 0.13 | -0.04 | -0.00 | -0.09 | 0.06 | -0.10 | -0.02 | 0.06 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.02 | -0.81% | 0.77% | 6.1% |
| 2 | -0.36 | -0.01 | -0.73% | 0.63% | 5.0% |
| 5 | -0.16 | 0.18 | -0.33% | 0.60% | 4.7% |
| 10 | 0.08 | 0.42 | 0.17% | 0.60% | 4.8% |
| 20 | 0.04 | 0.34 | 0.11% | 0.56% | 4.4% |
| 40 | 0.04 | 0.30 | 0.07% | 0.30% | 2.4% |
| 60 | 0.17 | 0.44 | 0.31% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.80 | -0.84 | -0.75 | -0.67 | -0.76 | -0.60 | -0.72 | -0.79 | -0.73 | -0.40 | -0.37 | -0.44 | -0.32 | -0.10 | -0.06 | -0.40 | -0.48 | -0.53 | -0.46 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -2.21 | -0.71 | -0.91 | -1.36 | -1.72 | -0.71 | -0.91 |
| 2014 | -2.07 | -0.50 | -0.82 | -1.00 | -1.60 | -0.50 | -0.82 |
| 2015 | -0.07 | 1.58 | 1.31 | 0.56 | 0.06 | 1.58 | 1.31 |
| 2016 | -0.22 | -0.89 | -1.18 | -1.96 | -2.53 | -0.89 | -1.18 |
| 2017 | -2.04 | 0.83 | 0.54 | -0.42 | -0.99 | 0.83 | 0.54 |
| 2018 | -0.99 | 1.14 | 0.83 | 0.12 | -0.48 | 1.14 | 0.83 |
| 2019 | -1.04 | 1.13 | 0.79 | 0.38 | -0.18 | 1.13 | 0.79 |
| 2020 | 0.54 | 0.76 | 0.49 | 1.40 | 1.12 | 0.76 | 0.49 |
| 2021 | -0.65 | 0.09 | -0.20 | -0.56 | -0.96 | 0.09 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -137% of the gross P&L (25% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.73% against 0.79%).
- Against the market: long side 0.09% a year (Sharpe 0.08), short side 0.71% (Sharpe 0.40; positive = its names lagged the market); long share 11%. Raw: long 5.81%, short -5.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.25% | 0.20 | 0.30 |
| mid | 59% | 0.46% | 0.37 | 0.27 |
| high | 10% | 0.08% | 0.09 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SZI@2004-05-12 | XPO | -0.128% | -16.2% | 2051 |
| HRIw@2016-06-20 | HRI | -0.113% | -14.3% | 1111 |
| OSUR@2004-01-02 | OSUR | 0.103% | 13.0% | 1174 |
| TROX@2012-06-18 | TROX | -0.100% | -12.7% | 1543 |
| VSTM@2012-01-27 | VSTM | 0.095% | 12.0% | 104 |
| RBCN@2007-11-16 | RBCN | 0.091% | 11.5% | 225 |
| TTPH@2013-03-20 | TTPH | -0.089% | -11.3% | 329 |
| RGLS@2012-10-04 | RGLS | 0.087% | 11.0% | 345 |
| BCEI@2011-12-15 |  | 0.084% | 10.6% | 1313 |
| SGRY@2015-10-01 | SGRY | -0.080% | -10.1% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-08 | TXMD@2013-04-23 | TXMD | -0.02152 | 38.7% | -0.8340% | -10.6% |  |
| 2021-03-01 | CATS@2017-04-26 | OTRK | -0.01481 | -46.4% | 0.6866% | 8.7% |  |
| 2017-02-21 | TROX@2012-06-18 | TROX | -0.01788 | 35.0% | -0.6263% | -7.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00676 | -72.3% | 0.4885% | 6.2% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | -0.00773 | 49.6% | -0.3831% | -4.9% |  |
| 2018-09-25 | VSTM@2012-01-27 | VSTM | -0.01725 | -20.0% | 0.3447% | 4.4% |  |
| 2015-04-27 | RGLS@2012-10-04 | RGLS | -0.02060 | -16.6% | 0.3416% | 4.3% |  |
| 2017-08-03 | OSUR@2004-01-02 | OSUR | 0.02048 | 16.7% | 0.3415% | 4.3% |  |
| 2021-01-26 | CATS@2017-04-26 | OTRK | -0.01771 | 19.2% | -0.3403% | -4.3% |  |
| 2021-05-06 | AMRS@2010-09-28 | AMRS | -0.02063 | -16.2% | 0.3335% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -3269% of the gross P&L (49% of the absolute contributions); top 10 names: 650%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.03%).
- Against the market: long side 0.40% a year (Sharpe 0.31), short side -0.36% (Sharpe -0.15; positive = its names lagged the market); long share 925%. Raw: long 2.93%, short -2.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | 0.05% | 0.03 | 0.10 |
| mid | 1665% | 0.57% | 0.38 | 0.09 |
| high | -1706% | -0.59% | -0.64 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NCLH@2013-01-18 | NCLH | 0.122% | 353.6% | 696 |
| DYN@2012-10-03 | DYN | 0.114% | 330.7% | 335 |
| OXY@2004-01-02 | OXY | -0.111% | -324.0% | 711 |
| LXU@2004-01-02 | LXU | -0.111% | -322.5% | 369 |
| GPRE@2006-03-15 | GPRE | 0.111% | 321.9% | 620 |
| CXO@2007-08-03 | CXO | 0.108% | 313.0% | 626 |
| REVG@2017-01-27 | REVG | 0.107% | 310.4% | 220 |
| YELP@2012-03-02 | YELP | -0.105% | -306.6% | 711 |
| AGIO@2013-07-24 | AGIO | -0.105% | -305.3% | 661 |
| ASPS@2009-08-10 | ASPS | 0.096% | 278.9% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.02267 | 65.2% | -1.4774% | -429.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.02270 | 60.8% | -1.3806% | -401.8% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.02278 | -45.4% | 1.0345% | 301.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.01268 | 78.7% | -0.9981% | -290.5% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | -0.02336 | 39.1% | -0.9143% | -266.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01929 | 46.8% | -0.9035% | -262.9% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.02175 | -41.3% | 0.8990% | 261.6% |  |
| 2020-03-16 | XENT@2014-07-24 | XENT | -0.02206 | -40.1% | 0.8856% | 257.7% |  |
| 2020-03-17 | AGS@2018-01-26 | AGS | -0.02191 | -36.7% | 0.8053% | 234.3% |  |
| 2020-03-16 | PCR@2004-01-02 | TPC | -0.02085 | -36.0% | 0.7508% | 218.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.84 | -0.61 | -0.98 |

## Trials

Trials in this window, every evaluation counted: **50,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
