# r2_fc3_fund_breadth__blend5_vs

__blend5 sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 3.06 |
| IC t-stat (Newey-West, 10 lags) | 8.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 8.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.77 |
| residual Sharpe after momentum and reversal | 0.96 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.83 |
| rank IC x 100 | 0.88 | 0.94 |
| IC t-stat | 8.84 | 8.37 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.37 |
| Sharpe, gross, best-net half-life | 0.96 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.54 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.96** | 0.27 | 0.01 | 0.51 |
| unsmoothed (h0) | 0.96 | 0.96 | 0.27 | 0.01 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.22 | 0.05 | -0.00 | 0.01 | -0.10 | 0.62 | -0.08 | 0.19 | 0.22 | -0.27 | -0.26 | -0.08 | -0.15 | 0.35 | 0.54 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.96 | 0.75% | 0.62% | 4.9% |
| 2 | 0.30 | 0.75 | 0.51% | 0.53% | 4.2% |
| 5 | 0.24 | 0.67 | 0.43% | 0.50% | 4.0% |
| 10 | 0.25 | 0.65 | 0.44% | 0.47% | 3.8% |
| 20 | 0.29 | 0.67 | 0.52% | 0.44% | 3.5% |
| 40 | 0.34 | 0.69 | 0.62% | 0.40% | 3.2% |
| 60 | 0.35 | 0.69 | 0.66% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.80 | 0.77 | 0.76 | 0.75 | 0.73 | 0.71 | 0.71 | 0.71 | 0.70 | 0.70 | 0.69 | 0.71 | 0.70 | 0.69 | 0.69 | 0.68 | 0.68 | 0.66 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 2.03 | 1.34 | 2.03 | 1.34 | 2.03 | 1.34 |
| 2013 | 0.59 | 1.30 | 0.39 | 1.30 | 0.39 | 1.30 | 0.39 |
| 2014 | 0.84 | 1.38 | 0.49 | 1.38 | 0.49 | 1.38 | 0.49 |
| 2015 | 1.37 | 2.24 | 1.65 | 2.24 | 1.65 | 2.24 | 1.65 |
| 2016 | 0.60 | -0.81 | -1.37 | -0.81 | -1.37 | -0.81 | -1.37 |
| 2017 | 1.76 | 3.19 | 2.59 | 3.19 | 2.59 | 3.19 | 2.59 |
| 2018 | 1.04 | 2.40 | 1.73 | 2.40 | 1.73 | 2.40 | 1.73 |
| 2019 | 0.05 | -0.21 | -0.84 | -0.21 | -0.84 | -0.21 | -0.84 |
| 2020 | 0.30 | -0.85 | -1.13 | -0.85 | -1.13 | -0.85 | -1.13 |
| 2021 | 1.28 | 2.66 | 2.17 | 2.66 | 2.17 | 2.66 | 2.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: -77% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.70% against 1.62%).
- Against the market: long side 1.17% a year (Sharpe 0.72), short side 0.44% (Sharpe 0.39; positive = its names lagged the market); long share 73%. Raw: long 9.04%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.45% | 0.60 | 0.31 |
| mid | 43% | 0.70% | 0.92 | 0.33 |
| high | 29% | 0.47% | 0.53 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PJC@2004-01-02 | PIPR | 0.032% | 2.0% | 2517 |
| FIZ@2004-01-02 | FIZZ | 0.027% | 1.6% | 1471 |
| IDXX@2004-01-02 | IDXX | 0.024% | 1.5% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.5% | 985 |
| DPZ@2004-07-13 | DPZ | 0.024% | 1.5% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.024% | 1.5% | 2517 |
| NVCR@2015-10-02 | NVCR | 0.024% | 1.5% | 1113 |
| CRVL@2004-01-02 | CRVL | 0.024% | 1.5% | 2406 |
| HNT@2004-01-02 |  | 0.023% | 1.4% | 1068 |
| ITCI@2014-01-31 | ITCI | -0.022% | -1.4% | 1348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1968% | -1.2% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00207 | 42.1% | -0.0870% | -0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00069 | 120.1% | 0.0833% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00064 | 124.5% | 0.0792% | 0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00125 | 62.9% | 0.0784% | 0.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00173 | -44.4% | 0.0767% | 0.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00104 | 72.9% | -0.0760% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00079 | 95.1% | -0.0752% | -0.5% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00130 | -57.8% | 0.0751% | 0.5% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00108 | 69.2% | 0.0747% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.82 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **22,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
