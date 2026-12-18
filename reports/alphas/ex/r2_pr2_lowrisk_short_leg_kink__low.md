# r2_pr2_lowrisk_short_leg_kink__low

Mirror: the bottom-quintile hinges (kink at 0.2), summed: long the safest.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 342% / 12% / 20% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.41 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | -0.02 |
| residual Sharpe after momentum and reversal | 0.05 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.01 |
| rank IC x 100 | -0.20 | -0.08 |
| IC t-stat | -2.41 | -0.61 |
| P&L t-stat, gross, unsmoothed | 0.79 | -0.06 |
| Sharpe, gross, best-net half-life | 0.17 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.44 |
| best-net half-life | 10 | 10 |
| style R² | 0.33 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.05** | -0.06 | 0.20 | 0.23 |
| unsmoothed (h0) | 0.33 | 0.05 | -0.06 | 0.20 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.09 | -0.05 | -0.25 | 0.22 | -0.26 | -0.34 | 0.00 | -0.16 | -0.12 | 0.23 | 0.14 | 0.09 | 0.03 | -0.17 | 0.33 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.33 | -1.73% | 2.03% | 16.1% |
| 2 | -0.59 | 0.28 | -0.91% | 1.09% | 8.7% |
| 5 | -0.45 | 0.25 | -0.66% | 0.79% | 6.2% |
| 10 | -0.40 | 0.17 | -0.60% | 0.61% | 4.8% |
| 20 | -0.46 | 0.01 | -0.71% | 0.47% | 3.8% |
| 40 | -0.53 | -0.14 | -0.87% | 0.38% | 3.0% |
| 60 | -0.56 | -0.20 | -0.94% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.22 | -0.21 | -0.17 | -0.19 | -0.18 | -0.20 | -0.20 | -0.20 | -0.24 | -0.24 | -0.25 | -0.23 | -0.22 | -0.21 | -0.22 | -0.25 | -0.25 | -0.24 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.58 | -2.09 | -0.58 | -2.09 | -0.50 | -1.03 |
| 2013 | -0.24 | -1.29 | -3.25 | -1.29 | -3.25 | -1.88 | -2.58 |
| 2014 | -0.01 | 0.25 | -1.91 | 0.25 | -1.91 | 0.56 | -0.15 |
| 2015 | 0.07 | 0.83 | -0.99 | 0.83 | -0.99 | 1.47 | 0.82 |
| 2016 | 0.33 | 2.06 | 0.17 | 2.06 | 0.17 | 2.00 | 1.37 |
| 2017 | -0.60 | -0.47 | -2.42 | -0.47 | -2.42 | -0.43 | -1.09 |
| 2018 | -0.35 | -0.28 | -1.93 | -0.28 | -1.93 | 0.09 | -0.46 |
| 2019 | -0.19 | 0.71 | -1.27 | 0.71 | -1.27 | 0.40 | -0.33 |
| 2020 | -0.28 | 1.39 | 0.69 | 1.39 | 0.69 | 0.56 | 0.12 |
| 2021 | -0.47 | -0.55 | -1.95 | -0.55 | -1.95 | -0.63 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 342% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.50% against 0.54%).
- Against the market: long side 0.70% a year (Sharpe 0.56), short side -0.14% (Sharpe -0.17; positive = its names lagged the market); long share 124%. Raw: long 8.55%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 248% | 1.35% | 0.75 | 0.35 |
| mid | -99% | -0.54% | -0.45 | 0.32 |
| high | -49% | -0.27% | -0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.036% | 6.7% | 985 |
| WTW@2004-01-02 | WW | -0.036% | -6.6% | 2411 |
| MED@2004-01-02 | MED | -0.031% | -5.8% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.030% | 5.5% | 2517 |
| CMN@2004-01-02 |  | 0.030% | 5.4% | 2389 |
| PEGA@2004-01-02 | PEGA | 0.028% | 5.1% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.027% | 5.0% | 1780 |
| SIVB@2004-01-02 | SIVB | -0.027% | -5.0% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.026% | 4.9% | 2517 |
| TPL@2004-01-02 | TPL | 0.026% | 4.8% | 1254 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00091 | 151.2% | 0.1383% | 2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1268% | 2.3% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00178 | 70.5% | 0.1257% | 2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1180% | 2.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1158% | 2.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00146 | 78.6% | 0.1146% | 2.1% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00181 | -61.9% | -0.1124% | -2.1% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00180 | -60.6% | -0.1093% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00094 | 114.4% | 0.1070% | 2.0% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00194 | 52.9% | 0.1026% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.29 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **8,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
