# r2_fc3_fund_breadth__tenq_vs

__tenq sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 10% / -1% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 2.37 |
| IC t-stat (Newey-West, 10 lags) | 6.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.64 |
| residual Sharpe after momentum and reversal | 0.62 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.66 |
| rank IC x 100 | 0.55 | 0.59 |
| IC t-stat | 6.84 | 6.67 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.97 |
| Sharpe, gross, best-net half-life | 0.66 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.62** | 0.18 | 0.01 | 0.38 |
| unsmoothed (h0) | 0.74 | 0.62 | 0.18 | 0.01 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.06 | 0.01 | -0.00 | -0.03 | 0.55 | -0.09 | 0.18 | 0.15 | -0.25 | -0.25 | -0.09 | -0.14 | 0.39 | 0.44 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.74 | 0.13% | 0.60% | 4.8% |
| 2 | -0.03 | 0.54 | -0.04% | 0.52% | 4.1% |
| 5 | -0.06 | 0.47 | -0.08% | 0.49% | 3.9% |
| 10 | -0.03 | 0.48 | -0.04% | 0.46% | 3.7% |
| 20 | 0.07 | 0.55 | 0.10% | 0.43% | 3.4% |
| 40 | 0.18 | 0.63 | 0.26% | 0.39% | 3.1% |
| 60 | 0.22 | 0.66 | 0.32% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.49 | 0.46 | 0.46 | 0.45 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 | 0.42 | 0.41 | 0.42 | 0.42 | 0.41 | 0.40 | 0.40 | 0.41 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 2.71 | 1.86 | 2.71 | 1.86 | 2.70 | 2.12 |
| 2013 | 0.35 | 1.99 | 0.97 | 1.99 | 0.97 | 1.04 | 0.42 |
| 2014 | 0.63 | 1.31 | 0.33 | 1.31 | 0.33 | 1.47 | 0.81 |
| 2015 | 0.80 | 1.36 | 0.56 | 1.36 | 0.56 | 1.50 | 0.98 |
| 2016 | 0.47 | -0.96 | -1.72 | -0.96 | -1.72 | -1.05 | -1.53 |
| 2017 | 1.21 | 2.92 | 2.15 | 2.92 | 2.15 | 2.11 | 1.67 |
| 2018 | 0.64 | 2.09 | 1.31 | 2.09 | 1.31 | 1.52 | 1.02 |
| 2019 | -0.05 | -0.33 | -1.11 | -0.33 | -1.11 | -1.90 | -2.44 |
| 2020 | -0.12 | -1.51 | -1.87 | -1.51 | -1.87 | -1.12 | -1.40 |
| 2021 | 0.81 | 2.21 | 1.61 | 2.21 | 1.61 | 2.56 | 2.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: -52% of the gross P&L (10% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.00% against 0.99%).
- Against the market: long side 0.88% a year (Sharpe 0.56), short side 0.11% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 8.74%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.18% | 0.27 | 0.30 |
| mid | 49% | 0.48% | 0.73 | 0.32 |
| high | 33% | 0.33% | 0.48 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPLA@2010-11-18 | LPLA | 0.027% | 2.7% | 2372 |
| IBKR@2007-05-04 | IBKR | -0.026% | -2.7% | 2517 |
| REGN@2004-01-02 | REGN | -0.023% | -2.4% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.023% | -2.3% | 2517 |
| RTN@2004-01-02 |  | -0.022% | -2.3% | 2096 |
| PJC@2004-01-02 | PIPR | 0.022% | 2.2% | 2517 |
| PETS@2004-01-23 | PETS | -0.021% | -2.1% | 2414 |
| LOGI@2004-01-02 | LOGI | 0.021% | 2.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.020% | 2.0% | 985 |
| CFX@2008-05-08 | CFX | 0.020% | 2.0% | 2353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00162 | 62.9% | 0.1018% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00071 | 120.1% | 0.0849% | 0.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00122 | 65.8% | 0.0800% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00046 | 172.2% | 0.0784% | 0.8% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00135 | -57.8% | 0.0779% | 0.8% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00150 | 51.2% | 0.0767% | 0.8% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00188 | -38.6% | -0.0725% | -0.7% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00143 | -48.9% | 0.0697% | 0.7% |  |
| 2012-10-31 | WUw@2006-09-20 | WU | -0.00239 | -29.0% | 0.0693% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00099 | 69.2% | 0.0683% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.59 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **22,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
