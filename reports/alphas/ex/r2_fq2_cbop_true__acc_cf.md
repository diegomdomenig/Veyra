# r2_fq2_cbop_true__acc_cf

The cash-flow statement's working-capital accruals alone: (CFO - net income - D&A - stock pay) / assets a year earlier (compare __acc).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.64 |
| residual Sharpe after momentum and reversal | 0.61 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.66 |
| rank IC x 100 | 0.15 | 0.10 |
| IC t-stat | 2.07 | 1.26 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.93 |
| Sharpe, gross, best-net half-life | 0.57 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.61** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.57 | 0.61 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.07 | 0.04 | -0.04 | -0.04 | 0.03 | 0.00 | 0.03 | -0.22 | -0.01 | 0.03 | 0.04 | -0.10 | 0.07 | -0.08 | 0.09 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.57 | 0.19% | 0.41% | 3.3% |
| 2 | 0.03 | 0.44 | 0.04% | 0.36% | 2.8% |
| 5 | -0.02 | 0.37 | -0.03% | 0.34% | 2.7% |
| 10 | -0.06 | 0.32 | -0.09% | 0.32% | 2.6% |
| 20 | -0.09 | 0.28 | -0.13% | 0.31% | 2.4% |
| 40 | -0.15 | 0.21 | -0.22% | 0.29% | 2.3% |
| 60 | -0.19 | 0.16 | -0.30% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.10 | 0.09 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.01 | 0.00 | -0.00 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.83 | 0.33 | 0.83 | 0.33 | 0.83 | 0.33 |
| 2013 | 0.23 | 0.24 | -0.28 | 0.24 | -0.28 | 0.24 | -0.28 |
| 2014 | 0.20 | 0.42 | -0.07 | 0.42 | -0.07 | 0.42 | -0.07 |
| 2015 | -0.10 | -0.59 | -1.09 | -0.59 | -1.09 | -0.59 | -1.09 |
| 2016 | 0.01 | 0.91 | 0.46 | 0.91 | 0.46 | 0.91 | 0.46 |
| 2017 | 0.12 | 0.71 | 0.17 | 0.71 | 0.17 | 0.71 | 0.17 |
| 2018 | 0.64 | 1.31 | 0.89 | 1.31 | 0.89 | 1.31 | 0.89 |
| 2019 | -0.09 | 0.51 | 0.05 | 0.51 | 0.05 | 0.51 | 0.05 |
| 2020 | -0.53 | -1.32 | -1.71 | -1.32 | -1.71 | -1.32 | -1.71 |
| 2021 | 0.73 | 2.69 | 2.33 | 2.69 | 2.33 | 2.69 | 2.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.88% against 0.85%).
- Against the market: long side 0.59% a year (Sharpe 0.39), short side 0.27% (Sharpe 0.18; positive = its names lagged the market); long share 68%. Raw: long 8.45%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.21% | -0.23 | 0.33 |
| mid | 97% | 0.82% | 0.87 | 0.34 |
| high | 27% | 0.23% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.097% | -11.4% | 2285 |
| IMMU@2004-01-02 |  | 0.063% | 7.4% | 926 |
| TTD@2016-09-21 | TTD | -0.062% | -7.2% | 1070 |
| INCY@2004-01-02 | INCY | -0.055% | -6.4% | 2481 |
| NFLX@2004-01-02 | NFLX | -0.051% | -6.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.051% | 6.0% | 2003 |
| ICPT@2012-10-11 | ICPT | 0.050% | 5.9% | 596 |
| AMHC@2004-01-02 | TVTY | 0.049% | 5.8% | 2466 |
| PANW@2012-07-20 | PANW | 0.048% | 5.6% | 2081 |
| ADPT@2014-06-25 | ADPT | 0.046% | 5.4% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00170 | 281.1% | 0.4787% | 5.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00164 | 199.7% | -0.3278% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00122 | 230.9% | -0.2820% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00187 | 134.8% | -0.2516% | -3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2449% | -2.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00241 | 86.9% | -0.2095% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00130 | 145.0% | 0.1881% | 2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00166 | 112.4% | -0.1871% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1833% | 2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00154 | 114.4% | 0.1758% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.33 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **5,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
