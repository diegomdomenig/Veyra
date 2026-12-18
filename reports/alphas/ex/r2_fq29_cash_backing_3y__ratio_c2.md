# r2_fq29_cash_backing_3y__ratio_c2

__ratio clipped to [-1, 2] instead of [-1, 3].

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.77 |
| residual Sharpe after momentum and reversal | 0.65 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.78 |
| rank IC x 100 | 0.16 | 0.19 |
| IC t-stat | 2.21 | 2.53 |
| P&L t-stat, gross, unsmoothed | 2.17 | 2.55 |
| Sharpe, gross, best-net half-life | 0.65 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.39 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.65** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.65 | 0.65 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.08 | -0.02 | 0.04 | -0.07 | 0.00 | -0.00 | -0.07 | 0.04 | -0.04 | -0.09 | -0.02 | 0.02 | -0.05 | 0.04 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.65 | 0.29% | 0.31% | 2.5% |
| 2 | 0.20 | 0.61 | 0.27% | 0.28% | 2.2% |
| 5 | 0.18 | 0.58 | 0.23% | 0.27% | 2.1% |
| 10 | 0.16 | 0.56 | 0.21% | 0.26% | 2.1% |
| 20 | 0.14 | 0.53 | 0.18% | 0.26% | 2.0% |
| 40 | 0.17 | 0.56 | 0.22% | 0.25% | 2.0% |
| 60 | 0.19 | 0.58 | 0.25% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.15 | 0.69 | 1.15 | 0.69 | 1.15 | 0.69 |
| 2013 | 0.22 | 1.59 | 1.07 | 1.59 | 1.07 | 1.59 | 1.07 |
| 2014 | 0.64 | 1.10 | 0.66 | 1.10 | 0.66 | 1.10 | 0.66 |
| 2015 | 0.30 | 1.70 | 1.22 | 1.70 | 1.22 | 1.70 | 1.22 |
| 2016 | 0.34 | 0.88 | 0.48 | 0.88 | 0.48 | 0.88 | 0.48 |
| 2017 | 0.17 | 0.57 | 0.11 | 0.57 | 0.11 | 0.57 | 0.11 |
| 2018 | 0.18 | 0.64 | 0.22 | 0.64 | 0.22 | 0.64 | 0.22 |
| 2019 | -0.08 | 0.82 | 0.38 | 0.82 | 0.38 | 0.82 | 0.38 |
| 2020 | -0.55 | -1.67 | -2.10 | -1.67 | -2.10 | -1.67 | -2.10 |
| 2021 | 0.07 | 0.74 | 0.40 | 0.74 | 0.40 | 0.74 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.84% against 0.85%).
- Against the market: long side 0.13% a year (Sharpe 0.09), short side 0.73% (Sharpe 0.53; positive = its names lagged the market); long share 15%. Raw: long 7.99%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.14% | 0.18 | 0.32 |
| mid | 56% | 0.47% | 0.60 | 0.32 |
| high | 28% | 0.23% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.071% | 8.4% | 2400 |
| RUN@2015-08-05 | RUN | -0.066% | -7.8% | 999 |
| BOOT@2014-10-30 | BOOT | -0.057% | -6.7% | 1471 |
| CDIS@2004-01-02 | HLX | 0.056% | 6.7% | 1055 |
| TTD@2016-09-21 | TTD | -0.052% | -6.2% | 1070 |
| FTNT@2009-11-18 | FTNT | 0.052% | 6.1% | 2429 |
| CWH@2016-10-07 | CWH | 0.051% | 6.1% | 1041 |
| ADPT@2014-06-25 | ADPT | 0.051% | 6.0% | 420 |
| FTAI@2015-05-15 | FTAI | -0.051% | -6.0% | 442 |
| CRC@2014-12-01 | CRC | 0.048% | 5.7% | 275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00183 | 146.0% | -0.2676% | -3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00192 | 114.4% | 0.2191% | 2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00301 | 68.6% | 0.2068% | 2.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00184 | 108.3% | 0.1991% | 2.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00178 | 86.9% | -0.1543% | -1.8% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00257 | -57.2% | 0.1472% | 1.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00220 | -64.1% | 0.1413% | 1.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00183 | 75.0% | 0.1369% | 1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00147 | 87.7% | 0.1293% | 1.5% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00197 | 65.4% | -0.1287% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **37,956**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
