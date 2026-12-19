# r2_pa59_ll_overnight_peer_gap__s

PA59 (ON-t) on the less liquid half (63-session dollar volume below the U median, tier S), gated.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.17 |
| Sharpe, net, traded one session later | -1.08 |
| Sharpe, net of the cost model ($100M) | -2.80 |
| annual return, net of 5 bps | -2.11% |
| daily turnover | 11.0% |
| cost-model cost a year | 5.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.48 |
| residual Sharpe after momentum and reversal | 0.50 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | 0.21 | 0.24 |
| IC t-stat | 3.39 | 3.58 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.58 |
| Sharpe, gross, best-net half-life | -0.23 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.50** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.50 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.17 | 0.03 | 0.00 | -0.11 | -0.48 | -0.09 | -0.24 | -0.16 | 0.16 | 0.25 | 0.20 | 0.23 | -0.20 | 0.32 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.17 | 0.54 | -15.74% | 16.53% | 131.2% |
| 2 | -4.78 | -0.03 | -9.52% | 9.20% | 73.1% |
| 5 | -3.50 | -0.36 | -6.84% | 5.89% | 46.7% |
| 10 | -2.63 | -0.42 | -5.07% | 4.01% | 31.9% |
| 20 | -1.88 | -0.39 | -3.70% | 2.67% | 21.2% |
| 40 | -1.31 | -0.32 | -2.66% | 1.76% | 14.0% |
| 60 | -1.02 | -0.23 | -2.11% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.00 | -0.06 | 0.06 | -0.13 | -0.09 | -0.11 | -0.07 | -0.01 | 0.02 | -0.05 | -0.00 | 0.03 | 0.07 | -0.12 | -0.01 | -0.03 | 0.03 | 0.02 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.58 | -12.14 | -0.58 | -12.14 | -0.49 | -1.51 |
| 2013 | 0.01 | -1.61 | -13.97 | -1.61 | -13.97 | 0.17 | -0.90 |
| 2014 | 0.11 | -1.36 | -11.48 | -1.36 | -11.48 | -0.24 | -1.18 |
| 2015 | 0.32 | -0.95 | -9.80 | -0.95 | -9.80 | -1.11 | -1.84 |
| 2016 | 0.37 | 1.46 | -7.33 | 1.46 | -7.33 | 1.67 | 0.89 |
| 2017 | 0.63 | 3.29 | -6.47 | 3.29 | -6.47 | 0.09 | -0.92 |
| 2018 | -0.09 | 0.52 | -9.31 | 0.52 | -9.31 | 2.26 | 1.13 |
| 2019 | 0.19 | 1.04 | -8.04 | 1.04 | -8.04 | 0.84 | -0.14 |
| 2020 | 0.68 | 2.19 | -3.34 | 2.19 | -3.34 | -1.59 | -2.10 |
| 2021 | -0.14 | -0.33 | -8.51 | -0.33 | -8.51 | -1.98 | -2.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -49% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.13% against 1.04%).
- Against the market: long side 0.66% a year (Sharpe 0.33), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share 64%. Raw: long 8.55%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.43% | 0.27 | 0.67 |
| mid | 58% | 0.60% | 0.52 | 0.33 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.070% | 6.8% | 1188 |
| WATT@2014-03-28 | WATT | 0.054% | 5.3% | 469 |
| OMER@2009-10-08 | OMER | -0.054% | -5.2% | 1614 |
| ESPR@2013-06-26 | ESPR | -0.050% | -4.9% | 1097 |
| TRUP@2014-07-18 | TRUP | -0.048% | -4.7% | 666 |
| BCRX@2004-01-02 | BCRX | 0.045% | 4.3% | 537 |
| CSIQ@2006-11-09 | CSIQ | 0.044% | 4.2% | 1015 |
| KRA@2009-12-17 | KRA | 0.040% | 3.9% | 2517 |
| EGHT@2004-01-02 | EGHT | 0.040% | 3.8% | 1944 |
| RRGB@2004-01-02 | RRGB | 0.040% | 3.8% | 2513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00299 | 172.2% | 0.5148% | 5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00216 | 193.5% | -0.4185% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00206 | 170.8% | -0.3511% | -3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00276 | 124.5% | 0.3439% | 3.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00231 | 106.0% | -0.2444% | -2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00198 | 119.6% | 0.2374% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00136 | 168.1% | 0.2282% | 2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00183 | 120.1% | 0.2198% | 2.1% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00249 | -78.8% | -0.1960% | -1.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00218 | -89.9% | 0.1956% | 1.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.16 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **88,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
