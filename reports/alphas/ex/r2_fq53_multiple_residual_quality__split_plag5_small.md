# r2_fq53_multiple_residual_quality__split_plag5_small

__split_plag5 outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 13% / -13% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.45 |
| residual Sharpe after momentum and reversal | 0.72 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.38 |
| rank IC x 100 | 0.05 | -0.09 |
| IC t-stat | 0.66 | -1.08 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.32 |
| Sharpe, gross, best-net half-life | 0.35 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.19 |
| best-net half-life | 5 | 2 |
| style R² | 0.41 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.72** | -0.28 | -0.13 | 0.18 |
| unsmoothed (h0) | 0.39 | 0.72 | -0.28 | -0.13 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.37 | 0.02 | 0.05 | -0.13 | -0.43 | 0.07 | -0.36 | 0.09 | 0.21 | 0.28 | 0.42 | 0.41 | -0.20 | 0.41 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.39 | 0.05% | 0.95% | 7.6% |
| 2 | 0.12 | 0.37 | 0.37% | 0.54% | 4.3% |
| 5 | 0.14 | 0.35 | 0.43% | 0.43% | 3.4% |
| 10 | 0.14 | 0.34 | 0.43% | 0.38% | 3.0% |
| 20 | 0.13 | 0.32 | 0.41% | 0.35% | 2.8% |
| 40 | 0.12 | 0.31 | 0.38% | 0.33% | 2.6% |
| 60 | 0.09 | 0.27 | 0.28% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.03 | 0.03 | 0.04 | 0.03 | 0.02 | 0.03 | 0.03 | 0.00 | -0.01 | 0.01 | 0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.67 | 1.14 | 1.67 | 1.14 | 1.34 | 1.06 |
| 2013 | 0.18 | 0.67 | 0.17 | 0.67 | 0.17 | 0.52 | 0.24 |
| 2014 | 0.24 | 1.99 | 1.56 | 1.99 | 1.56 | 1.95 | 1.70 |
| 2015 | -0.09 | 1.26 | 0.81 | 1.26 | 0.81 | 1.14 | 0.89 |
| 2016 | 0.48 | 2.37 | 1.93 | 2.37 | 1.93 | 2.22 | 1.97 |
| 2017 | -0.30 | -0.86 | -1.23 | -0.86 | -1.23 | -1.01 | -1.23 |
| 2018 | -0.00 | 0.05 | -0.32 | 0.05 | -0.32 | 0.12 | -0.10 |
| 2019 | -0.23 | -0.40 | -0.74 | -0.40 | -0.74 | -0.56 | -0.76 |
| 2020 | -0.27 | -2.12 | -2.46 | -2.12 | -2.46 | -1.87 | -2.07 |
| 2021 | 0.11 | 1.01 | 0.74 | 1.01 | 0.74 | 0.99 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -88% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.36% against 1.26%).
- Against the market: long side 1.30% a year (Sharpe 0.44), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 9.15%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.04 | 0.63 |
| mid | 69% | 0.86% | 0.45 | 0.34 |
| high | 25% | 0.31% | 0.36 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.215% | -17.1% | 562 |
| ASF@2004-01-02 | NSP | 0.111% | 8.9% | 2021 |
| FLGT@2016-09-29 | FLGT | -0.110% | -8.8% | 441 |
| BLNK@2018-02-14 | BLNK | -0.103% | -8.2% | 333 |
| BOOT@2014-10-30 | BOOT | -0.102% | -8.1% | 1471 |
| ZOLT@2004-01-02 |  | -0.096% | -7.6% | 543 |
| KPTI@2013-11-06 | KPTI | 0.089% | 7.1% | 1688 |
| MOXC@2016-11-15 | MOXC | 0.089% | 7.1% | 52 |
| USNA@2004-01-02 | USNA | 0.089% | 7.1% | 2431 |
| NUVA@2004-05-13 | NUVA | 0.084% | 6.7% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00662 | 168.1% | -1.1121% | -8.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00499 | 151.2% | -0.7552% | -6.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00387 | 170.8% | 0.6616% | 5.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01441 | 38.4% | -0.5538% | -4.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00716 | 76.3% | -0.5467% | -4.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00741 | 52.5% | -0.3889% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00163 | 230.9% | 0.3773% | 3.0% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00674 | -55.6% | 0.3746% | 3.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00646 | -55.7% | 0.3596% | 2.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00437 | -81.4% | -0.3560% | -2.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.01 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **69,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
