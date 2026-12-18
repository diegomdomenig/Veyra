# r2_nw1_nonews_reversal__1530_d4

[1530] minus (z1530[t] + sum of z over t-3 .. t-1), t-3 .. t-1 NONEWS and no article known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.34 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.51 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.59 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 1.25% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.31 | 0.98 |
| residual Sharpe after momentum and reversal | 1.04 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.00 |
| rank IC x 100 | 0.45 | 0.57 |
| IC t-stat | 3.55 | 3.65 |
| P&L t-stat, gross, unsmoothed | 3.51 | 2.96 |
| Sharpe, gross, best-net half-life | 0.93 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.31 | **1.04** | 0.04 | 0.71 | 0.50 |
| unsmoothed (h0) | 1.31 | 1.04 | 0.04 | 0.71 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | 0.06 | -0.09 | 0.05 | 0.23 | -0.31 | -0.58 | -0.09 | -0.27 | 0.18 | 0.27 | 0.17 | 0.20 | -0.03 | 0.54 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 1.31 | -5.97% | 10.63% | 84.4% |
| 2 | -0.42 | 1.21 | -1.44% | 5.28% | 41.9% |
| 5 | -0.00 | 1.14 | -0.01% | 3.40% | 27.0% |
| 10 | 0.24 | 1.10 | 0.73% | 2.40% | 19.1% |
| 20 | 0.29 | 0.93 | 0.88% | 1.73% | 13.7% |
| 40 | 0.19 | 0.67 | 0.60% | 1.29% | 10.2% |
| 60 | 0.10 | 0.51 | 0.31% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.11 | -0.03 | -0.00 | -0.10 | 0.00 | -0.07 | -0.10 | -0.07 | -0.01 | 0.17 | 0.12 | 0.07 | 0.04 | -0.01 | -0.03 | 0.03 | -0.00 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 3.48 | -1.74 | 3.48 | -1.74 | 2.76 | 1.80 |
| 2013 | 0.62 | 2.75 | -3.54 | 2.75 | -3.54 | 0.88 | -0.22 |
| 2014 | 0.23 | 0.40 | -3.51 | 0.40 | -3.51 | -0.01 | -0.65 |
| 2015 | 0.86 | 1.92 | -1.82 | 1.92 | -1.82 | -0.36 | -0.94 |
| 2016 | 0.33 | 1.17 | -2.15 | 1.17 | -2.15 | 1.02 | 0.25 |
| 2017 | 0.83 | 1.83 | -3.27 | 1.83 | -3.27 | 1.55 | 0.67 |
| 2018 | 0.26 | 1.33 | -3.33 | 1.33 | -3.33 | 0.19 | -0.66 |
| 2019 | -0.23 | -0.36 | -4.28 | -0.36 | -4.28 | 2.00 | 1.14 |
| 2020 | 0.94 | 2.23 | 0.84 | 2.23 | 0.84 | 1.22 | 0.85 |
| 2021 | 0.06 | 0.55 | -1.84 | 0.55 | -1.84 | 1.30 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.31

- Top 1% of name-days: 35% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 4.97% against 4.92%).
- Against the market: long side 2.67% a year (Sharpe 1.32), short side 2.25% (Sharpe 0.90; positive = its names lagged the market); long share 54%. Raw: long 10.56%, short -5.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 2.59% | 1.44 | 0.40 |
| mid | 29% | 1.44% | 0.81 | 0.36 |
| high | 18% | 0.89% | 0.81 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATKR@2016-06-10 | ATKR | -0.078% | -1.6% | 884 |
| PBYI@2012-10-19 | PBYI | 0.058% | 1.2% | 1099 |
| CWEI@2004-01-02 |  | -0.048% | -1.0% | 1070 |
| PRTA@2012-12-21 | PRTA | 0.044% | 0.9% | 1365 |
| EXTN@2015-11-04 | EXTN | -0.044% | -0.9% | 644 |
| STRA@2004-01-02 | STRA | 0.038% | 0.8% | 2013 |
| COT@2004-01-02 | PRMW | -0.037% | -0.8% | 1945 |
| PLXS@2004-01-02 | PLXS | -0.035% | -0.7% | 2007 |
| MTRX@2004-01-02 | MTRX | 0.034% | 0.7% | 1794 |
| ROLL@2005-08-10 | ROLL | 0.033% | 0.7% | 2111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.01285 | -40.8% | -0.5242% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00177 | 295.4% | 0.5219% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00279 | 130.0% | -0.3633% | -0.7% |  |
| 2020-03-17 | VSTO@2015-02-10 | VSTO | -0.00875 | 37.6% | -0.3292% | -0.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00586 | 55.7% | -0.3260% | -0.7% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00583 | 52.8% | -0.3079% | -0.6% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | 0.00797 | 37.9% | 0.3022% | 0.6% |  |
| 2020-03-24 | OII@2004-01-02 | OII | -0.00721 | 41.7% | -0.3004% | -0.6% |  |
| 2020-03-18 | PLXS@2004-01-02 | PLXS | 0.01403 | -21.3% | -0.2993% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00314 | 95.1% | -0.2986% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.31 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **16,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
