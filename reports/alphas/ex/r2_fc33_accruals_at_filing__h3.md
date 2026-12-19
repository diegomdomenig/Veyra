# r2_fc33_accruals_at_filing__h3

The main held 3 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.53** |
| Sharpe, gross, unsmoothed | 1.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.55 / 1.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.55 / 1.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 17% / 5% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 3.32 |
| IC t-stat (Newey-West, 10 lags) | 4.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0173 / 4.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.53 | 1.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.53 | 1.40 |
| residual Sharpe after momentum and reversal | 1.55 | 1.40 |
| Sharpe, gross, returns clipped at ±30% | 1.55 | 1.42 |
| rank IC x 100 | 0.46 | 0.46 |
| IC t-stat | 4.99 | 4.79 |
| P&L t-stat, gross, unsmoothed | 4.46 | 4.22 |
| Sharpe, gross, best-net half-life | 0.67 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.53 | **1.55** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.53 | 1.55 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.13 | 0.00 | -0.00 | -0.10 | -0.17 | 0.06 | -0.23 | -0.01 | 0.12 | 0.10 | 0.06 | 0.07 | -0.17 | 0.09 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 1.53 | -0.54% | 3.54% | 28.1% |
| 2 | -0.31 | 1.08 | -0.48% | 2.07% | 16.4% |
| 5 | -0.30 | 0.89 | -0.47% | 1.75% | 13.9% |
| 10 | -0.48 | 0.78 | -0.67% | 1.60% | 12.7% |
| 20 | -0.26 | 0.66 | -0.39% | 1.15% | 9.1% |
| 40 | 0.25 | 0.67 | 0.42% | 0.46% | 3.7% |
| 60 | 0.25 | 0.63 | 0.44% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.14 | 0.01 | -0.01 | 0.14 | 0.04 | -0.03 | 0.07 | 0.15 | 0.13 | 0.08 | -0.01 | 0.06 | 0.01 | 0.05 | 0.05 | -0.01 | 0.07 | 0.01 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.32 | -0.79 | 1.32 | -0.79 | 0.51 | 0.06 |
| 2013 | 0.17 | 1.93 | -0.72 | 1.93 | -0.72 | 0.58 | -0.03 |
| 2014 | 0.48 | 0.83 | -1.25 | 0.83 | -1.25 | -0.86 | -1.29 |
| 2015 | 0.77 | 2.31 | 0.53 | 2.31 | 0.53 | 0.11 | -0.34 |
| 2016 | 0.81 | 2.92 | 1.64 | 2.92 | 1.64 | 2.37 | 1.86 |
| 2017 | 0.95 | 3.02 | 0.78 | 3.02 | 0.78 | 1.66 | 1.25 |
| 2018 | 0.68 | 0.93 | -0.50 | 0.93 | -0.50 | 2.12 | 1.66 |
| 2019 | 0.02 | -0.28 | -2.72 | -0.28 | -2.72 | 2.97 | 2.55 |
| 2020 | -0.08 | 1.33 | -0.15 | 1.33 | -0.15 | -2.36 | -2.70 |
| 2021 | 0.37 | 0.89 | -1.26 | 0.89 | -1.26 | 1.27 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.53

- Top 1% of name-days: 41% of the gross P&L (17% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 3.08% against 3.07%).
- Against the market: long side 1.92% a year (Sharpe 1.20), short side 1.15% (Sharpe 0.65; positive = its names lagged the market); long share 62%. Raw: long 2.51%, short 0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.81% | 1.33 | 0.08 |
| mid | 19% | 0.58% | 0.47 | 0.09 |
| high | 22% | 0.69% | 0.64 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCMP@2007-08-02 | SCMP | 0.106% | 3.5% | 25 |
| MRTX@2013-07-15 | MRTX | 0.099% | 3.2% | 52 |
| HRIw@2016-06-20 | HRI | -0.099% | -3.2% | 50 |
| IMGN@2004-01-02 | IMGN | -0.079% | -2.6% | 44 |
| ACXM@2004-01-02 | RAMP | -0.075% | -2.5% | 87 |
| EFX@2004-01-02 | EFX | -0.075% | -2.4% | 111 |
| VRSN@2004-01-02 | VRSN | 0.074% | 2.4% | 117 |
| ENPH@2012-03-30 | ENPH | 0.072% | 2.3% | 48 |
| ENTA@2013-03-21 | ENTA | 0.071% | 2.3% | 58 |
| SLAB@2004-01-02 | SLAB | 0.069% | 2.3% | 102 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.08961 | -9.2% | 0.8226% | 2.7% |  |
| 2016-03-15 | MRTX@2013-07-15 | MRTX | -0.07136 | -11.2% | 0.7981% | 2.6% |  |
| 2014-03-17 | NLNK@2011-11-11 | NLNK | -0.07645 | -9.3% | 0.7094% | 2.3% |  |
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.03695 | 18.9% | -0.6967% | -2.3% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02654 | 25.9% | -0.6866% | -2.2% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.01062 | -60.9% | 0.6465% | 2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00554 | 112.2% | 0.6214% | 2.0% |  |
| 2021-08-17 | MARA@2014-07-28 | MARA | 0.07831 | -7.2% | -0.5665% | -1.8% |  |
| 2014-02-18 | CRAY@2004-01-02 | CRAY | 0.03870 | -13.6% | -0.5267% | -1.7% |  |
| 2020-04-29 | TCBI@2004-01-02 | TCBI | 0.04445 | 11.0% | 0.4869% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.20 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **81,279**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
