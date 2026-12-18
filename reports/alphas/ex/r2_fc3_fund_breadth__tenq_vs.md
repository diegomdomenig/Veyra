# r2_fc3_fund_breadth__tenq_vs

__tenq sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 10% / -1% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.39 |
| IC t-stat (Newey-West, 10 lags) | 6.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0061 / 6.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.65 |
| residual Sharpe after momentum and reversal | 0.63 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.67 |
| rank IC x 100 | 0.56 | 0.60 |
| IC t-stat | 6.91 | 6.72 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.00 |
| Sharpe, gross, best-net half-life | 0.65 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.63** | 0.18 | 0.01 | 0.39 |
| unsmoothed (h0) | 0.75 | 0.63 | 0.18 | 0.01 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.07 | 0.01 | -0.00 | -0.03 | 0.55 | -0.10 | 0.18 | 0.15 | -0.25 | -0.24 | -0.09 | -0.14 | 0.39 | 0.44 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.75 | 0.15% | 0.60% | 4.8% |
| 2 | -0.01 | 0.55 | -0.02% | 0.52% | 4.1% |
| 5 | -0.05 | 0.48 | -0.07% | 0.49% | 3.9% |
| 10 | -0.03 | 0.48 | -0.04% | 0.46% | 3.7% |
| 20 | 0.07 | 0.55 | 0.10% | 0.43% | 3.4% |
| 40 | 0.18 | 0.63 | 0.25% | 0.39% | 3.1% |
| 60 | 0.21 | 0.65 | 0.30% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.50 | 0.47 | 0.46 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 | 0.40 | 0.41 | 0.41 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 2.76 | 1.90 | 2.76 | 1.90 | 2.77 | 2.18 |
| 2013 | 0.36 | 1.96 | 0.94 | 1.96 | 0.94 | 1.05 | 0.42 |
| 2014 | 0.64 | 1.34 | 0.35 | 1.34 | 0.35 | 1.39 | 0.71 |
| 2015 | 0.81 | 1.36 | 0.57 | 1.36 | 0.57 | 1.51 | 0.97 |
| 2016 | 0.46 | -0.99 | -1.75 | -0.99 | -1.75 | -1.12 | -1.60 |
| 2017 | 1.21 | 2.94 | 2.17 | 2.94 | 2.17 | 2.14 | 1.70 |
| 2018 | 0.65 | 2.13 | 1.34 | 2.13 | 1.34 | 1.50 | 1.01 |
| 2019 | -0.04 | -0.41 | -1.19 | -0.41 | -1.19 | -1.99 | -2.53 |
| 2020 | -0.11 | -1.51 | -1.86 | -1.51 | -1.86 | -1.15 | -1.42 |
| 2021 | 0.82 | 2.32 | 1.73 | 2.32 | 1.73 | 2.62 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: -50% of the gross P&L (10% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.02% against 1.00%).
- Against the market: long side 0.88% a year (Sharpe 0.57), short side 0.12% (Sharpe 0.09; positive = its names lagged the market); long share 88%. Raw: long 8.75%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.19% | 0.28 | 0.30 |
| mid | 49% | 0.49% | 0.75 | 0.32 |
| high | 33% | 0.33% | 0.48 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPLA@2010-11-18 | LPLA | 0.027% | 2.6% | 2372 |
| IBKR@2007-05-04 | IBKR | -0.026% | -2.6% | 2517 |
| REGN@2004-01-02 | REGN | -0.023% | -2.3% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.023% | -2.3% | 2517 |
| RTN@2004-01-02 |  | -0.022% | -2.2% | 2096 |
| PJC@2004-01-02 | PIPR | 0.021% | 2.1% | 2517 |
| VRSN@2004-01-02 | VRSN | 0.021% | 2.1% | 2517 |
| PETS@2004-01-23 | PETS | -0.021% | -2.1% | 2414 |
| LOGI@2004-01-02 | LOGI | 0.021% | 2.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.020% | 2.0% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00161 | 62.9% | 0.1013% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00071 | 120.1% | 0.0848% | 0.8% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00121 | 65.8% | 0.0793% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00046 | 172.2% | 0.0788% | 0.8% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00134 | -57.8% | 0.0776% | 0.8% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00149 | 51.2% | 0.0766% | 0.8% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00148 | -48.9% | 0.0725% | 0.7% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00187 | -38.6% | -0.0722% | -0.7% |  |
| 2012-10-31 | WUw@2006-09-20 | WU | -0.00240 | -29.0% | 0.0697% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00099 | 69.2% | 0.0685% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.59 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **59,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
