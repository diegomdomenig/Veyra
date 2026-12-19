# r2_ps33_clv_resid__perp_cv

Diagnostic: minus the kernel (k = 3) of CLV net of cv/sigma_id alone.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 12% / 6% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.22 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.59 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.93 | 0.58 |
| residual Sharpe after momentum and reversal | 0.60 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.60 |
| rank IC x 100 | -0.17 | -0.26 |
| IC t-stat | -2.13 | -2.70 |
| P&L t-stat, gross, unsmoothed | 2.52 | 1.77 |
| Sharpe, gross, best-net half-life | 0.24 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.60** | -0.04 | 0.31 | 0.46 |
| unsmoothed (h0) | 0.93 | 0.60 | -0.04 | 0.31 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.21 | -0.03 | -0.09 | 0.02 | 0.18 | -0.71 | -0.18 | -0.36 | -0.26 | 0.33 | 0.35 | 0.21 | 0.27 | -0.23 | 0.67 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.22 | 0.93 | -8.83% | 10.16% | 80.7% |
| 2 | -2.29 | 0.87 | -4.20% | 5.54% | 44.0% |
| 5 | -1.22 | 0.83 | -2.38% | 3.75% | 29.8% |
| 10 | -0.65 | 0.77 | -1.36% | 2.71% | 21.5% |
| 20 | -0.39 | 0.56 | -0.91% | 1.94% | 15.4% |
| 40 | -0.28 | 0.35 | -0.73% | 1.41% | 11.2% |
| 60 | -0.27 | 0.24 | -0.77% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.16 | -0.21 | -0.26 | -0.17 | -0.08 | -0.12 | -0.22 | -0.19 | -0.08 | -0.04 | -0.10 | -0.09 | -0.06 | -0.04 | -0.02 | -0.07 | -0.13 | -0.14 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 3.75 | -5.15 | 3.75 | -5.15 | 1.42 | 0.80 |
| 2013 | -0.28 | 2.00 | -9.41 | 2.00 | -9.41 | 1.45 | 0.63 |
| 2014 | 0.03 | 1.74 | -8.64 | 1.74 | -8.64 | -0.18 | -1.02 |
| 2015 | -0.19 | -0.07 | -7.88 | -0.07 | -7.88 | -1.26 | -1.74 |
| 2016 | -0.71 | -0.30 | -8.28 | -0.30 | -8.28 | 1.00 | 0.34 |
| 2017 | -0.22 | 0.61 | -9.71 | 0.61 | -9.71 | 0.04 | -0.72 |
| 2018 | 0.08 | 1.29 | -7.50 | 1.29 | -7.50 | -1.23 | -1.83 |
| 2019 | -0.17 | -0.00 | -8.46 | -0.00 | -8.46 | 0.93 | 0.36 |
| 2020 | -0.16 | 1.11 | -1.83 | 1.11 | -1.83 | 0.04 | -0.25 |
| 2021 | -0.33 | 1.04 | -3.69 | 1.04 | -3.69 | 0.98 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 80% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.58% against 1.58%).
- Against the market: long side 0.64% a year (Sharpe 0.71), short side 0.94% (Sharpe 1.00; positive = its names lagged the market); long share 40%. Raw: long 8.52%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.47% | 0.56 | 0.34 |
| mid | 26% | 0.41% | 0.49 | 0.34 |
| high | 44% | 0.70% | 0.91 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.033% | 2.1% | 1699 |
| ICPT@2012-10-11 | ICPT | 0.032% | 2.0% | 2012 |
| AVII@2004-01-02 | SRPT | -0.032% | -2.0% | 2326 |
| REGI@2012-01-19 | REGI | -0.029% | -1.8% | 2097 |
| FTK@2005-07-27 | FTK | -0.027% | -1.7% | 1447 |
| GME@2004-01-02 | GME | 0.024% | 1.5% | 2283 |
| RETA@2016-05-26 | RETA | 0.024% | 1.5% | 836 |
| CRBP@2015-04-16 | CRBP | 0.023% | 1.5% | 857 |
| SI@2019-11-07 | SI | 0.023% | 1.4% | 231 |
| LL@2007-11-09 | LL | 0.022% | 1.4% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00080 | 281.1% | 0.2260% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2009% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1372% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1187% | -0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00125 | 92.7% | 0.1159% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00066 | 171.6% | -0.1133% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00075 | 151.2% | -0.1128% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00133 | 84.4% | -0.1124% | -0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00132 | 77.5% | -0.1025% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00101 | 99.8% | 0.1007% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.24 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **79,851**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
