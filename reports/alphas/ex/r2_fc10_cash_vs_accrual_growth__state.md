# r2_fc10_cash_vs_accrual_growth__state

The main score as a state signal: kept until the next quarter replaces it.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 6.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 6.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.69 |
| residual Sharpe after momentum and reversal | 0.74 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.76 |
| rank IC x 100 | 0.36 | 0.35 |
| IC t-stat | 6.04 | 5.67 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.21 |
| Sharpe, gross, best-net half-life | 0.83 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.74** | 0.05 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.83 | 0.74 | 0.05 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.04 | -0.03 | 0.01 | -0.08 | 0.21 | -0.08 | 0.01 | 0.06 | -0.03 | -0.03 | -0.03 | -0.05 | 0.14 | 0.08 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.83 | 0.06% | 0.62% | 4.9% |
| 2 | -0.09 | 0.59 | -0.10% | 0.52% | 4.2% |
| 5 | -0.12 | 0.52 | -0.14% | 0.49% | 3.9% |
| 10 | -0.12 | 0.49 | -0.14% | 0.46% | 3.7% |
| 20 | -0.06 | 0.52 | -0.07% | 0.43% | 3.4% |
| 40 | 0.02 | 0.54 | 0.02% | 0.39% | 3.1% |
| 60 | 0.03 | 0.52 | 0.04% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.28 | 0.26 | 0.25 | 0.25 | 0.24 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 | 0.24 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 2.06 | 1.27 | 2.06 | 1.27 | 2.06 | 1.27 |
| 2013 | 0.29 | 1.19 | 0.19 | 1.19 | 0.19 | 1.19 | 0.19 |
| 2014 | 0.30 | 0.43 | -0.48 | 0.43 | -0.48 | 0.43 | -0.48 |
| 2015 | 0.33 | 1.03 | 0.10 | 1.03 | 0.10 | 1.03 | 0.10 |
| 2016 | 0.54 | 1.49 | 0.65 | 1.49 | 0.65 | 1.49 | 0.65 |
| 2017 | 0.49 | 1.44 | 0.62 | 1.44 | 0.62 | 1.44 | 0.62 |
| 2018 | 0.57 | 2.63 | 1.78 | 2.63 | 1.78 | 2.63 | 1.78 |
| 2019 | 0.05 | 0.53 | -0.38 | 0.53 | -0.38 | 0.53 | -0.38 |
| 2020 | -0.19 | -2.22 | -2.75 | -2.22 | -2.75 | -2.22 | -2.75 |
| 2021 | 0.63 | 2.26 | 1.51 | 2.26 | 1.51 | 2.26 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: -24% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 0.98% against 0.93%).
- Against the market: long side 0.50% a year (Sharpe 0.55), short side 0.42% (Sharpe 0.46; positive = its names lagged the market); long share 54%. Raw: long 8.37%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.27% | 0.43 | 0.30 |
| mid | 23% | 0.21% | 0.31 | 0.32 |
| high | 48% | 0.44% | 0.65 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -5.1% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.044% | 4.8% | 985 |
| ANR@2005-02-15 | ANR | 0.035% | 3.7% | 564 |
| GMCR@2004-01-02 |  | 0.035% | 3.7% | 839 |
| TSRO@2012-06-28 |  | -0.033% | -3.6% | 1137 |
| FLGT@2016-09-29 | FLGT | -0.031% | -3.3% | 442 |
| BAC@2004-01-02 | BAC | -0.030% | -3.3% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.029% | 3.1% | 1048 |
| APOL@2004-01-02 |  | 0.028% | 3.1% | 1294 |
| CLF@2004-01-02 | CLF | -0.028% | -3.0% | 2190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00413 | -49.1% | -0.2030% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1873% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00104 | 151.2% | 0.1567% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1451% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1416% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1405% | 1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00115 | 103.9% | -0.1197% | -1.3% |  |
| 2012-07-24 | DV@2004-01-02 | DV | -0.00470 | -24.5% | 0.1154% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00091 | 119.6% | -0.1094% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1070% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.36 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **47,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
