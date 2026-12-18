# r2_pm42_signed_volume_co__raw_dv_xboth

__raw_dv with plain 12-1 momentum and its sign balance regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 794% / 15% / 58% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -1.35 |
| IC t-stat (Newey-West, 10 lags) | -4.31 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -4.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.92 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.33 |
| residual Sharpe after momentum and reversal | 0.18 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.20 |
| rank IC x 100 | -0.25 | -0.27 |
| IC t-stat | -4.31 | -4.06 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.98 |
| Sharpe, gross, best-net half-life | -0.03 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.18** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.14 | 0.18 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | 0.26 | -0.08 | -0.02 | 0.21 | 0.18 | 0.03 | -0.22 | 0.07 | -0.01 | -0.04 | -0.23 | -0.07 | -0.04 | 0.29 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.92 | 0.14 | -6.38% | 6.35% | 50.4% |
| 2 | -1.44 | 0.11 | -2.53% | 2.48% | 19.7% |
| 5 | -0.87 | 0.03 | -1.57% | 1.37% | 10.9% |
| 10 | -0.64 | -0.03 | -1.15% | 0.85% | 6.7% |
| 20 | -0.51 | -0.05 | -0.91% | 0.57% | 4.5% |
| 40 | -0.42 | -0.03 | -0.75% | 0.44% | 3.5% |
| 60 | -0.39 | -0.03 | -0.70% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.28 | -0.23 | -0.23 | -0.28 | -0.24 | -0.23 | -0.26 | -0.26 | -0.30 | -0.32 | -0.28 | -0.29 | -0.28 | -0.28 | -0.29 | -0.27 | -0.23 | -0.27 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | 0.17 | -5.19 | 0.17 | -5.19 | 0.28 | -0.11 |
| 2013 | -0.32 | -1.12 | -6.79 | -1.12 | -6.79 | -0.38 | -0.88 |
| 2014 | -0.31 | 0.82 | -4.19 | 0.82 | -4.19 | 0.08 | -0.42 |
| 2015 | -0.47 | -0.38 | -5.26 | -0.38 | -5.26 | -0.59 | -1.01 |
| 2016 | -0.29 | -0.06 | -3.93 | -0.06 | -3.93 | 0.39 | 0.02 |
| 2017 | -0.23 | -0.16 | -4.83 | -0.16 | -4.83 | 0.61 | 0.19 |
| 2018 | 0.14 | 0.93 | -3.94 | 0.93 | -3.94 | -0.83 | -1.26 |
| 2019 | -0.28 | -0.94 | -5.45 | -0.94 | -5.45 | -0.96 | -1.34 |
| 2020 | -0.11 | 0.70 | -2.36 | 0.70 | -2.36 | 0.12 | -0.19 |
| 2021 | -0.32 | 0.63 | -2.01 | 0.63 | -2.01 | 0.47 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 794% of the gross P&L (15% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.22%).
- Against the market: long side 0.32% a year (Sharpe 0.23), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 109%. Raw: long 8.13%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -154% | -0.34% | -0.36 | 0.35 |
| mid | 15% | 0.03% | 0.04 | 0.35 |
| high | 239% | 0.53% | 0.57 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.122% | 54.9% | 2285 |
| STRP@2013-08-01 |  | -0.063% | -28.3% | 565 |
| DMN@2004-01-02 | PYX | -0.050% | -22.7% | 332 |
| PBYI@2012-10-19 | PBYI | 0.043% | 19.3% | 1951 |
| CWEI@2004-01-02 |  | 0.041% | 18.6% | 1340 |
| ITCI@2014-01-31 | ITCI | -0.040% | -18.0% | 1595 |
| AMC@2013-12-18 | AMC | 0.039% | 17.6% | 1491 |
| CLVS@2011-11-16 | CLVS | -0.037% | -16.9% | 1913 |
| INGN@2014-02-14 | INGN | 0.037% | 16.7% | 1616 |
| OMI@2004-01-02 | OMI | 0.036% | 16.4% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00200 | 193.5% | -0.3871% | -17.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00230 | 151.2% | -0.3475% | -15.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00169 | 199.7% | 0.3381% | 15.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00185 | 168.1% | 0.3110% | 14.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00203 | 140.1% | 0.2845% | 12.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00196 | 145.0% | -0.2838% | -12.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00204 | 134.8% | 0.2755% | 12.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00220 | 103.9% | 0.2284% | 10.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00204 | 109.7% | 0.2242% | 10.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00234 | 95.2% | 0.2230% | 10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.22 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **38,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
