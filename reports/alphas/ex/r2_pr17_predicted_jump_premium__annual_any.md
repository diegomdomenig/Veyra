# r2_pr17_predicted_jump_premium__annual_any

As __annual on price-volume or volume-only events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 146% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.07% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.74 |
| residual Sharpe after momentum and reversal | 0.91 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.67 |
| rank IC x 100 | 0.33 | 0.11 |
| IC t-stat | 3.46 | 1.19 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.15 |
| Sharpe, gross, best-net half-life | 0.23 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.91** | 0.09 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.96 | 0.91 | 0.09 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | 0.39 | -0.05 | -0.01 | 0.20 | 0.53 | -0.02 | 0.50 | -0.04 | -0.41 | -0.43 | -0.43 | -0.39 | 0.39 | 0.65 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 0.96 | -1.74% | 2.76% | 21.9% |
| 2 | -0.93 | 0.75 | -1.33% | 2.15% | 17.1% |
| 5 | -0.85 | 0.47 | -1.29% | 1.75% | 13.9% |
| 10 | -0.78 | 0.24 | -1.29% | 1.43% | 11.3% |
| 20 | -0.58 | 0.14 | -1.10% | 1.12% | 8.9% |
| 40 | -0.30 | 0.19 | -0.67% | 0.84% | 6.7% |
| 60 | -0.17 | 0.23 | -0.42% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.28 | 0.20 | 0.19 | 0.18 | 0.11 | 0.05 | -0.03 | -0.06 | -0.10 | -0.08 | -0.10 | -0.12 | -0.15 | -0.06 | -0.00 | -0.02 | 0.00 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 1.62 | -1.49 | 1.62 | -1.49 | -0.19 | -0.77 |
| 2013 | 0.46 | 0.31 | -2.82 | 0.31 | -2.82 | -0.98 | -1.80 |
| 2014 | 0.81 | 3.01 | -0.06 | 3.01 | -0.06 | -0.92 | -1.68 |
| 2015 | 0.62 | 1.77 | -0.72 | 1.77 | -0.72 | 1.34 | 0.87 |
| 2016 | 0.09 | 0.19 | -2.15 | 0.19 | -2.15 | -1.59 | -1.98 |
| 2017 | 0.09 | 0.01 | -2.74 | 0.01 | -2.74 | 1.03 | 0.46 |
| 2018 | -0.10 | -0.19 | -2.80 | -0.19 | -2.80 | 0.52 | 0.05 |
| 2019 | 0.16 | 0.42 | -1.98 | 0.42 | -1.98 | -0.41 | -0.81 |
| 2020 | 0.31 | 2.68 | 1.23 | 2.68 | 1.23 | 1.91 | 1.67 |
| 2021 | 0.25 | -0.30 | -2.06 | -0.30 | -2.06 | -0.28 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 146% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.19% against 1.26%).
- Against the market: long side 1.17% a year (Sharpe 1.05), short side 0.10% (Sharpe 0.13; positive = its names lagged the market); long share 92%. Raw: long 9.03%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.17% | 0.20 | 0.35 |
| mid | 34% | 0.43% | 0.54 | 0.34 |
| high | 52% | 0.66% | 0.89 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.044% | 3.5% | 2181 |
| GIII@2004-01-02 | GIII | 0.034% | 2.7% | 2517 |
| TDSC@2004-01-02 | DDD | -0.033% | -2.6% | 2420 |
| SGMS@2004-01-02 | SGMS | -0.032% | -2.5% | 2517 |
| STRP@2013-08-01 |  | 0.032% | 2.5% | 382 |
| SYNA@2004-01-02 | SYNA | 0.030% | 2.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.030% | 2.4% | 2460 |
| ICPT@2012-10-11 | ICPT | -0.030% | -2.3% | 1831 |
| BOOT@2014-10-30 | BOOT | 0.028% | 2.2% | 1288 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 2.2% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00171 | 151.2% | 0.2580% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00144 | 146.0% | 0.2105% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00118 | 168.1% | 0.1988% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1975% | 1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00190 | -89.9% | -0.1704% | -1.3% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1681% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1514% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00129 | 114.4% | 0.1481% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00078 | 172.2% | 0.1338% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00103 | 130.0% | 0.1336% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.21 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **6,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
