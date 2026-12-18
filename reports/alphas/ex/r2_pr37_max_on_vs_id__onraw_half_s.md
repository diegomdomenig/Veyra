# r2_pr37_max_on_vs_id__onraw_half_s

Minus overnight MAX in the less liquid half only.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 7.2% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.57% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.52 |
| residual Sharpe after momentum and reversal | 0.90 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.54 |
| rank IC x 100 | 0.11 | 0.03 |
| IC t-stat | 1.79 | 0.45 |
| P&L t-stat, gross, unsmoothed | 2.73 | 1.61 |
| Sharpe, gross, best-net half-life | 0.76 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.18 |
| best-net half-life | 10 | 10 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.90** | -0.04 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.92 | 0.90 | -0.04 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.13 | -0.08 | 0.09 | -0.04 | 0.08 | -0.18 | 0.07 | 0.06 | -0.11 | -0.05 | -0.03 | 0.01 | -0.04 | 0.02 | 0.13 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.92 | -0.85% | 2.26% | 17.9% |
| 2 | -0.04 | 0.84 | -0.08% | 1.37% | 10.9% |
| 5 | 0.11 | 0.83 | 0.21% | 1.09% | 8.7% |
| 10 | 0.16 | 0.76 | 0.31% | 0.91% | 7.2% |
| 20 | 0.12 | 0.61 | 0.23% | 0.74% | 5.8% |
| 40 | 0.07 | 0.49 | 0.15% | 0.59% | 4.7% |
| 60 | 0.05 | 0.43 | 0.10% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.09 | 0.09 | 0.05 | 0.08 | 0.02 | 0.02 | 0.01 | 0.00 | -0.00 | -0.03 | -0.03 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.34 | -1.38 | 0.34 | -1.38 | 0.00 | -0.74 |
| 2013 | -0.00 | -0.42 | -2.32 | -0.42 | -2.32 | 0.07 | -0.76 |
| 2014 | 0.33 | 1.99 | 0.21 | 1.99 | 0.21 | 2.34 | 1.60 |
| 2015 | -0.12 | 1.39 | -0.07 | 1.39 | -0.07 | 1.22 | 0.57 |
| 2016 | -0.05 | 0.37 | -1.13 | 0.37 | -1.13 | -0.24 | -0.86 |
| 2017 | -0.02 | -0.11 | -1.72 | -0.11 | -1.72 | 0.47 | -0.24 |
| 2018 | 0.29 | 3.35 | 1.83 | 3.35 | 1.83 | 3.03 | 2.35 |
| 2019 | 0.07 | 0.20 | -1.16 | 0.20 | -1.16 | 0.46 | -0.16 |
| 2020 | 0.67 | 2.56 | 1.61 | 2.56 | 1.61 | 1.20 | 0.79 |
| 2021 | -0.29 | -1.02 | -2.25 | -1.02 | -2.25 | -0.54 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.70% against 1.66%).
- Against the market: long side 0.96% a year (Sharpe 0.54), short side 0.71% (Sharpe 0.37; positive = its names lagged the market); long share 57%. Raw: long 8.83%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.55% | 0.37 | 0.66 |
| mid | 66% | 1.09% | 1.01 | 0.34 |
| high | 1% | 0.01% | 0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | 0.065% | 3.9% | 1568 |
| ZGNX@2010-11-23 | ZGNX | -0.055% | -3.3% | 1335 |
| ESPR@2013-06-26 | ESPR | -0.052% | -3.2% | 1204 |
| ASF@2004-01-02 | NSP | -0.051% | -3.0% | 2114 |
| PTCT@2013-06-20 | PTCT | 0.045% | 2.7% | 1203 |
| MGNX@2013-10-10 | MGNX | 0.044% | 2.7% | 1658 |
| ZONA@2004-01-02 | RPRX | 0.044% | 2.7% | 673 |
| ENTA@2013-03-21 | ENTA | -0.043% | -2.6% | 1952 |
| SSRI@2004-01-02 | SSRM | -0.042% | -2.5% | 2096 |
| STMP@2004-01-02 | STMP | 0.041% | 2.4% | 1053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00231 | 193.5% | -0.4466% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00251 | 172.2% | -0.4324% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00182 | 151.2% | 0.2745% | 1.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00263 | 96.0% | -0.2523% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00175 | 130.4% | 0.2286% | 1.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00238 | 89.7% | -0.2135% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00123 | 170.8% | -0.2109% | -1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00188 | 106.0% | -0.1990% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00190 | 99.8% | -0.1895% | -1.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00286 | -62.9% | 0.1797% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.17 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **19,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
