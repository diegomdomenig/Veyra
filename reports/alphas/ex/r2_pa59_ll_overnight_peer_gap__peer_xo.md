# r2_pa59_ll_overnight_peer_gap__peer_xo

PA59's peer leg (ON-t) net of the own gap: each day's cross-sectional OLS residual of the peer term on minus the own overnight residual.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.64 |
| Sharpe, net, traded one session later | -1.47 |
| Sharpe, net of the cost model ($100M) | -3.10 |
| annual return, net of 5 bps | -2.09% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.68 |
| residual Sharpe after momentum and reversal | 0.81 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.68 |
| rank IC x 100 | 0.19 | 0.15 |
| IC t-stat | 3.10 | 2.28 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.26 |
| Sharpe, gross, best-net half-life | -0.03 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 | -1.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.81** | 0.02 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.84 | 0.81 | 0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.18 | 0.06 | 0.02 | -0.02 | -0.10 | 0.34 | 0.12 | 0.09 | 0.08 | -0.18 | -0.18 | -0.09 | -0.06 | 0.13 | 0.18 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.64 | 0.84 | -15.30% | 16.06% | 127.5% |
| 2 | -7.48 | 0.27 | -9.59% | 9.68% | 76.8% |
| 5 | -5.19 | -0.13 | -6.83% | 6.41% | 50.9% |
| 10 | -3.72 | -0.26 | -5.12% | 4.51% | 35.8% |
| 20 | -2.49 | -0.20 | -3.67% | 3.12% | 24.8% |
| 40 | -1.64 | -0.10 | -2.58% | 2.17% | 17.2% |
| 60 | -1.30 | -0.03 | -2.09% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.02 | -0.10 | 0.03 | 0.00 | -0.01 | -0.01 | -0.01 | -0.03 | -0.03 | -0.10 | 0.04 | -0.01 | -0.14 | 0.01 | -0.07 | 0.01 | -0.01 | -0.12 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.02 | -17.23 | -0.02 | -17.23 | 0.47 | -1.29 |
| 2013 | 0.33 | 1.77 | -16.22 | 1.77 | -16.22 | 0.96 | -1.03 |
| 2014 | 0.12 | -0.30 | -15.40 | -0.30 | -15.40 | -1.91 | -3.63 |
| 2015 | 0.09 | -0.17 | -13.63 | -0.17 | -13.63 | 0.65 | -0.63 |
| 2016 | 0.05 | 0.86 | -13.27 | 0.86 | -13.27 | -0.63 | -2.14 |
| 2017 | 0.34 | 2.34 | -13.54 | 2.34 | -13.54 | 0.77 | -1.04 |
| 2018 | 0.04 | 0.54 | -14.58 | 0.54 | -14.58 | 0.28 | -1.38 |
| 2019 | 0.57 | 2.50 | -12.34 | 2.50 | -12.34 | 0.64 | -0.94 |
| 2020 | 0.49 | 1.53 | -7.39 | 1.53 | -7.39 | 0.19 | -0.48 |
| 2021 | -0.08 | -0.30 | -11.68 | -0.30 | -11.68 | -1.31 | -2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.01% against 1.01%).
- Against the market: long side 0.19% a year (Sharpe 0.23), short side 0.83% (Sharpe 1.02; positive = its names lagged the market); long share 18%. Raw: long 8.07%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.32% | 0.44 | 0.29 |
| mid | 34% | 0.34% | 0.47 | 0.32 |
| high | 35% | 0.36% | 0.42 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.040% | 3.9% | 542 |
| FD@2004-01-02 | M | 0.034% | 3.3% | 2492 |
| TDSC@2004-01-02 | DDD | -0.028% | -2.8% | 2430 |
| ECA@2004-01-02 | ECA | 0.028% | 2.8% | 1862 |
| BWS@2004-01-02 | CAL | 0.027% | 2.7% | 2517 |
| COUP@2016-10-06 | COUP | -0.027% | -2.6% | 942 |
| HEES@2006-01-31 | HEES | 0.025% | 2.5% | 2265 |
| MTW@2004-01-02 | MTW | 0.024% | 2.4% | 2408 |
| EXPR@2010-05-13 | EXPR | -0.024% | -2.4% | 1822 |
| KRA@2009-12-17 | KRA | 0.024% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2067% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1604% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1596% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1540% | -1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1242% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1172% | 1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00093 | 114.4% | 0.1066% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00117 | 87.0% | 0.1014% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00081 | 121.7% | -0.0982% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00033 | 295.4% | -0.0966% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.15 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **88,671**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
