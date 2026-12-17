# r2_pr17_predicted_jump_premium__annual_q12_vs

As __annual_q12_w14, sized by inverse volatility.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.84 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 1.00 |
| residual Sharpe after momentum and reversal | 1.02 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.94 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 2.37 | 2.58 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.92 |
| Sharpe, gross, best-net half-life | 0.28 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.02** | 0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.08 | 1.02 | 0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.10 | 0.03 | -0.01 | 0.11 | -0.12 | -0.05 | -0.25 | 0.06 | 0.04 | 0.06 | 0.15 | 0.04 | -0.11 | 0.12 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 1.08 | -1.75% | 2.52% | 20.0% |
| 2 | -1.15 | 0.97 | -1.12% | 1.82% | 14.4% |
| 5 | -1.19 | 0.65 | -1.16% | 1.54% | 12.3% |
| 10 | -1.25 | 0.35 | -1.22% | 1.31% | 10.4% |
| 20 | -1.10 | 0.21 | -1.09% | 1.05% | 8.3% |
| 40 | -0.76 | 0.23 | -0.80% | 0.80% | 6.3% |
| 60 | -0.55 | 0.28 | -0.61% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.15 | 0.13 | 0.05 | -0.04 | -0.10 | -0.14 | -0.15 | -0.17 | -0.23 | -0.24 | -0.23 | -0.27 | -0.26 | -0.25 | -0.24 | -0.21 | -0.21 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 2.31 | -1.09 | 2.31 | -1.09 | -0.59 | -1.50 |
| 2013 | 0.08 | -0.82 | -4.88 | -0.82 | -4.88 | 0.38 | -0.64 |
| 2014 | 0.30 | 0.94 | -3.05 | 0.94 | -3.05 | 0.58 | -0.49 |
| 2015 | 0.56 | 1.38 | -1.83 | 1.38 | -1.83 | 1.09 | 0.20 |
| 2016 | 0.65 | 2.93 | -0.34 | 2.93 | -0.34 | 1.90 | 1.08 |
| 2017 | -0.05 | 0.60 | -2.89 | 0.60 | -2.89 | -0.79 | -1.80 |
| 2018 | 0.07 | -0.18 | -3.32 | -0.18 | -3.32 | -1.01 | -1.98 |
| 2019 | 0.11 | 1.02 | -2.23 | 1.02 | -2.23 | -0.58 | -1.53 |
| 2020 | 0.03 | 2.45 | 0.66 | 2.45 | 0.66 | -0.25 | -0.83 |
| 2021 | -0.04 | -0.47 | -3.02 | -0.47 | -3.02 | 1.73 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 0.92% against 1.02%).
- Against the market: long side 1.04% a year (Sharpe 0.72), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.86%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.38% | 0.62 | 0.30 |
| mid | 38% | 0.38% | 0.66 | 0.32 |
| high | 25% | 0.25% | 0.46 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.038% | 3.8% | 1412 |
| RAVN@2004-01-02 |  | -0.027% | -2.7% | 2496 |
| SYNA@2004-01-02 | SYNA | 0.025% | 2.5% | 2517 |
| OZRK@2004-01-02 | OZK | -0.025% | -2.4% | 2517 |
| THO@2004-01-02 | THO | 0.024% | 2.4% | 2517 |
| ATU@2004-01-02 | EPAC | -0.024% | -2.4% | 2517 |
| NVRO@2014-11-06 | NVRO | -0.024% | -2.4% | 1369 |
| ATKR@2016-06-10 | ATKR | 0.024% | 2.3% | 972 |
| ZBRA@2004-01-02 | ZBRA | 0.024% | 2.3% | 2517 |
| DIOD@2004-01-02 | DIOD | 0.023% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00123 | 193.5% | 0.2386% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1948% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1425% | 1.4% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00276 | -42.9% | -0.1184% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00050 | 229.0% | 0.1148% | 1.1% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.00285 | 38.3% | 0.1093% | 1.1% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00279 | 38.8% | 0.1084% | 1.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00135 | 78.7% | 0.1062% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00069 | 146.0% | 0.1009% | 1.0% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00207 | 47.2% | 0.0977% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.18 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **4,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
