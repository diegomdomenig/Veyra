# r2_pa26_sparse_basket_coint__d5_1530

__d5 with the partial day: minus the change of the frozen spread from the close of t-5 to 15:30 of t over sd x sqrt 5.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.60** |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.51 / 1.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.69 / 1.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 3.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.69 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 13.9% |
| cost-model cost a year | 4.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.97% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.60 | 1.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.60 | 1.46 |
| residual Sharpe after momentum and reversal | 1.51 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.69 | 1.55 |
| rank IC x 100 | 0.38 | 0.37 |
| IC t-stat | 3.54 | 3.33 |
| P&L t-stat, gross, unsmoothed | 4.06 | 3.84 |
| Sharpe, gross, best-net half-life | 1.01 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.51 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.60 | **1.51** | 0.01 | 0.47 | 0.54 |
| unsmoothed (h0) | 1.60 | 1.51 | 0.01 | 0.47 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | -0.02 | -0.12 | 0.09 | 0.22 | -0.41 | -0.45 | -0.09 | -0.34 | 0.17 | 0.25 | 0.18 | 0.18 | -0.06 | 0.51 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 1.60 | -4.04% | 7.63% | 60.5% |
| 2 | -0.59 | 1.42 | -1.34% | 4.32% | 34.3% |
| 5 | -0.22 | 1.38 | -0.47% | 3.16% | 25.1% |
| 10 | -0.08 | 1.21 | -0.17% | 2.46% | 19.5% |
| 20 | 0.06 | 1.01 | 0.12% | 1.75% | 13.9% |
| 40 | -0.05 | 0.63 | -0.10% | 1.26% | 10.0% |
| 60 | -0.01 | 0.54 | -0.03% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | -0.02 | 0.01 | 0.03 | 0.00 | -0.03 | -0.05 | -0.01 | -0.01 | -0.00 | 0.01 | 0.02 | -0.02 | 0.01 | -0.02 | -0.03 | 0.01 | -0.11 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 3.48 | -2.85 | 3.48 | -2.85 | 2.81 | 1.61 |
| 2013 | 0.33 | 2.18 | -5.77 | 2.18 | -5.77 | 0.85 | -0.76 |
| 2014 | 0.52 | 2.08 | -3.43 | 2.08 | -3.43 | 0.74 | -0.46 |
| 2015 | 0.54 | 2.10 | -3.80 | 2.10 | -3.80 | -0.15 | -1.33 |
| 2016 | 0.27 | 2.16 | -3.10 | 2.16 | -3.10 | 2.11 | 0.85 |
| 2017 | 0.67 | 3.90 | -4.50 | 3.90 | -4.50 | 0.29 | -1.22 |
| 2018 | 0.36 | 2.96 | -2.72 | 2.96 | -2.72 | -0.59 | -1.88 |
| 2019 | -0.02 | 0.23 | -5.39 | 0.23 | -5.39 | 0.24 | -0.85 |
| 2020 | 0.58 | 1.92 | 0.58 | 1.92 | 0.58 | 1.52 | 1.04 |
| 2021 | -0.01 | 1.19 | -1.64 | 1.19 | -1.64 | 1.93 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.60

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.69 (return a year 3.77% against 3.83%).
- Against the market: long side 2.11% a year (Sharpe 1.43), short side 1.73% (Sharpe 1.50; positive = its names lagged the market); long share 55%. Raw: long 9.99%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.64% | 1.58 | 0.30 |
| mid | 27% | 1.03% | 0.96 | 0.34 |
| high | 31% | 1.17% | 1.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.045% | 1.2% | 1234 |
| GIII@2004-01-02 | GIII | 0.040% | 1.0% | 2265 |
| ARWR@2004-09-03 | ARWR | -0.036% | -0.9% | 1194 |
| CLF@2004-01-02 | CLF | -0.034% | -0.9% | 1720 |
| AER@2006-11-21 | AER | -0.033% | -0.9% | 2085 |
| CSTM@2013-05-23 | CSTM | 0.032% | 0.8% | 1509 |
| BWS@2004-01-02 | CAL | 0.031% | 0.8% | 2179 |
| VRX@2004-01-02 | BHC | 0.031% | 0.8% | 1998 |
| GCO@2004-01-02 | GCO | 0.030% | 0.8% | 2126 |
| AVAN@2008-04-07 | CLDX | -0.029% | -0.8% | 879 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 230.9% | 0.3159% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2433% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00131 | 146.0% | 0.1913% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00128 | 124.5% | 0.1597% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00151 | 99.8% | 0.1508% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1339% | 0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1327% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00133 | 95.2% | -0.1265% | -0.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00127 | 95.9% | 0.1220% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00107 | 112.4% | -0.1197% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.15 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **60,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
