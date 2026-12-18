# r2_pa27_pci_pairs__ctrl_eg_1530

Control: __ctrl_eg5 with the spread at 15:30 of t.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / -0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 1.11 |
| residual Sharpe after momentum and reversal | 1.13 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.14 |
| rank IC x 100 | 0.10 | 0.06 |
| IC t-stat | 0.90 | 0.53 |
| P&L t-stat, gross, unsmoothed | 3.17 | 3.05 |
| Sharpe, gross, best-net half-life | 0.37 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.13** | -0.11 | 0.24 | 0.31 |
| unsmoothed (h0) | 1.22 | 1.13 | -0.11 | 0.24 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.18 | -0.13 | -0.06 | 0.05 | 0.04 | -0.67 | -0.07 | -0.27 | -0.23 | 0.29 | 0.29 | 0.24 | 0.23 | -0.25 | 0.53 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 1.22 | -1.54% | 3.57% | 28.3% |
| 2 | -0.08 | 1.02 | -0.15% | 1.82% | 14.4% |
| 5 | -0.08 | 0.82 | -0.15% | 1.38% | 10.9% |
| 10 | -0.07 | 0.68 | -0.14% | 1.14% | 9.0% |
| 20 | -0.01 | 0.56 | -0.02% | 0.84% | 6.7% |
| 40 | -0.03 | 0.39 | -0.06% | 0.63% | 5.0% |
| 60 | 0.00 | 0.37 | 0.00% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.02 | -0.05 | -0.08 | -0.09 | -0.08 | -0.07 | -0.09 | -0.09 | -0.08 | -0.04 | -0.02 | -0.04 | -0.08 | -0.08 | -0.08 | -0.08 | -0.12 | -0.14 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.88 | 0.31 | 2.88 | 0.31 | 1.60 | 1.23 |
| 2013 | 0.19 | 1.78 | -1.49 | 1.78 | -1.49 | 0.68 | 0.06 |
| 2014 | 0.21 | -0.37 | -3.39 | -0.37 | -3.39 | -0.04 | -0.60 |
| 2015 | -0.24 | 0.74 | -1.97 | 0.74 | -1.97 | -1.99 | -2.46 |
| 2016 | 0.24 | 0.85 | -1.56 | 0.85 | -1.56 | 0.84 | 0.36 |
| 2017 | 0.15 | 0.98 | -1.63 | 0.98 | -1.63 | 1.17 | 0.64 |
| 2018 | -0.55 | -0.75 | -3.64 | -0.75 | -3.64 | -0.53 | -1.03 |
| 2019 | -0.07 | -0.40 | -2.95 | -0.40 | -2.95 | 0.42 | 0.02 |
| 2020 | 0.49 | 3.17 | 2.07 | 3.17 | 2.07 | 0.90 | 0.69 |
| 2021 | 0.07 | 1.38 | -0.33 | 1.38 | -0.33 | 0.26 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.31% against 2.28%).
- Against the market: long side 1.48% a year (Sharpe 0.81), short side 0.80% (Sharpe 0.46; positive = its names lagged the market); long share 65%. Raw: long 9.36%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.90% | 0.88 | 0.28 |
| mid | 4% | 0.10% | 0.10 | 0.33 |
| high | 56% | 1.29% | 1.17 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | 0.082% | 3.6% | 975 |
| TEX@2004-01-02 | TEX | 0.065% | 2.8% | 2207 |
| DIOD@2004-01-02 | DIOD | -0.063% | -2.8% | 1818 |
| GTLS@2006-07-26 | GTLS | 0.055% | 2.4% | 979 |
| ADSK@2004-01-02 | ADSK | 0.055% | 2.4% | 2009 |
| WGO@2004-01-02 | WGO | 0.053% | 2.3% | 887 |
| PBYI@2012-10-19 | PBYI | -0.051% | -2.2% | 657 |
| WOR@2004-01-02 | WOR | -0.048% | -2.1% | 1176 |
| INSM@2004-01-02 | INSM | 0.046% | 2.0% | 811 |
| LNC@2004-01-02 | LNC | 0.045% | 2.0% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00729 | 76.2% | 0.5555% | 2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00382 | 119.6% | 0.4568% | 2.0% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | 0.00993 | 29.5% | 0.2925% | 1.3% |  |
| 2020-03-24 | MTDR@2012-02-02 | MTDR | -0.00786 | 35.9% | -0.2817% | -1.2% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00561 | -42.9% | -0.2407% | -1.1% |  |
| 2020-03-19 | GPI@2004-01-02 | GPI | 0.00707 | 33.5% | 0.2369% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00151 | 146.0% | 0.2201% | 1.0% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00337 | 65.2% | -0.2194% | -1.0% |  |
| 2020-04-06 | IBP@2014-02-13 | IBP | 0.01029 | 21.2% | 0.2178% | 1.0% |  |
| 2020-03-24 | PVAC@2016-12-28 | PVAC | 0.00608 | 35.5% | 0.2156% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.10 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **69,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
