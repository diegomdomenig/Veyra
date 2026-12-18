# r2_pr17_predicted_jump_premium__annual_q12_w14

Any event 364, 728 or 1,092 days back, window -14..+3; the 1,092-day events found on a 126-session residual fit (the 4-year cap).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.95 |
| residual Sharpe after momentum and reversal | 0.96 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.86 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 2.60 | 2.93 |
| P&L t-stat, gross, unsmoothed | 3.00 | 2.71 |
| Sharpe, gross, best-net half-life | 0.30 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.96** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.01 | 0.96 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | -0.16 | 0.02 | 0.02 | 0.04 | -0.20 | 0.02 | -0.34 | 0.11 | 0.11 | 0.14 | 0.21 | 0.18 | -0.18 | 0.18 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 1.01 | -1.59% | 2.46% | 19.5% |
| 2 | -0.93 | 0.83 | -1.08% | 1.78% | 14.1% |
| 5 | -0.99 | 0.50 | -1.17% | 1.51% | 12.0% |
| 10 | -1.04 | 0.23 | -1.25% | 1.28% | 10.1% |
| 20 | -0.85 | 0.15 | -1.08% | 1.02% | 8.1% |
| 40 | -0.49 | 0.23 | -0.69% | 0.76% | 6.0% |
| 60 | -0.29 | 0.30 | -0.43% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.19 | 0.16 | 0.12 | 0.01 | -0.10 | -0.16 | -0.18 | -0.19 | -0.17 | -0.23 | -0.24 | -0.25 | -0.30 | -0.31 | -0.28 | -0.26 | -0.23 | -0.24 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 2.52 | -0.24 | 2.52 | -0.24 | -0.73 | -1.46 |
| 2013 | 0.20 | -0.50 | -3.93 | -0.50 | -3.93 | 1.25 | 0.48 |
| 2014 | 0.27 | 0.24 | -3.05 | 0.24 | -3.05 | 0.18 | -0.59 |
| 2015 | 0.52 | 0.23 | -2.39 | 0.23 | -2.39 | -0.05 | -0.65 |
| 2016 | 0.62 | 2.29 | -0.43 | 2.29 | -0.43 | 2.13 | 1.60 |
| 2017 | 0.06 | 0.73 | -1.92 | 0.73 | -1.92 | -1.01 | -1.66 |
| 2018 | 0.06 | 0.57 | -2.10 | 0.57 | -2.10 | -1.03 | -1.72 |
| 2019 | 0.09 | 1.01 | -1.55 | 1.01 | -1.55 | -0.88 | -1.52 |
| 2020 | 0.09 | 2.40 | 0.82 | 2.40 | 0.82 | -0.26 | -0.74 |
| 2021 | -0.04 | -0.22 | -2.41 | -0.22 | -2.41 | 2.33 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 0.96% against 1.12%).
- Against the market: long side 1.03% a year (Sharpe 1.02), short side 0.10% (Sharpe 0.17; positive = its names lagged the market); long share 91%. Raw: long 8.88%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.56% | 0.73 | 0.32 |
| mid | 38% | 0.42% | 0.59 | 0.33 |
| high | 12% | 0.14% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.054% | 4.9% | 1412 |
| VNDA@2006-04-12 | VNDA | 0.037% | 3.3% | 2098 |
| GEB@2004-01-02 | INO | 0.035% | 3.1% | 1122 |
| SYNA@2004-01-02 | SYNA | 0.033% | 3.0% | 2517 |
| AL@2011-04-19 | AL | 0.032% | 2.8% | 2271 |
| CIR@2004-01-02 | CIR | 0.031% | 2.8% | 2454 |
| GIII@2004-01-02 | GIII | 0.030% | 2.7% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.030% | -2.7% | 1643 |
| VSTO@2015-02-10 | VSTO | 0.030% | 2.6% | 1308 |
| TDSC@2004-01-02 | DDD | -0.029% | -2.6% | 2420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00224 | 193.5% | 0.4335% | 3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00189 | 146.0% | 0.2762% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2199% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1962% | 1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00173 | 95.9% | 0.1662% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00127 | 121.7% | 0.1544% | 1.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00172 | 86.9% | 0.1493% | 1.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00181 | 76.6% | 0.1385% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00099 | 134.8% | 0.1340% | 1.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00162 | 78.7% | 0.1275% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.16 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **6,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
