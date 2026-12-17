# r2_ps3_rev_open_to_open__k5

Minus the 5-day open-to-open residual move over sigma*sqrt(5).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.40 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.13% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.70 |
| residual Sharpe after momentum and reversal | 0.55 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.14 | 0.27 |
| IC t-stat | 0.93 | 1.34 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.86 |
| Sharpe, gross, best-net half-life | 0.69 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.55** | 0.01 | 0.91 | 0.96 |
| unsmoothed (h0) | 0.85 | 0.55 | 0.01 | 0.91 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.03 | -0.11 | 0.05 | 0.23 | -0.28 | -0.61 | -0.07 | -0.27 | 0.14 | 0.26 | 0.17 | 0.07 | -0.04 | 0.57 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.85 | -4.90% | 7.63% | 60.6% |
| 2 | -0.45 | 0.78 | -1.63% | 4.21% | 33.5% |
| 5 | -0.14 | 0.74 | -0.52% | 3.02% | 24.0% |
| 10 | 0.04 | 0.69 | 0.14% | 2.27% | 18.0% |
| 20 | 0.03 | 0.51 | 0.11% | 1.69% | 13.4% |
| 40 | -0.11 | 0.24 | -0.47% | 1.27% | 10.1% |
| 60 | -0.19 | 0.10 | -0.89% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.02 | -0.06 | -0.11 | -0.10 | -0.09 | -0.04 | 0.03 | 0.15 | 0.05 | 0.04 | -0.01 | -0.05 | -0.09 | 0.02 | -0.09 | -0.09 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.71 | -3.19 | 1.71 | -3.19 | 1.81 | 0.69 |
| 2013 | 0.39 | 1.98 | -3.77 | 1.98 | -3.77 | -0.09 | -1.43 |
| 2014 | -0.04 | -0.56 | -4.10 | -0.56 | -4.10 | -0.71 | -1.55 |
| 2015 | -0.04 | 0.46 | -2.71 | 0.46 | -2.71 | -0.81 | -1.57 |
| 2016 | -0.37 | -0.37 | -3.76 | -0.37 | -3.76 | 1.26 | 0.33 |
| 2017 | 0.44 | 1.02 | -3.11 | 1.02 | -3.11 | 1.18 | 0.07 |
| 2018 | 0.26 | 1.32 | -2.42 | 1.32 | -2.42 | 0.32 | -0.71 |
| 2019 | -0.48 | -0.64 | -4.07 | -0.64 | -4.07 | 1.73 | 0.78 |
| 2020 | 0.80 | 2.17 | 1.18 | 2.17 | 1.18 | 1.16 | 0.85 |
| 2021 | 0.27 | 0.95 | -0.89 | 0.95 | -0.89 | 1.35 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.01% against 2.98%).
- Against the market: long side 1.66% a year (Sharpe 0.89), short side 1.32% (Sharpe 0.76; positive = its names lagged the market); long share 56%. Raw: long 9.52%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.72% | 0.55 | 0.34 |
| mid | 41% | 1.23% | 0.87 | 0.34 |
| high | 35% | 1.03% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.6% | 2285 |
| CWEI@2004-01-02 |  | -0.035% | -1.2% | 1337 |
| BWS@2004-01-02 | CAL | 0.031% | 1.0% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.0% | 1491 |
| GCO@2004-01-02 | GCO | 0.030% | 1.0% | 2517 |
| NX@2004-01-02 | NX | 0.028% | 0.9% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.9% | 2390 |
| PLNT@2015-08-06 | PLNT | 0.027% | 0.9% | 1342 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.9% | 901 |
| AVII@2004-01-02 | SRPT | -0.026% | -0.9% | 2322 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00078 | 281.1% | -0.2184% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1665% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00167 | 95.2% | -0.1589% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1528% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1280% | -0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00053 | 229.0% | -0.1224% | -0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00128 | 92.7% | -0.1185% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1181% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1177% | 0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00136 | -85.4% | 0.1163% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.11 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
