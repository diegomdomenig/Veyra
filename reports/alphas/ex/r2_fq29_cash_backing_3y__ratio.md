# r2_fq29_cash_backing_3y__ratio

Sum of free cash flow / sum of net income over 12 quarters, clipped to [-1, 3], firms with positive summed net income only (variant d).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.76 |
| residual Sharpe after momentum and reversal | 0.64 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.77 |
| rank IC x 100 | 0.16 | 0.19 |
| IC t-stat | 2.20 | 2.53 |
| P&L t-stat, gross, unsmoothed | 2.12 | 2.52 |
| Sharpe, gross, best-net half-life | 0.64 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.39 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.64** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.64 | 0.64 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.08 | -0.02 | 0.04 | -0.06 | 0.00 | -0.00 | -0.07 | 0.04 | -0.04 | -0.08 | -0.02 | 0.02 | -0.05 | 0.04 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.64 | 0.28% | 0.31% | 2.5% |
| 2 | 0.20 | 0.60 | 0.26% | 0.28% | 2.2% |
| 5 | 0.17 | 0.57 | 0.22% | 0.27% | 2.1% |
| 10 | 0.16 | 0.55 | 0.21% | 0.26% | 2.1% |
| 20 | 0.13 | 0.52 | 0.17% | 0.26% | 2.1% |
| 40 | 0.17 | 0.56 | 0.22% | 0.25% | 2.0% |
| 60 | 0.20 | 0.58 | 0.26% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.14 | 0.69 | 1.14 | 0.69 | 1.14 | 0.69 |
| 2013 | 0.22 | 1.55 | 1.03 | 1.55 | 1.03 | 1.55 | 1.03 |
| 2014 | 0.64 | 1.06 | 0.62 | 1.06 | 0.62 | 1.06 | 0.62 |
| 2015 | 0.32 | 1.76 | 1.28 | 1.76 | 1.28 | 1.76 | 1.28 |
| 2016 | 0.33 | 0.84 | 0.44 | 0.84 | 0.44 | 0.84 | 0.44 |
| 2017 | 0.18 | 0.63 | 0.17 | 0.63 | 0.17 | 0.63 | 0.17 |
| 2018 | 0.17 | 0.61 | 0.19 | 0.61 | 0.19 | 0.61 | 0.19 |
| 2019 | -0.09 | 0.76 | 0.32 | 0.76 | 0.32 | 0.76 | 0.32 |
| 2020 | -0.55 | -1.73 | -2.15 | -1.73 | -2.15 | -1.73 | -2.15 |
| 2021 | 0.07 | 0.81 | 0.46 | 0.81 | 0.46 | 0.81 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 28% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.83% against 0.84%).
- Against the market: long side 0.11% a year (Sharpe 0.08), short side 0.74% (Sharpe 0.54; positive = its names lagged the market); long share 13%. Raw: long 7.98%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.11% | 0.14 | 0.32 |
| mid | 58% | 0.49% | 0.62 | 0.32 |
| high | 28% | 0.24% | 0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.076% | 9.0% | 2400 |
| RUN@2015-08-05 | RUN | -0.066% | -7.9% | 999 |
| CDIS@2004-01-02 | HLX | 0.058% | 6.9% | 1055 |
| BOOT@2014-10-30 | BOOT | -0.057% | -6.8% | 1471 |
| CWH@2016-10-07 | CWH | 0.054% | 6.4% | 1041 |
| TTD@2016-09-21 | TTD | -0.052% | -6.2% | 1070 |
| ADPT@2014-06-25 | ADPT | 0.051% | 6.1% | 420 |
| FTNT@2009-11-18 | FTNT | 0.051% | 6.1% | 2429 |
| FTAI@2015-05-15 | FTAI | -0.051% | -6.0% | 442 |
| CRC@2014-12-01 | CRC | 0.049% | 5.8% | 275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00188 | 146.0% | -0.2739% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00203 | 114.4% | 0.2325% | 2.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00200 | 108.3% | 0.2161% | 2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00286 | 68.6% | 0.1964% | 2.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00181 | 86.9% | -0.1573% | -1.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00257 | -57.2% | 0.1471% | 1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00224 | -64.1% | 0.1439% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00161 | 87.7% | 0.1411% | 1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00164 | 84.2% | 0.1381% | 1.6% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00199 | 65.4% | -0.1300% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.16 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **37,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
