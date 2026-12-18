# r2_fl73_surprisal_warning_score__only_late8k

FL73 single component late8k: minus the sum over the firm's late 8-K (FL24) events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -523% / 11% / -222% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.10 |
| residual Sharpe after momentum and reversal | 0.04 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.07 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.66 | 2.23 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.32 |
| Sharpe, gross, best-net half-life | 0.15 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.04** | 0.04 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.12 | 0.03 | 0.03 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.09 | 0.19 | 0.03 | -0.07 | 0.08 | 0.20 | -0.03 | 0.18 | -0.09 | -0.04 | -0.19 | -0.22 | -0.21 | 0.05 | 0.14 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.12 | -0.39% | 0.26% | 2.0% |
| 2 | -0.42 | 0.09 | -0.41% | 0.24% | 1.9% |
| 5 | -0.43 | 0.08 | -0.41% | 0.24% | 1.9% |
| 10 | -0.43 | 0.08 | -0.41% | 0.24% | 1.9% |
| 20 | -0.41 | 0.10 | -0.39% | 0.23% | 1.9% |
| 40 | -0.37 | 0.13 | -0.36% | 0.23% | 1.8% |
| 60 | -0.35 | 0.15 | -0.34% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.10 | 0.11 | 0.09 | 0.10 | 0.10 | 0.11 | 0.11 | 0.10 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.74 | 0.15 | 0.64 | 0.03 | 0.74 | 0.15 |
| 2013 | 0.05 | -0.31 | -0.92 | 0.01 | -0.62 | -0.31 | -0.92 |
| 2014 | 0.21 | 2.25 | 1.73 | 1.84 | 1.28 | 2.25 | 1.73 |
| 2015 | 0.08 | 0.02 | -0.47 | -0.37 | -0.91 | 0.02 | -0.47 |
| 2016 | -0.04 | -0.85 | -1.36 | -0.68 | -1.24 | -0.85 | -1.36 |
| 2017 | 0.37 | 1.35 | 0.89 | 1.38 | 0.88 | 1.35 | 0.89 |
| 2018 | 0.36 | 0.72 | 0.16 | 0.67 | 0.10 | 0.72 | 0.16 |
| 2019 | -0.11 | -0.25 | -0.75 | -0.19 | -0.72 | -0.25 | -0.75 |
| 2020 | 0.18 | -0.43 | -0.90 | -0.31 | -0.80 | -0.43 | -0.90 |
| 2021 | -0.20 | -0.99 | -1.41 | -1.04 | -1.48 | -0.99 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -523% of the gross P&L (11% of the absolute contributions); top 10 names: -222%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.10% against 0.14%).
- Against the market: long side 0.13% a year (Sharpe 0.28), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 95%. Raw: long 8.00%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | 0.27% | 0.41 | 0.34 |
| mid | 62% | 0.09% | 0.15 | 0.33 |
| high | -153% | -0.22% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.040% | -27.9% | 2475 |
| OMI@2004-01-02 | OMI | -0.036% | -25.2% | 2367 |
| ENPH@2012-03-30 | ENPH | -0.035% | -24.7% | 989 |
| TSLA@2010-06-29 | TSLA | -0.034% | -23.7% | 2517 |
| MU@2004-01-02 | MU | -0.029% | -20.4% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.029% | -20.3% | 2517 |
| NTRA@2015-07-02 | NTRA | -0.029% | -20.2% | 838 |
| PENN@2004-01-02 | PENN | -0.028% | -19.8% | 2517 |
| ENSG@2007-11-09 | ENSG | -0.028% | -19.7% | 2517 |
| EV@2004-01-02 |  | -0.028% | -19.6% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2540% | -17.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1878% | -13.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00093 | 170.8% | -0.1587% | -11.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00041 | 281.1% | 0.1159% | 8.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00096 | 120.1% | -0.1156% | -8.1% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | -0.00162 | 64.0% | -0.1038% | -7.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00104 | 99.8% | -0.1034% | -7.2% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00146 | 65.5% | -0.0955% | -6.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00032 | 295.4% | 0.0947% | 6.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00078 | 121.7% | -0.0946% | -6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -607% of the gross P&L (11% of the absolute contributions); top 10 names: -218%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.06% against 0.12%).
- Against the market: long side 0.10% a year (Sharpe 0.22), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 95%. Raw: long 7.97%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | 0.33% | 0.49 | 0.34 |
| mid | 61% | 0.07% | 0.12 | 0.33 |
| high | -244% | -0.28% | -0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.042% | -35.8% | 989 |
| STMP@2004-01-02 |  | -0.037% | -32.3% | 2475 |
| NTRA@2015-07-02 | NTRA | -0.035% | -29.9% | 838 |
| TSLA@2010-06-29 | TSLA | -0.034% | -29.3% | 2517 |
| CRC@2014-12-01 | CRC | 0.028% | 24.4% | 943 |
| RCII@2004-01-02 | RCII | -0.027% | -23.4% | 2517 |
| MU@2004-01-02 | MU | -0.027% | -23.3% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.027% | -23.1% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.027% | -22.9% | 2517 |
| OMI@2004-01-02 | OMI | -0.027% | -22.9% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2439% | -21.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1726% | -14.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1611% | -13.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00120 | 121.7% | -0.1456% | -12.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00084 | 170.8% | -0.1431% | -12.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1228% | 10.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00086 | 120.1% | -0.1037% | -9.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00035 | 295.4% | 0.1030% | 8.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00049 | 199.7% | 0.0970% | 8.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00129 | 74.3% | -0.0960% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **63,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
