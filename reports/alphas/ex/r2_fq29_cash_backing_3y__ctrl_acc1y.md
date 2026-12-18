# r2_fq29_cash_backing_3y__ctrl_acc1y

Control: one-year operating accruals, (CFO - net income) / average assets over the last 4 quarters (Sloan's accruals, cash-flow form).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.70 |
| residual Sharpe after momentum and reversal | 0.76 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.61 |
| rank IC x 100 | 0.19 | 0.01 |
| IC t-stat | 2.07 | 0.07 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.17 |
| Sharpe, gross, best-net half-life | 0.80 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.45 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.76** | 0.11 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.80 | 0.76 | 0.11 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.02 | 0.27 | -0.03 | -0.04 | 0.13 | 0.21 | 0.01 | 0.03 | -0.02 | -0.25 | -0.22 | -0.34 | -0.20 | 0.19 | 0.23 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.80 | 0.75% | 0.42% | 3.4% |
| 2 | 0.35 | 0.69 | 0.63% | 0.35% | 2.8% |
| 5 | 0.32 | 0.65 | 0.57% | 0.33% | 2.6% |
| 10 | 0.30 | 0.62 | 0.54% | 0.31% | 2.5% |
| 20 | 0.27 | 0.58 | 0.47% | 0.30% | 2.4% |
| 40 | 0.18 | 0.49 | 0.32% | 0.29% | 2.3% |
| 60 | 0.13 | 0.43 | 0.23% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.05 | -0.55 | -0.05 | -0.55 | -0.05 | -0.55 |
| 2013 | 0.11 | 1.08 | 0.55 | 1.08 | 0.55 | 1.08 | 0.55 |
| 2014 | 0.52 | 1.07 | 0.63 | 1.07 | 0.63 | 1.07 | 0.63 |
| 2015 | -0.07 | 0.36 | -0.09 | 0.36 | -0.09 | 0.36 | -0.09 |
| 2016 | -0.02 | 0.82 | 0.45 | 0.82 | 0.45 | 0.82 | 0.45 |
| 2017 | 0.34 | 1.74 | 1.32 | 1.74 | 1.32 | 1.74 | 1.32 |
| 2018 | 1.03 | 2.23 | 1.89 | 2.23 | 1.89 | 2.23 | 1.89 |
| 2019 | -0.22 | -0.30 | -0.69 | -0.30 | -0.69 | -0.30 | -0.69 |
| 2020 | -0.08 | 0.10 | -0.17 | 0.10 | -0.17 | 0.10 | -0.17 |
| 2021 | 0.33 | 1.54 | 1.16 | 1.54 | 1.16 | 1.54 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 40% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.33% against 1.43%).
- Against the market: long side 1.07% a year (Sharpe 0.58), short side 0.38% (Sharpe 0.28; positive = its names lagged the market); long share 74%. Raw: long 8.92%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.04 | 0.33 |
| mid | 59% | 0.84% | 0.89 | 0.34 |
| high | 38% | 0.55% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.070% | 4.9% | 2426 |
| NFLX@2004-01-02 | NFLX | -0.051% | -3.6% | 2517 |
| AMHC@2004-01-02 | TVTY | 0.051% | 3.6% | 2427 |
| DXCM@2005-04-14 | DXCM | 0.051% | 3.6% | 2230 |
| TTD@2016-09-21 | TTD | -0.050% | -3.5% | 1070 |
| AMZN@2004-01-02 | AMZN | 0.049% | 3.4% | 2517 |
| PANW@2012-07-20 | PANW | 0.047% | 3.3% | 2081 |
| ICPT@2012-10-11 | ICPT | 0.046% | 3.3% | 2014 |
| IMMU@2004-01-02 |  | 0.046% | 3.2% | 926 |
| AMD@2004-01-02 | AMD | -0.046% | -3.2% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00150 | 281.1% | 0.4208% | 3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00185 | 199.7% | -0.3695% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2475% | -1.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00257 | 86.9% | -0.2229% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00116 | 168.1% | 0.1953% | 1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00194 | 97.6% | -0.1890% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00179 | 91.1% | -0.1631% | -1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00170 | 95.9% | -0.1630% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00175 | 92.4% | -0.1614% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00082 | 170.8% | -0.1393% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.35 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **51,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
