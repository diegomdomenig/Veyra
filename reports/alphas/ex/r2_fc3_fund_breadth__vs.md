# r2_fc3_fund_breadth__vs

The main score sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -98% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.33 |
| IC t-stat (Newey-West, 10 lags) | 6.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0084 / 6.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.53 |
| residual Sharpe after momentum and reversal | 0.53 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.56 |
| rank IC x 100 | 0.80 | 0.89 |
| IC t-stat | 6.90 | 6.77 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.64 |
| Sharpe, gross, best-net half-life | 0.64 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.59 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.53** | 0.33 | 0.01 | 0.60 |
| unsmoothed (h0) | 0.64 | 0.53 | 0.33 | 0.01 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.20 | 0.07 | 0.01 | -0.01 | -0.05 | 0.67 | -0.05 | 0.22 | 0.22 | -0.30 | -0.28 | -0.15 | -0.17 | 0.38 | 0.59 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.64 | 0.40% | 0.59% | 4.7% |
| 2 | 0.13 | 0.51 | 0.24% | 0.50% | 4.0% |
| 5 | 0.09 | 0.45 | 0.17% | 0.47% | 3.7% |
| 10 | 0.08 | 0.43 | 0.15% | 0.44% | 3.5% |
| 20 | 0.09 | 0.42 | 0.17% | 0.41% | 3.2% |
| 40 | 0.13 | 0.45 | 0.27% | 0.38% | 3.0% |
| 60 | 0.16 | 0.47 | 0.32% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.75 | 0.72 | 0.71 | 0.70 | 0.69 | 0.68 | 0.68 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 | 0.63 | 0.62 | 0.62 | 0.62 | 0.62 | 0.60 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.96 | 1.63 | 1.05 | 1.63 | 1.05 | 1.63 | 1.05 |
| 2013 | 0.60 | 1.37 | 0.62 | 1.37 | 0.62 | 1.37 | 0.62 |
| 2014 | 0.75 | 1.18 | 0.34 | 1.18 | 0.34 | 1.18 | 0.34 |
| 2015 | 1.44 | 1.87 | 1.40 | 1.87 | 1.40 | 1.87 | 1.40 |
| 2016 | 0.37 | -1.03 | -1.49 | -1.03 | -1.49 | -1.03 | -1.49 |
| 2017 | 1.78 | 2.95 | 2.43 | 2.95 | 2.43 | 2.95 | 2.43 |
| 2018 | 0.67 | 1.03 | 0.42 | 1.03 | 0.42 | 1.03 | 0.42 |
| 2019 | -0.01 | -0.64 | -1.15 | -0.64 | -1.15 | -0.64 | -1.15 |
| 2020 | 0.30 | -0.74 | -0.99 | -0.74 | -0.99 | -0.74 | -0.99 |
| 2021 | 1.12 | 2.01 | 1.59 | 2.01 | 1.59 | 2.01 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -98% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.27% against 1.23%).
- Against the market: long side 0.89% a year (Sharpe 0.48), short side 0.33% (Sharpe 0.25; positive = its names lagged the market); long share 73%. Raw: long 8.77%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.27% | 0.35 | 0.30 |
| mid | 52% | 0.64% | 0.77 | 0.32 |
| high | 26% | 0.32% | 0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | 0.027% | 2.2% | 1113 |
| FIZ@2004-01-02 | FIZZ | 0.026% | 2.1% | 1471 |
| POOL@2004-01-02 | POOL | 0.025% | 2.0% | 2517 |
| GCI@2004-01-02 | TGNA | 0.024% | 2.0% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.024% | 2.0% | 2517 |
| PETS@2004-01-23 | PETS | -0.024% | -1.9% | 2517 |
| VRSN@2004-01-02 | VRSN | 0.024% | 1.9% | 2517 |
| PLXS@2004-01-02 | PLXS | -0.024% | -1.9% | 2517 |
| BECN@2004-09-23 | BECN | 0.023% | 1.9% | 2517 |
| DPZ@2004-07-13 | DPZ | 0.023% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1377% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00053 | 172.2% | 0.0916% | 0.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00201 | -44.4% | 0.0892% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00076 | 112.4% | -0.0859% | -0.7% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00144 | -57.8% | 0.0832% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00115 | 69.2% | 0.0797% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00082 | 95.1% | -0.0779% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00060 | 124.5% | 0.0752% | 0.6% |  |
| 2015-02-06 | XLS@2011-11-01 | XLS | -0.00203 | 36.3% | -0.0737% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00061 | 120.1% | 0.0731% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.81 | 0.92 |

## Trials

Trials in this window, every evaluation counted: **60,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
