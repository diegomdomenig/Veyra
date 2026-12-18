# r2_pm42_signed_volume_co__bench_to

Benchmark: turnover level, mean dv / mcap over t-252..t-22.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.28 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.13 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 12% / -24% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.13 | 0.03 |
| residual Sharpe after momentum and reversal | -0.28 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | -0.03 |
| rank IC x 100 | -0.12 | -0.53 |
| IC t-stat | -0.87 | -2.37 |
| P&L t-stat, gross, unsmoothed | -0.42 | 0.09 |
| Sharpe, gross, best-net half-life | -0.14 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.08 |
| best-net half-life | 5 | 2 |
| style R² | 0.78 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.13 | **-0.28** | 0.10 | 0.06 | 0.04 |
| unsmoothed (h0) | -0.13 | -0.28 | 0.10 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | 0.34 | 0.16 | -0.24 | 0.82 | 0.17 | -0.10 | 0.12 | -0.16 | -0.22 | -0.15 | -0.20 | -0.11 | 0.26 | 0.78 | -1.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.13 | -1.02% | 0.46% | 3.6% |
| 2 | -0.37 | -0.13 | -0.91% | 0.34% | 2.7% |
| 5 | -0.37 | -0.14 | -0.89% | 0.31% | 2.4% |
| 10 | -0.37 | -0.15 | -0.89% | 0.29% | 2.3% |
| 20 | -0.39 | -0.17 | -0.92% | 0.28% | 2.2% |
| 40 | -0.44 | -0.21 | -1.01% | 0.28% | 2.2% |
| 60 | -0.48 | -0.24 | -1.08% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 | -0.14 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.14 | -0.15 | -0.15 | -0.15 | -0.15 | -0.16 | -0.16 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -0.37 | -0.72 | -0.37 | -0.72 | -0.40 | -0.68 |
| 2013 | -0.12 | 0.33 | -0.02 | 0.33 | -0.02 | 0.41 | 0.13 |
| 2014 | 0.18 | -0.54 | -0.89 | -0.54 | -0.89 | -0.63 | -0.90 |
| 2015 | -0.45 | -1.23 | -1.57 | -1.23 | -1.57 | -1.30 | -1.58 |
| 2016 | -0.57 | -2.23 | -2.58 | -2.23 | -2.58 | -2.11 | -2.39 |
| 2017 | 0.38 | 0.19 | -0.16 | 0.19 | -0.16 | 0.19 | -0.09 |
| 2018 | -0.12 | -0.52 | -0.86 | -0.52 | -0.86 | -0.48 | -0.74 |
| 2019 | -0.39 | -1.34 | -1.76 | -1.34 | -1.76 | -1.23 | -1.57 |
| 2020 | 0.85 | 1.89 | 1.70 | 1.89 | 1.70 | 1.80 | 1.65 |
| 2021 | -0.53 | -0.32 | -0.56 | -0.32 | -0.56 | -0.40 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.13

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.31% against -0.32%).
- Against the market: long side 0.21% a year (Sharpe 0.17), short side -0.46% (Sharpe -0.32; positive = its names lagged the market); long share -82%. Raw: long 8.02%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1152% | -3.67% | -0.81 | 0.36 |
| mid | -483% | 1.54% | 0.74 | 0.31 |
| high | -568% | 1.81% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.049% | -15.5% | 147 |
| UBNT@2011-10-14 | UI | -0.049% | 15.4% | 2307 |
| ICPT@2012-10-11 | ICPT | -0.049% | 15.3% | 2014 |
| NVDA@2004-01-02 | NVDA | 0.047% | -14.9% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.046% | -14.4% | 2407 |
| GME@2004-01-02 | GME | -0.044% | 13.6% | 2285 |
| LOGI@2004-01-02 | LOGI | -0.043% | 13.6% | 2313 |
| AVII@2004-01-02 | SRPT | 0.041% | -12.8% | 2328 |
| STMP@2004-01-02 |  | 0.040% | -12.7% | 2368 |
| DPZ@2004-07-13 | DPZ | 0.037% | -11.6% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00129 | 281.1% | -0.3639% | 11.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2314% | 7.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1710% | -5.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00133 | 119.6% | -0.1589% | 5.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00172 | 86.9% | -0.1491% | 4.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1438% | 4.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00169 | 81.1% | -0.1370% | 4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00115 | 112.4% | 0.1293% | -4.1% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00168 | -73.9% | 0.1238% | -3.9% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00172 | 68.7% | -0.1180% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.25 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **36,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
