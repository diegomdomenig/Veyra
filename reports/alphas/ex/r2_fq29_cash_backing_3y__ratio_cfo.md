# r2_fq29_cash_backing_3y__ratio_cfo

Sum of operating cash flow / sum of net income over 12 quarters, clipped to [-1, 3], positive summed net income only (no capex).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.17 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -180% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.88 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | 0.08 |
| residual Sharpe after momentum and reversal | -0.12 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | 0.06 |
| rank IC x 100 | -0.22 | -0.26 |
| IC t-stat | -2.88 | -2.59 |
| P&L t-stat, gross, unsmoothed | -0.71 | 0.25 |
| Sharpe, gross, best-net half-life | -0.12 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.12** | -0.05 | 0.03 | 0.04 |
| unsmoothed (h0) | -0.23 | -0.18 | -0.06 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.11 | -0.04 | -0.03 | 0.02 | -0.05 | -0.19 | -0.12 | -0.21 | 0.01 | 0.05 | 0.20 | 0.08 | 0.23 | -0.11 | 0.12 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.23 | -0.87% | 0.31% | 2.5% |
| 2 | -0.64 | -0.25 | -0.87% | 0.28% | 2.2% |
| 5 | -0.62 | -0.24 | -0.84% | 0.27% | 2.1% |
| 10 | -0.62 | -0.24 | -0.84% | 0.26% | 2.1% |
| 20 | -0.60 | -0.22 | -0.80% | 0.25% | 2.0% |
| 40 | -0.55 | -0.17 | -0.73% | 0.25% | 2.0% |
| 60 | -0.49 | -0.12 | -0.65% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.23 | -0.23 | -0.22 | -0.22 | -0.23 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.23 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.24 | -0.18 | 0.12 | -0.35 | 0.24 | -0.18 |
| 2013 | -0.05 | 1.04 | 0.58 | 1.35 | 0.83 | 1.04 | 0.58 |
| 2014 | 0.55 | 2.16 | 1.74 | 1.58 | 1.13 | 2.16 | 1.74 |
| 2015 | -0.58 | -0.79 | -1.20 | -1.92 | -2.37 | -0.79 | -1.20 |
| 2016 | 0.20 | 1.56 | 1.21 | 1.37 | 0.99 | 1.56 | 1.21 |
| 2017 | -0.38 | -0.78 | -1.16 | -0.44 | -0.90 | -0.78 | -1.16 |
| 2018 | -0.31 | -1.23 | -1.64 | -0.79 | -1.26 | -1.23 | -1.64 |
| 2019 | -0.60 | -0.62 | -1.00 | -0.62 | -1.06 | -0.62 | -1.00 |
| 2020 | -0.72 | -2.04 | -2.38 | -2.08 | -2.44 | -2.04 | -2.38 |
| 2021 | -0.14 | 0.26 | -0.05 | 0.10 | -0.23 | 0.26 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: -180% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.22% against -0.16%).
- Against the market: long side 0.20% a year (Sharpe 0.17), short side -0.35% (Sharpe -0.27; positive = its names lagged the market); long share -140%. Raw: long 8.07%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | -0.25% | -0.31 | 0.32 |
| mid | -176% | 0.28% | 0.34 | 0.33 |
| high | 117% | -0.18% | -0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.070% | 44.9% | 1070 |
| RUN@2015-08-05 | RUN | -0.069% | 44.4% | 1119 |
| ADPT@2014-06-25 | ADPT | 0.068% | -43.7% | 420 |
| AMZN@2004-01-02 | AMZN | 0.063% | -40.4% | 2510 |
| UBNT@2011-10-14 | UI | -0.063% | 40.2% | 2307 |
| NFLX@2004-01-02 | NFLX | -0.057% | 36.8% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.057% | -36.7% | 2429 |
| COKE@2004-01-02 | COKE | 0.055% | -35.5% | 2425 |
| BCEI@2011-12-15 |  | 0.051% | -32.9% | 1356 |
| EBIX@2004-01-02 | EBIX | -0.048% | 30.9% | 2426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00277 | 86.9% | -0.2404% | 15.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00340 | 68.6% | 0.2332% | -14.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00161 | 124.5% | 0.2007% | -12.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00214 | 91.1% | -0.1954% | 12.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00234 | -68.0% | 0.1590% | -10.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00185 | 83.0% | 0.1536% | -9.8% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00234 | 65.4% | -0.1531% | 9.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00257 | -57.4% | 0.1476% | -9.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00146 | 89.7% | -0.1307% | 8.4% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00221 | 58.6% | -0.1297% | 8.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: -43% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.33% against -0.31%).
- Against the market: long side 0.11% a year (Sharpe 0.09), short side -0.40% (Sharpe -0.30; positive = its names lagged the market); long share -37%. Raw: long 7.97%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -0.18% | -0.22 | 0.32 |
| mid | -5% | 0.02% | 0.02 | 0.33 |
| high | 47% | -0.15% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.071% | 23.0% | 999 |
| ADPT@2014-06-25 | ADPT | 0.070% | -22.6% | 420 |
| TTD@2016-09-21 | TTD | -0.063% | 20.1% | 1070 |
| UBNT@2011-10-14 | UI | -0.061% | 19.4% | 2307 |
| AMZN@2004-01-02 | AMZN | 0.060% | -19.4% | 2390 |
| NFLX@2004-01-02 | NFLX | -0.058% | 18.6% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.057% | -18.2% | 2429 |
| COKE@2004-01-02 | COKE | 0.056% | -18.0% | 2425 |
| EBIX@2004-01-02 | EBIX | -0.051% | 16.3% | 2426 |
| BCEI@2011-12-15 |  | 0.050% | -15.9% | 1356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00278 | 86.9% | -0.2420% | 7.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00189 | 124.5% | 0.2349% | -7.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00326 | 68.6% | 0.2236% | -7.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00217 | 91.1% | -0.1972% | 6.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00154 | 114.4% | 0.1764% | -5.7% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00238 | -68.0% | 0.1620% | -5.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1611% | 5.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00267 | -57.4% | 0.1532% | -4.9% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00198 | 69.6% | 0.1379% | -4.4% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00211 | 65.4% | -0.1377% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.10 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **37,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
