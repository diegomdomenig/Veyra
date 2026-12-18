# r2_ma25_release_day_return_seasonality__minutes

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: FOMC minutes days as the kind (their own history), on their eves.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 10% / 87% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 3.08 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.41 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.13 |
| residual Sharpe after momentum and reversal | 0.18 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.15 |
| rank IC x 100 | 0.74 | 0.85 |
| IC t-stat | 1.70 | 1.47 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.40 |
| Sharpe, gross, best-net half-life | -0.08 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.33 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.18** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.21 | 0.18 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.21 | 0.11 | -0.05 | 0.15 | 0.37 | -0.15 | 0.39 | -0.01 | -0.30 | -0.27 | -0.17 | -0.25 | 0.28 | 0.33 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.41 | 0.21 | -0.75% | 0.79% | 6.3% |
| 2 | -1.46 | -0.03 | -0.87% | 0.82% | 6.5% |
| 5 | -1.42 | -0.38 | -1.27% | 0.85% | 6.8% |
| 10 | -0.84 | 0.00 | -1.08% | 0.92% | 7.3% |
| 20 | -0.40 | -0.08 | -0.62% | 0.25% | 2.0% |
| 40 | -0.52 | -0.19 | -0.79% | 0.24% | 1.9% |
| 60 | -0.54 | -0.22 | -0.82% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.11 | -0.05 | -0.26 | 0.08 | -0.02 | 0.11 | -0.22 | 0.57 | 0.10 | -0.36 | 1.17 | 0.31 | -0.47 | 0.55 | 0.42 | 0.49 | -0.38 | 0.43 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.85 | 1.67 | -2.55 | 1.67 | -2.55 | -0.94 | -1.48 |
| 2013 | -1.51 | -2.01 | -3.88 | -2.01 | -3.88 | -0.28 | -0.76 |
| 2014 | 1.46 | 0.11 | -3.30 | 0.11 | -3.30 | -0.61 | -1.09 |
| 2015 | 0.16 | -0.20 | -2.42 | -0.20 | -2.42 | 0.63 | 0.15 |
| 2016 | 0.02 | -0.15 | -2.24 | -0.15 | -2.24 | -2.32 | -2.73 |
| 2017 | 1.07 | 0.51 | -2.71 | 0.51 | -2.71 | 0.92 | 0.49 |
| 2018 | 1.02 | 0.83 | -2.86 | 0.83 | -2.86 | 0.66 | 0.26 |
| 2019 | 3.16 | 2.12 | -1.96 | 2.12 | -1.96 | 1.79 | 1.45 |
| 2020 | 1.66 | 0.96 | -1.06 | 0.96 | -1.06 | 0.51 | 0.29 |
| 2021 | -1.25 | -1.28 | -2.69 | -1.28 | -2.69 | -1.42 | -1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -33% of the gross P&L (10% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.06% against 0.05%).
- Against the market: long side 0.02% a year (Sharpe 0.11), short side 0.04% (Sharpe 0.18; positive = its names lagged the market); long share 30%. Raw: long 0.53%, short -0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.01% | 0.05 | 0.01 |
| mid | 16% | 0.01% | 0.07 | 0.01 |
| high | 73% | 0.04% | 0.24 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBIX@2004-01-02 | EBIX | 0.007% | 13.9% | 79 |
| HNR@2004-01-02 | HNR | 0.006% | 11.2% | 10 |
| CTRN@2005-05-18 | CTRN | 0.006% | 10.9% | 79 |
| AMC@2013-12-18 | AMC | 0.005% | 10.5% | 31 |
| ANGI@2011-11-17 | ANGI | 0.005% | 10.4% | 48 |
| NUS@2004-01-02 | NUS | 0.005% | 10.1% | 79 |
| TITN@2007-12-06 | TITN | 0.005% | 9.9% | 37 |
| DBD@2004-01-02 | DBD | 0.005% | 9.8% | 62 |
| PBYI@2012-10-19 | PBYI | 0.005% | 9.7% | 45 |
| NUVA@2004-05-13 | NUVA | -0.005% | -9.7% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-20 | AVII@2004-01-02 | SRPT | -0.00081 | 60.2% | -0.0487% | -9.3% |  |
| 2013-02-20 | HNR@2004-01-02 | HNR | -0.00117 | -40.5% | 0.0472% | 9.1% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.00102 | 42.4% | -0.0432% | -8.3% |  |
| 2015-08-19 | CTRN@2005-05-18 | CTRN | 0.00168 | 25.2% | 0.0423% | 8.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00077 | 47.2% | 0.0362% | 6.9% |  |
| 2012-10-04 | NUVA@2004-05-13 | NUVA | 0.00109 | -32.8% | -0.0358% | -6.9% |  |
| 2021-05-19 | RETA@2016-05-26 | RETA | -0.00142 | 23.8% | -0.0337% | -6.5% |  |
| 2014-04-09 | CTCT@2007-10-03 | CTCT | -0.00113 | 28.7% | -0.0326% | -6.3% |  |
| 2015-01-07 | HTI@2004-11-01 | HALO | -0.00124 | 24.5% | -0.0302% | -5.8% |  |
| 2017-01-04 | WTW@2004-01-02 | WTW | 0.00139 | 20.9% | 0.0292% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.07 | 1.35 |

## Trials

Trials in this window, every evaluation counted: **54,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
