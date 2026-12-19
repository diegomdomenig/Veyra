# r2_fq88_qmj_legs__safe_xprof

SAFE at equal PROF (its own profitability leg), rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 11% / -30% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | -0.12 |
| residual Sharpe after momentum and reversal | 0.27 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | -0.05 |
| rank IC x 100 | 0.23 | 0.30 |
| IC t-stat | 2.90 | 3.01 |
| P&L t-stat, gross, unsmoothed | 0.56 | -0.33 |
| Sharpe, gross, best-net half-life | 0.19 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.36 |
| best-net half-life | 60 | 40 |
| style R² | 0.51 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.27** | 0.05 | -0.05 | 0.04 |
| unsmoothed (h0) | 0.21 | 0.27 | 0.05 | -0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.12 | 0.05 | -0.04 | 0.13 | -0.26 | 0.11 | 0.17 | 0.22 | -0.01 | -0.09 | -0.17 | -0.07 | -0.61 | -0.00 | 0.51 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.21 | -0.25% | 0.33% | 2.6% |
| 2 | -0.15 | 0.19 | -0.23% | 0.28% | 2.2% |
| 5 | -0.15 | 0.18 | -0.24% | 0.27% | 2.1% |
| 10 | -0.15 | 0.17 | -0.24% | 0.26% | 2.0% |
| 20 | -0.15 | 0.17 | -0.23% | 0.25% | 2.0% |
| 40 | -0.13 | 0.19 | -0.20% | 0.25% | 2.0% |
| 60 | -0.12 | 0.19 | -0.19% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.20 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -1.73 | -2.16 | -1.73 | -2.16 | -1.87 | -2.25 |
| 2013 | -0.50 | -2.57 | -3.03 | -2.57 | -3.03 | -2.74 | -3.13 |
| 2014 | 0.31 | 1.31 | 0.87 | 1.31 | 0.87 | 1.34 | 0.98 |
| 2015 | 0.38 | 1.47 | 1.06 | 1.47 | 1.06 | 1.29 | 0.94 |
| 2016 | 0.18 | 0.25 | -0.14 | 0.25 | -0.14 | 0.07 | -0.27 |
| 2017 | -0.02 | -0.59 | -1.03 | -0.59 | -1.03 | -0.63 | -1.02 |
| 2018 | 0.78 | 2.25 | 1.82 | 2.25 | 1.82 | 2.16 | 1.80 |
| 2019 | 0.08 | -0.39 | -0.79 | -0.39 | -0.79 | -0.21 | -0.56 |
| 2020 | 0.50 | 0.87 | 0.58 | 0.87 | 0.58 | 1.00 | 0.76 |
| 2021 | 0.49 | 0.42 | 0.10 | 0.42 | 0.10 | 0.33 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -123% of the gross P&L (11% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.41% against 0.33%).
- Against the market: long side 0.39% a year (Sharpe 0.32), short side -0.07% (Sharpe -0.06; positive = its names lagged the market); long share 122%. Raw: long 8.26%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 344% | 1.12% | 1.05 | 0.32 |
| mid | -97% | -0.32% | -0.29 | 0.33 |
| high | -147% | -0.48% | -0.68 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | -0.050% | -15.5% | 2307 |
| DPZ@2004-07-13 | DPZ | -0.049% | -15.2% | 2477 |
| RGEN@2004-01-02 | RGEN | 0.049% | 15.0% | 1911 |
| NTLA@2016-05-06 | NTLA | 0.047% | 14.4% | 1048 |
| STX@2004-01-02 | STX | -0.046% | -14.1% | 2517 |
| PODD@2007-05-15 | PODD | -0.045% | -13.9% | 2477 |
| MCO@2004-01-02 | MCO | -0.045% | -13.8% | 2517 |
| TTD@2016-09-21 | TTD | 0.042% | 13.0% | 1070 |
| SGMS@2004-01-02 | SGMS | -0.040% | -12.3% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.039% | 12.0% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00175 | 121.7% | 0.2128% | 6.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1562% | -4.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00161 | 86.9% | 0.1395% | 4.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00047 | 281.1% | 0.1334% | 4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1325% | 4.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00140 | 87.0% | 0.1215% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1194% | -3.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00143 | 81.4% | -0.1162% | -3.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00101 | 114.4% | -0.1150% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1139% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.26 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **86,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
