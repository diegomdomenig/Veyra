# r2_fq2_cbop_true__cfo_nord

CFO / assets a year earlier, without the R&D add-back.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 2.74 |
| IC t-stat (Newey-West, 10 lags) | 7.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 7.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.27 |
| residual Sharpe after momentum and reversal | 0.82 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.42 |
| rank IC x 100 | 0.87 | 1.10 |
| IC t-stat | 7.90 | 6.41 |
| P&L t-stat, gross, unsmoothed | 2.28 | 0.75 |
| Sharpe, gross, best-net half-life | 0.80 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.40 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.82** | 0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.80 | 0.82 | 0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.37 | 0.09 | 0.02 | -0.20 | 0.02 | 0.05 | -0.08 | 0.21 | 0.07 | 0.01 | 0.54 | 0.06 | -0.06 | 0.40 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.80 | 1.10% | 0.36% | 2.9% |
| 2 | 0.44 | 0.70 | 0.93% | 0.31% | 2.5% |
| 5 | 0.39 | 0.64 | 0.82% | 0.30% | 2.4% |
| 10 | 0.35 | 0.60 | 0.73% | 0.29% | 2.3% |
| 20 | 0.32 | 0.57 | 0.67% | 0.28% | 2.2% |
| 40 | 0.31 | 0.56 | 0.63% | 0.27% | 2.2% |
| 60 | 0.30 | 0.56 | 0.62% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.84 | 0.81 | 0.80 | 0.80 | 0.79 | 0.79 | 0.78 | 0.78 | 0.76 | 0.76 | 0.76 | 0.75 | 0.75 | 0.75 | 0.74 | 0.74 | 0.73 | 0.72 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -0.60 | -0.98 | -0.60 | -0.98 | -0.60 | -0.98 |
| 2013 | 0.40 | -0.39 | -0.82 | -0.39 | -0.82 | -0.39 | -0.82 |
| 2014 | 0.93 | -0.20 | -0.52 | -0.20 | -0.52 | -0.20 | -0.52 |
| 2015 | 0.91 | 1.66 | 1.31 | 1.66 | 1.31 | 1.66 | 1.31 |
| 2016 | 0.90 | 2.35 | 2.01 | 2.35 | 2.01 | 2.35 | 2.01 |
| 2017 | 1.30 | 0.70 | 0.36 | 0.70 | 0.36 | 0.70 | 0.36 |
| 2018 | 1.44 | 1.93 | 1.64 | 1.93 | 1.64 | 1.93 | 1.64 |
| 2019 | 0.08 | -1.61 | -1.94 | -1.61 | -1.94 | -1.61 | -1.94 |
| 2020 | 0.12 | -0.43 | -0.68 | -0.43 | -0.68 | -0.43 | -0.68 |
| 2021 | 2.22 | 3.29 | 3.09 | 3.29 | 3.09 | 3.29 | 3.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: -52% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.05% against 1.72%).
- Against the market: long side 1.01% a year (Sharpe 0.65), short side 0.69% (Sharpe 0.34; positive = its names lagged the market); long share 59%. Raw: long 8.88%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.82% | 0.75 | 0.32 |
| mid | 16% | 0.27% | 0.24 | 0.34 |
| high | 36% | 0.62% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.072% | 4.2% | 2424 |
| MED@2004-01-02 | MED | 0.063% | 3.7% | 2465 |
| AVII@2004-01-02 | SRPT | -0.063% | -3.6% | 2328 |
| ALGN@2004-01-02 | ALGN | 0.058% | 3.4% | 2517 |
| UBNT@2011-10-14 | UI | 0.056% | 3.2% | 2307 |
| BLNK@2018-02-14 | BLNK | 0.053% | 3.1% | 336 |
| NFLX@2004-01-02 | NFLX | -0.050% | -2.9% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.049% | -2.9% | 2517 |
| TWP@2004-01-02 | TREX | 0.048% | 2.8% | 2471 |
| ABMD@2004-01-02 | ABMD | 0.046% | 2.7% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00143 | 199.7% | -0.2846% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2753% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00147 | 168.1% | -0.2475% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2339% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00149 | 146.0% | 0.2172% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1628% | -1.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00180 | 86.9% | -0.1562% | -0.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00231 | 64.9% | 0.1496% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1483% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00158 | 91.1% | 0.1437% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 0.68 | 1.00 |

## Trials

Trials in this window, every evaluation counted: **53,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
