# r2_fc22_profit_crossing__fcf_h4

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 4 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.62** |
| Sharpe, gross, unsmoothed | 1.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.64 / 1.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.62 / 1.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 54% / 26% |
| rank IC (1 session ahead), mean | 0.0202 |
| IC information ratio, annualised | 4.02 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0728 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.58 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.94 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -2.63 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 5.1% |
| cost-model cost a year | 5.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.62 | 1.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.62 | 1.47 |
| residual Sharpe after momentum and reversal | 1.64 | 1.48 |
| Sharpe, gross, returns clipped at ±30% | 1.62 | 1.46 |
| rank IC x 100 | 2.02 | 0.93 |
| IC t-stat | 3.24 | 1.76 |
| P&L t-stat, gross, unsmoothed | 4.58 | 4.31 |
| Sharpe, gross, best-net half-life | 1.62 | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.94 | 0.95 |
| best-net half-life | 0 | 5 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.62 | **1.64** | 0.01 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.62 | 1.64 | 0.01 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.03 | -0.03 | 0.01 | 0.00 | 0.04 | 0.03 | 0.01 | 0.06 | -0.04 | -0.02 | -0.01 | -0.00 | -0.00 | 0.01 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.94 | 1.62 | 0.82% | 0.64% | 5.1% |
| 2 | 0.91 | 1.34 | 1.15% | 0.54% | 4.3% |
| 5 | 0.93 | 1.29 | 1.53% | 0.55% | 4.3% |
| 10 | 0.82 | 1.12 | 1.89% | 0.59% | 4.7% |
| 20 | 0.89 | 1.18 | 2.58% | 0.67% | 5.3% |
| 40 | 0.06 | 0.28 | 0.16% | 0.42% | 3.3% |
| 60 | 0.02 | 0.25 | 0.07% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.02 | 0.01 | -0.10 | -0.75 | 0.28 | 0.04 | 0.18 | -1.15 | -0.80 | -1.88 | -0.07 | -0.24 | -0.33 | -0.87 | -0.59 | -0.68 | -0.31 | -0.07 | -0.42 | 1.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.60 | 2.36 | 0.89 | 2.36 | 0.89 | 2.36 | 0.89 |
| 2013 | 1.62 | 2.10 | 1.50 | 2.10 | 1.50 | 2.10 | 1.50 |
| 2014 | -0.85 | 0.72 | -0.26 | 0.72 | -0.26 | 0.72 | -0.26 |
| 2015 | -0.68 | 1.75 | 1.09 | 1.75 | 1.09 | 1.75 | 1.09 |
| 2016 | 2.55 | 2.42 | 1.63 | 2.42 | 1.63 | 2.42 | 1.63 |
| 2017 | 1.90 | 2.56 | 1.78 | 2.56 | 1.78 | 2.56 | 1.78 |
| 2018 | 3.37 | 2.14 | 1.51 | 2.14 | 1.51 | 2.14 | 1.51 |
| 2019 | 5.48 | 1.35 | 0.69 | 1.35 | 0.69 | 1.35 | 0.69 |
| 2020 | 2.33 | 1.23 | 0.88 | 1.23 | 0.88 | 1.23 | 0.88 |
| 2021 | 1.25 | 0.92 | 0.28 | 0.92 | 0.28 | 0.92 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.62

- Top 1% of name-days: 70% of the gross P&L (54% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.62 (return a year 1.46% against 1.47%).
- Against the market: long side 0.65% a year (Sharpe 0.91), short side 0.82% (Sharpe 1.03; positive = its names lagged the market); long share 44%. Raw: long 0.13%, short 1.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.94% | 1.42 | 0.02 |
| mid | 32% | 0.47% | 0.86 | 0.02 |
| high | 4% | 0.05% | 0.12 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.062% | -4.2% | 127 |
| ANR@2005-02-15 | ANR | 0.059% | 4.0% | 26 |
| REGI@2012-01-19 | REGI | 0.055% | 3.8% | 105 |
| OREX@2007-04-26 | OREX | 0.055% | 3.7% | 24 |
| UPWK@2018-10-03 | UPWK | 0.051% | 3.5% | 21 |
| FNB@2004-01-02 | FNB | 0.050% | 3.4% | 127 |
| MDCA@2004-01-02 | MDCA | 0.046% | 3.1% | 41 |
| CORE@2005-12-02 | CORE | 0.045% | 3.0% | 126 |
| ANDE@2004-01-02 | ANDE | 0.042% | 2.9% | 127 |
| PHC@2004-01-02 | RNST | 0.040% | 2.7% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01484 | 32.0% | 0.4741% | 3.2% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.01994 | -19.6% | -0.3903% | -2.7% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01904 | 16.8% | 0.3207% | 2.2% |  |
| 2021-05-13 | FLR@2004-01-02 | FLR | -0.01548 | -20.4% | 0.3157% | 2.2% |  |
| 2020-03-04 | CPS@2013-10-17 | CPS | -0.01663 | 18.0% | -0.2999% | -2.0% |  |
| 2020-05-13 | VECO@2004-01-02 | VECO | 0.01775 | -16.3% | -0.2888% | -2.0% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01414 | -19.6% | -0.2775% | -1.9% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01135 | 23.5% | -0.2669% | -1.8% |  |
| 2020-05-13 | EB@2018-09-20 | EB | -0.01861 | -13.9% | 0.2592% | 1.8% |  |
| 2020-05-12 | UPWK@2018-10-03 | UPWK | 0.01493 | 16.9% | 0.2528% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.08 | 1.83 | 1.69 |

## Trials

Trials in this window, every evaluation counted: **69,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
